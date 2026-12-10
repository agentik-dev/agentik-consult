"""Row cn2-review-edges: the wish-list rows n13 to n21 for `review`; each test names its row.

The fixtures are c3's and c4's: temp repos and a temp home with made-up names, the harness and
the ledger tool as stubs on the temp PATH. No test starts a model or runs an installed tool.
"""

import os
import re
import sys
import time
import unittest

from tests.test_c1_check import CLEAN_SPEC, RECORDED
from tests.test_c3_review import FOUR, GOOD, ReviewBase, answer, fenced
from tests.test_c4_ledger import DIR, FORMAT2, LED, LedgerBase, MERGE
from tests.test_c4_ledger import GOOD as LEDGER_GOOD
from consult import check, ledger, review  # noqa: E402  (test_c1_check puts plugin/lib on sys.path)


class N16Rubric(unittest.TestCase):
    def test_n16_the_ledger_rubric_states_one_keyword_per_statement(self):
        _, text = review.rubric(review.LEDGER)
        self.assertIn("one RFC 2119 keyword", text)
        self.assertIn("MUST NOT", text)
