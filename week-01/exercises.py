issue = {
    "title": "Login bug",
    "status": "open",
    "priority": "high"
}

def close_issue(issue):
    issue["status"] = "closed"
    return issue

print(close_issue(issue))