##Given
issues = [
    {"title": "Login bug", "priority": "high", "status": "open"},
    {"title": "Improve UI", "priority": "low", "status": "open"},
    {"title": "API failure", "priority": "high", "status": "closed"},
    {"title": "Fix database", "priority": "medium", "status": "open"},
    {"title": "Security issue", "priority": "high", "status": "open"}
]

# Task 1 Display all open issues 

def get_open_issue(issues):
    open_issues = []
    for item in issues:
        if item["status"] == "open":
            open_issues.append(item["title"])
    return open_issues

print(get_open_issue(issues))

def get_high_priority_issues(issues):
    high_priority = []
    for item in issues:
            if item["priority"] == "high":
                high_priority.append(item["title"])
    return high_priority

print("----------------------HIGH PRIORITY ISSUES--------------------------------")
print(get_high_priority_issues(issues))

def count_open_issues(issues):
    count = 0
    for item in issues:
        if item["status"] == "open":
            count +=1
    return count

print("----------------------COUNT OF OPEN ISSUES--------------------------------")
print(count_open_issues(issues))
            