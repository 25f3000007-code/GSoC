def analyze_issue_title(title):
    result = title.strip().lower()
    count = len(result)
    return (result, count)

print(analyze_issue_title("  LOGIN BUG  "))