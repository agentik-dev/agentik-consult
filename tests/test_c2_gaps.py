"""Packet c2-gaps, the acceptance rows 1 to 7: each test names its row by the word its `-k`
selects (agents_md, references, verbs, sizes, unread, riders, readonly).

The fixtures are temp repos and a temp home with made-up names, built on c1's `Base`: the two
tools' commands are stubs on a temp PATH, and a suite tool's `describe --json` is served by a
stub that prints the output `tests/fixtures/recorded.json` holds, recorded from a real run of
the installed tool. No test runs an installed tool or reads the real home folder.
"""

from tests.test_c1_check import CLEAN, Base, rows_of
from consult import gaps, table  # noqa: E402  (test_c1_check puts plugin/lib on sys.path)


def sized(n, head="# Big\n"):
    """A text of exactly `n` bytes."""
    return head + "a" * (n - len(head) - 1) + "\n"


def notes(got):
    return [(r["file"], r["detail"]) for r in got["checks"] if r["status"] == "note"]


class AgentsMd(Base):
    def test_agents_md_at_the_ceiling_adds_no_row(self):
        files = dict(CLEAN, **{"AGENTS.md": sized(3000), "sub/AGENTS.md": sized(3000)})
        top = self.repo(files=files)
        p, got = self.check_json(top)
        self.assertEqual(rows_of(got, "consult"), [])
        self.assertEqual(notes(got), [])
        self.assertEqual(p.returncode, 0, got["checks"])

    def test_agents_md_over_the_ceiling_fails_at_the_top_and_nested(self):
        files = dict(CLEAN, **{"AGENTS.md": sized(3001), "sub/AGENTS.md": sized(3001)})
        top = self.repo(files=files)
        p, got = self.check_json(top)
        found = [(r["file"], r["status"], r["detail"]) for r in rows_of(got, "consult")]
        detail = "AGENTS.md is 3,001 B, over 3,000 B by 1 B"
        self.assertEqual(found, [("AGENTS.md", "fail", detail), ("sub/AGENTS.md", "fail", detail)])
        self.assertEqual(notes(got), [])
        self.assertEqual(p.returncode, 1)
        text = self.run_tool("check", top)
        self.assertEqual(text.returncode, 1)
        self.assertIn(detail, text.stdout)

    def test_agents_md_a_companion_with_the_block_markers_is_counted_too(self):
        body = "# Agents\n\n%s\nx\n<!-- END GENERATED: %s -->\n" % (table.BLOCK_MARK,
                                                                     table.LEDGER_FOLDER)
        files = dict(CLEAN, **{"AGENTS.md": sized(3500, head=body)})
        top = self.repo(files=files)
        p, got = self.check_json(top)
        self.assertEqual([r["detail"] for r in rows_of(got, "consult")],
                         ["AGENTS.md is 3,500 B, over 3,000 B by 500 B"])
        self.assertTrue(rows_of(got, "render-check"))
        self.assertEqual(p.returncode, 1)


class Sizes(Base):
    def test_sizes_bytes_and_tokens_per_file_and_the_kinds_totals(self):
        files = dict(CLEAN, **{"CLAUDE.md": sized(4001), "design/a.md": "# A\n"})
        top = self.repo(files=files)
        p, got = self.check_json(top)
        by_file = {f["file"]: f for f in got["files"]}
        self.assertEqual((by_file["CLAUDE.md"]["bytes"], by_file["CLAUDE.md"]["tokens"]),
                         (4001, 1001))
        self.assertIn("consult", by_file["CLAUDE.md"]["checkers"])
        self.assertEqual((by_file["design/a.md"]["bytes"], by_file["design/a.md"]["tokens"]),
                         (None, None))
        self.assertEqual(by_file["README.md"]["bytes"], None)
        loaded = ["CLAUDE.md", "plugin/skills/paint/SKILL.md", "plugin/commands/paint.md"]
        size = sum(by_file[f]["bytes"] for f in loaded)
        count = sum(by_file[f]["tokens"] for f in loaded)
        self.assertEqual(count, sum(gaps.tokens(len(files[f].encode())) for f in loaded))
        text = self.run_tool("check", top)
        last = text.stdout.splitlines()[-1]
        self.assertIn("; {:,} B, ~{:,} tokens in claude-md, skill, command)".format(size, count),
                      last)
        self.assertEqual(text.returncode, p.returncode)

    def test_sizes_the_estimate_is_a_named_constant(self):
        self.assertEqual(gaps.BYTES_PER_TOKEN, 4)
        self.assertEqual([gaps.tokens(n) for n in (0, 1, 4, 5, 4001)], [0, 1, 1, 2, 1001])


class Unread(Base):
    def test_unread_kinds_lose_their_note_and_are_counted(self):
        files = dict(CLEAN, **{"sub/CLAUDE.md": "# Sub\n", "CLAUDE.local.md": "# Mine\n",
                               ".claude/rules/x.md": "# Rule\n", "design/a.md": "# A\n"})
        top = self.repo(files=files)
        p, got = self.check_json(top)
        self.assertEqual(notes(got), [("design/a.md", "not checked: no checker reads design yet")])
        by_file = {f["file"]: f for f in got["files"]}
        for name in ("sub/CLAUDE.md", "CLAUDE.local.md", ".claude/rules/x.md"):
            self.assertEqual(by_file[name]["bytes"], len(files[name]), name)
            self.assertIn("consult", by_file[name]["checkers"], name)
        self.assertEqual(p.returncode, 0, got["checks"])

    def test_unread_a_top_claude_md_with_no_ledger_is_counted_with_no_note(self):
        files = {k: v for k, v in CLEAN.items() if k != table.LEDGER}
        top = self.repo(files=files)
        p, got = self.check_json(top)
        self.assertEqual(notes(got), [])
        by_file = {f["file"]: f for f in got["files"]}
        self.assertEqual(by_file["CLAUDE.md"]["bytes"], len(CLEAN["CLAUDE.md"]))
