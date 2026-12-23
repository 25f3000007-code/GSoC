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

## Lesson 03 — File Operations

**Status:** Practiced  
**Date:** 23 December 2026  

### Practical Exercise: Issue Log

Practiced writing issue titles to `issue_log.txt` with append mode and reading the complete file with read mode.

Key operations:

- Used `input()` to receive an issue title.
- Used `with open("issue_log.txt", "a")` to append issue titles.
- Used `file.write(f"{issue} \n")` to save formatted text.
- Used `with open("issue_log.txt", "r")` to open the file for reading.
- Used `file.read()` to retrieve and print the saved issue log.

## Lesson 03 — Completion Update

**Status:** Core concepts completed  
**Date:** 23 December 2026

### Core Concepts

| Component | Assessment |
|---|---|
| String Analyzer | Passed |
| File writing | Passed |
| File reading | Passed |
| Exception handling | Passed |
| Final concept check | 2/2 |

### Strengths

- Writing reusable functions.
- Understanding file modes.
- Returning values from functions.
- Applying exception handling.

### Improvements

- Maintain consistent indentation.
- Use cleaner string formatting.
- Test error conditions independently.