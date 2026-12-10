---
name: check
description: Run the suite's own checkers over a repo's agent files (CLAUDE.md, skills, ledgers, records) and read one report, before a commit or when a session's instructions grow.
allowed-tools: Bash(*/bin/agentik-consult check*)
---

Run `${CLAUDE_PLUGIN_ROOT}/bin/agentik-consult check [PATH...]`; PATH is `.` by default, and a
folder of checkouts is read one checkout at a time. It writes nothing and starts no model.

How to read the report:

- Each repo with a row that is not ok gets its path as a heading, then one row a line: the
  checker and the file, then the checker's own line, whole.
- `fail` is the owning checker's finding; mend the file as that line says, never the checker.
- `warn` is what a checker printed while passing; `note` is worth a look and asks nothing
  (an audit mark, or a file no checker reads yet).
- `unknown` is a checker that gave no verdict: its command is absent (the row names the
  install line), its exit is outside its table, it ran past its wall, or its JSON did not
  parse. It is never a pass.
- The last line of each repo counts its files by kind, the checkers run and the rows by status.

Exit 0: no fail and no unknown; 1: a fail; 3: an unknown and no fail; 2: a PATH in no repo.
`--json` prints one agentik.doctor/1 object with every row and every file and keeps the exit.
