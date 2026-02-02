import pandas as pd
from semantic_matcher import SemanticMatcher
from rule_based_mapping import get_allowed_prefixes

class HybridMatcher:
    def __init__(self, testbed_csv: str):
        self.testbed = pd.read_csv(testbed_csv)
        self.semantic = SemanticMatcher(testbed_csv)

    def select_tests(self, issue_key: str, summary: str, top_k: int = 5):
        allowed = get_allowed_prefixes(issue_key)

        if not allowed:
            return []

        if "*" in allowed:
            filtered_tests = self.testbed
        else:
            filtered_tests = self.testbed[
                self.testbed["TestName"].str.startswith(tuple(allowed))
            ]

        if filtered_tests.empty:
            return []

        return self.semantic.rank_tests(summary, top_k)
