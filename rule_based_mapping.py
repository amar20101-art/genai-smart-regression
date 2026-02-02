# Jira project → allowed test prefixes
JIRA_TEST_RULES = {
    "AUTH": ["AUTH_"],
    "BILL": ["BILL_"],
    "SCHED": ["SCHED_"],
    "TXN": ["TXN_"],
    "CORE": ["*"]  # unrestricted
}

def get_allowed_prefixes(issue_key: str):
    for jira_prefix, test_prefixes in JIRA_TEST_RULES.items():
        if issue_key.startswith(jira_prefix):
            return test_prefixes
    return []
