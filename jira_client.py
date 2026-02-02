import os
import pandas as pd
from jira import JIRA
from dotenv import load_dotenv

load_dotenv()

def fetch_jira_issues(jql: str, max_results: int = 10):
    jira = JIRA(
        server=os.getenv("JIRA_SERVER"),
        token_auth=os.getenv("JIRA_TOKEN")
    )

    issues = jira.search_issues(jql, maxResults=max_results)
    data = []

    for issue in issues:
        data.append({
            "IssueKey": issue.key,
            "Summary": issue.fields.summary
        })

    return pd.DataFrame(data)
