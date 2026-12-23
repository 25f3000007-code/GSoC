# Day 1 — Evaluation Completion Milestone

## Exercise 01 — Calculate average

**Correct · 10/10**

Your implementation:

```python
def calculate_average(a, b, c):
    return (a + b + c) / 3

print(calculate_average(10, 20, 30))
```

**What you did correctly:**

- Defined a function with three parameters.
- Used arithmetic correctly.
- Returned the result instead of just printing it.
- Called the function with arguments.

Output: `20.0`

One small improvement: use spaces around operators for readability.

```python
return (a + b + c) / 3
```

No conceptual mistakes here.

## Exercise 02 — Student profile

**Correct implementation · 18/20**

Your implementation:

```python
profile = {
    "name": "Aditya Roy",
    "age": 20,
    "programming_languages": ["Python"],
}

def get_profile(dictionary, key):
    return dictionary[key]
```

I particularly like that you created a reusable function instead of accessing every value separately.

### Let's understand what you built

**Your dictionary**

| Key | Value |
|---|---|
| `"name"` | **"Aditya Roy"** |
| `"age"` | **20** |
| `"programming_languages"` | **["Python"]** |

Your function receives a dictionary and a key, then retrieves the corresponding value.

### One important concept: Nested data types

Your dictionary contains a list:

```text
"profile" → "programming_languages" → ["Python"]
```

This means you can access individual elements using:

```python
profile["programming_languages"][0]
```

Output:

```text
Python
```

**Your improvement challenge:**

What happens if you execute:

```python
print(profile["email"])
```

There is no `"email"` key.

Think about why this happens. We'll use this to introduce safe dictionary access with `.get()`.

## Exercise 03 — Close an issue

**Correct · 30/30**

Your implementation:

```python
def close_issue(issue):
    issue["status"] = "closed"
    return issue
```

Excellent. This is a practical use of dictionaries.

You changed an existing value using its key.

**Before:** status was `open`

**Operation:**

```python
issue["status"] = "closed"
```

**After:** status is `closed`

### One deeper concept: Mutable objects

Python dictionaries are mutable.

That means your function modifies the original dictionary rather than creating an entirely separate dictionary.

For example:

```python
close_issue(issue)
print(issue["status"])
```

This will print:

```text
closed
```

Even though you didn't assign the returned dictionary to another variable!

This is an important concept when working with real Python libraries.

## Your evaluation

**Lesson 01 score: 58/60 — Strong start**

| Skill | Assessment |
|---|---|
| Functions | Strong |
| Arithmetic | Strong |
| Dictionary creation | Strong |
| Dictionary retrieval | Strong |
| Dictionary mutation | Strong |
| Error handling | Not tested yet |
| Testing | Not tested yet |

## Lesson 02 — Lists, Loops, Conditions & List Comprehensions

**Status:** Completed  
**Date:** 22 December 2026  
**Track:** GSoC 2027 Preparation — Python Fundamentals

### Concepts Learned

- Lists: creation, indexing, mutability, `.append()` and `.remove()`.
- For loops: iterating through collections.
- `range()` for generating number sequences.
- Conditional filtering using `if`.
- Dictionary methods: `.keys()`, `.values()`, `.items()`.
- List comprehensions and conditional list comprehensions.
- Difference between `print()` and `return`.
- Counting matching elements using a counter.

### Practical Project: GitHub Issue Analyzer

Implemented three functions:

1. `get_open_issue(issues)` — returns titles of all open issues. The source currently uses the singular `issue` in this function name.
2. `get_high_priority_issues(issues)` — returns titles of all high-priority issues.
3. `count_open_issues(issues)` — returns the total number of open issues.

#### Code

```python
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
```

### Assessment

- Open issue filtering: Passed.
- High-priority filtering: Passed.
- Open issue counting: Passed.
- Final concept check: Correct.
- Code improvement identified: consistent indentation and descriptive function naming.

### Learning Outcome

I can now iterate through a list of dictionaries, filter records using conditions, collect matching values into a new list, count matching records, and return reusable results from functions.

### Next Lesson

**Lesson 03 — Working with Strings, Files and Exceptions.**

## End of Day — 22 December 2026

Day 1 is complete. The following targets are planned for Day 2:

### Day 2 Targets — Strings, Files and Exceptions

- [ ] Review string indexing and slicing.
- [ ] Practice common string methods and formatted strings.
- [x] Open and read text files.
- [x] Write and append text to files.
- [x] Use `with open(...)` to manage files safely.
- [ ] Handle expected errors with `try` and `except`.
- [ ] Learn when to use `else`, `finally`, and `raise` in exception handling.
- [ ] Complete a small practice task combining file operations and error handling.

## Lesson 03 — Part 1: Strings

**Status:** Passed  
**Date:** 23 December 2026  
**Coding exercise score:** 10/10

### Concepts Passed

- String indexing and negative indexing.
- String slicing.
- Common string methods.
- F-strings.
- Using `len()`.
- Working with tuples.

### Learning Outcome

I can access characters and slices, use string methods and f-strings, measure strings with `len()`, and understand basic tuple usage.

## Lesson 03 — Strings, File Handling & Exceptions

**Status:** Completed  
**Date:** 23 December 2026  
**Project:** Issue Log Manager  
**Assessment:** 9.2/10

### Topics Covered

- String indexing and slicing.
- String methods: `strip()`, `lower()`, `upper()`, `replace()`, `split()`, and `find()`.
- F-strings and formatted output.
- Tuples and multiple return values.
- File handling with `open()`, `read()`, `write()`, and `with`.
- File modes: `r`, `w`, and `a`.
- Exception handling with `try`, `except`, `else`, and `finally`.
- Handling `FileNotFoundError` and `ValueError`.

### String Practice

I created a string analyzer that cleans an issue title and returns both the normalized title and its length.

```python
def analyze_issue_title(title):
    result = title.strip().lower()
    count = len(result)
    return (result, count)

print(analyze_issue_title("  LOGIN BUG  "))
```

**Learning takeaway:** Tuple return values allow one function to return multiple related values. String methods can be chained or combined to normalize and process user input.

### File Operations Practice

I practiced appending issue titles to a text file and reading the saved log.

```python
issue = input("Issue Title: ")

def save_issue(issue):
    with open("issue_log.txt", "a") as file:
        file.write(f"{issue}\n")

def read_issue():
    with open("issue_log.txt", "r") as file:
        return file.read()

save_issue(issue)
print(read_issue())
```

Key file-handling concepts:

- `"a"` creates the file when necessary and appends new text.
- `"r"` reads existing text and raises `FileNotFoundError` if the file does not exist.
- `"w"` creates or overwrites a file.
- `with open(...)` closes the file automatically after the block finishes.

### Exception Handling Practice

I used a `try-except-else-finally` block to handle a missing issue log gracefully.

```python
try:
    result = read_issue()
except FileNotFoundError:
    print("There is no issue log file")
else:
    print(result)
finally:
    print("Code Executed")
```

**Learning takeaway:** `try` contains operations that might fail, `except` handles expected errors, `else` runs only after a successful `try`, and `finally` always runs.

### Practical Project: Issue Log Manager

Built a command-line application that adds issues to `issue.txt`, reads previously saved issues, and provides menu navigation.

```python
def read_issue():
    try:
        with open("issue.txt", "r") as file:
            out = file.read()
    except FileNotFoundError:
        return "There is No Log File Yet"
    else:
        return out


def add_issue(name):
    try:
        with open("issue.txt", "a") as file:
            file.write(f"{name}\n")
    except FileNotFoundError:
        return "There is no file yet"
    else:
        return "Issue added successfully"
```

The menu accepts numeric input, calls the appropriate function, and handles non-numeric input with `ValueError`:

```python
choice = 0

while choice != 3:
    try:
        choice = int(input(
            "1. Add Issue\n"
            "2. View Issue\n"
            "3. Exit\n"
        ))

        if choice == 1:
            issue = input("Enter the issue label: ")
            print(add_issue(issue))
        elif choice == 2:
            print(read_issue())
        elif choice == 3:
            print("Exiting...")
        else:
            print("Invalid Choice")
    except ValueError:
        print("Wrong Input")
```

### Strengths

- Understands function separation and return values.
- Can persist and retrieve text with file operations.
- Understands exception handling and control flow.
- Successfully combines strings, files, functions, loops, conditions, and input validation.

### Areas for Improvement

- Use consistent function names and naming conventions.
- Use f-strings and return strings consistently.
- Correct small typos in messages and function names.
- Validate empty input and menu choices more thoroughly.
- Keep exception handling specific and test missing-file behavior independently.

### Learning Takeaways

- Text files provide simple persistent storage for data between program runs.
- Context managers keep file operations safe and prevent resource leaks.
- Expected exceptions should be handled with specific `except` blocks.
- Returning messages and data from functions makes the command-line interface easier to test.
- Input validation is necessary because `input()` always returns text.

**Final Assessment:** 9.2/10

**Next Milestone:** Lesson 04 — Object-Oriented Programming (OOP).