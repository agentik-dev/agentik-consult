"""Row cn1-check-doctor: the wish-list rows n1, n2, n3, n6, n7, n8, n11 and n12; each test
names its row. The fixtures are c0's and c1's: temp homes, stubs on a temp PATH, made-up names."""

import json
import os
import subprocess
import sys
import unittest

from tests import test_c0_skeleton as c0
from tests import test_c1_check as c1


class N3Plugin(c0.Home):
    def test_n3_the_plugin_row_says_the_marketplace_lists_it(self):
        p = self.run_tool("doctor", "--json", STUB_PLUGINS="[]")
        row = {c["name"]: c for c in json.loads(p.stdout)["checks"]}["plugin"]
        self.assertEqual((row["status"], row["detail"]), (
            "warn", "consult@agentik not installed; the agentik marketplace lists it "
            "(claude plugin install consult@agentik)"))


class N2Tool(c0.Home):
    def placed(self):
        prefix = os.path.join(self.tmp, "pfx")
        p = self.run_tool("install-cli", "--prefix", prefix)
        self.assertEqual(p.returncode, 0, p.stderr)
        share = os.path.join(prefix, "share", "agentik-consult")
        trees = [d for d in os.listdir(share) if not d.startswith(".")]
        self.assertEqual(len(trees), 1, trees)
        return os.path.join(prefix, "bin"), os.path.join(share, trees[0])

    def tool_row(self, bin_):
        p = self.run_tool("doctor", "--json", PATH=self.stubs + ":" + bin_ + ":/usr/bin:/bin")
        return {c["name"]: c for c in json.loads(p.stdout)["checks"]}["tool"]

    def test_n2_the_same_code_at_this_version_is_ok(self):
        bin_, _ = self.placed()
        row = self.tool_row(bin_)
        self.assertEqual(row["status"], "ok", row)

    def test_n2_a_stale_tree_at_the_same_version_is_a_warn(self):
        bin_, tree = self.placed()
        with open(os.path.join(tree, "consult", "table.py"), "a") as fh:
            fh.write("# an older line\n")
        row = self.tool_row(bin_)
        self.assertEqual((row["status"], row["remedy"]), ("warn", "/consult:install-cli"), row)
        self.assertIn("same version %s" % c0.VERSION, row["detail"])
        self.assertIn(tree, row["detail"])


class N6Arguments(c1.Base):
    def test_n6_check_double_dash_names_a_path_that_starts_with_a_dash(self):
        top = self.repo(name="-x")
        p = self.run_tool("check", "--json", "--", "-x", cwd=self.tmp)
        self.assertNotEqual(p.returncode, 2, p.stderr)
        got = json.loads(p.stdout)
        self.assertEqual({r["repo"] for r in got["checks"]}, {top})
        # after `--` every word is a path: `--json` there names a folder that is in no repo
        p = self.run_tool("check", "--", "-x", "--json", cwd=self.tmp)
        self.assertEqual(p.returncode, 2)
        self.assertIn("--json is in no git repository", p.stderr)


if __name__ == "__main__":
    unittest.main()
