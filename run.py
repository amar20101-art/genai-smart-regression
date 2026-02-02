from hybrid_matcher import HybridMatcher
from jira_client import fetch_jira_issues

TESTBED_PATH = "data/TestBed.csv"

matcher = HybridMatcher(TESTBED_PATH)

jql = 'project = AUTH AND issuetype = Bug'
issues = fetch_jira_issues(jql, max_results=5)

for _, issue in issues.iterrows():
    print(f"\nJira: {issue['IssueKey']} - {issue['Summary']}")
    tests = matcher.select_tests(
        issue["IssueKey"],
        issue["Summary"],
        top_k=3
    )

    for t in tests:
        print(f"  - {t['TestName']} (score={t['Score']:.3f})")
