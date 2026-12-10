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


if __name__ == "__main__":
    unittest.main()
