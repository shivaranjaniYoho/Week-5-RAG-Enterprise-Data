import os
import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

# Load Jira credentials
load_dotenv()

JIRA_URL = os.getenv("JIRA_URL", "").rstrip("/")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")


def get_jira_issues():
    if not all([JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN]):
        print("Please check your Jira credentials in the .env file.")
        return

    url = f"{JIRA_URL}/rest/api/3/search/jql"

    params = {
        "jql": 'project = "RAG Connector Task 3" ORDER BY created DESC',
        "maxResults": 10,
        "fields": "summary,status,issuetype,created"
    }

    response = requests.get(
        url,
        params=params,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_API_TOKEN),
        headers={"Accept": "application/json"},
        timeout=30
    )

    if response.status_code != 200:
        print("Jira API error:", response.status_code)
        print(response.text)
        return

    data = response.json()
    issues = data.get("issues", [])

    print(f"\nTotal issues retrieved: {len(issues)}\n")

    for number, issue in enumerate(issues, start=1):
        fields = issue.get("fields", {})

        print(f"Issue {number}")
        print("Key:", issue.get("key"))
        print("Summary:", fields.get("summary"))
        print("Status:", fields.get("status", {}).get("name"))
        print("Type:", fields.get("issuetype", {}).get("name"))
        print("-" * 40)


if __name__ == "__main__":
    get_jira_issues()