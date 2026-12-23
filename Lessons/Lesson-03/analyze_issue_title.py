def analyze_issue_title(title):
    result = title.strip().lower()
    count = len(result)
    return (result, count)

print(analyze_issue_title("  LOGIN BUG  "))

# Test 1: A missing issue file should return "There is no log file yet".
# Test 2: Adding "  Login bug  " should trim it and save "Login bug\n".
# Test 3: A whitespace-only issue should be rejected without creating a file.
# Test 4: Non-numeric menu input should return None instead of crashing.