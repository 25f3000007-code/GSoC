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

def read_issues():
    with open("issue_log.txt", "r") as file:
        return file.read()

save_issue(issue)
print(read_issues())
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
    result = read_issues()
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
def read_issues():
    try:
        with ISSUE_FILE.open("r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "There is no log file yet"


def add_issue(name):
    name = name.strip()
    if not name:
        return "Issue cannot be empty"

    with ISSUE_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{name}\n")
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
            print(read_issues())
        elif choice == 3:
            print("Exiting...")
        else:
            print("Invalid Choice")
    except ValueError:
        print("Wrong Input")
```

### Testing

The Issue Log Manager has focused `unittest` cases covering:

| Test case | Expected result |
|---|---|
| Missing `issue.txt` | Return a clear no-log-file message |
| Add `"  Login bug  "` | Create the file and save `"Login bug\n"` |
| Add an empty or whitespace-only label | Reject the issue without creating a file |
| Enter non-numeric menu input | Return `None` and display `"Wrong Input"` |

Run the tests from the project directory:

```powershell
python -m unittest test_issue_dashboard.py
```

### Strengths

- Understands function separation and return values.
- Can persist and retrieve text with file operations.
- Understands exception handling and control flow.
- Successfully combines strings, files, functions, loops, conditions, and input validation.

### Areas for Improvement

- Keep function names consistent and describe their behavior clearly.
- Add tests as behavior grows beyond the initial project.
- Continue validating edge cases such as file permissions and invalid menu choices.

### Learning Takeaways

- Text files provide simple persistent storage for data between program runs.
- Context managers keep file operations safe and prevent resource leaks.
- Expected exceptions should be handled with specific `except` blocks.
- Returning messages and data from functions makes the command-line interface easier to test.
- Input validation is necessary because `input()` always returns text.

**Final Assessment:** 9.2/10

**Next Milestone:** Lesson 04 — Modules & Packages.

## AI-Integrated Development Workflow

**Date:** 23 December 2026
**Project:** Issue Log Manager
**Tools:** ChatGPT, GitHub Copilot Agent, GitHub

### Development Approach

I am experimenting with an AI-integrated software development workflow instead of relying exclusively on manual implementation or AI-generated code.

The development process followed this cycle:

1. **Fundamentals-first learning:** Learned Python concepts and implemented the initial Issue Log Manager independently through practical exercises.
2. **AI-assisted code review:** Used ChatGPT to identify code-quality improvements, unnecessary exception handling, naming inconsistencies and missing testing coverage.
3. **Agent-assisted implementation:** Used GitHub Copilot Agent to implement the suggested improvements directly in the repository.
4. **Project refinement:** Updated the project structure, implementation, tests and documentation.
5. **Continuous learning:** Retained AI-generated test cases as learning material to revisit and understand progressively.

### Changes Implemented with GitHub Copilot Agent

- `README.MD`: Marked Lesson 03 as completed and corrected the learning roadmap.
- `IssueDashboard.py`: Removed unnecessary append-mode exception handling and standardized function names.
- `test_issue_dashboard.py`: Added four focused unit tests.
- `LOG.MD`: Documented testing cases and aligned Lesson 04 with Modules & Packages.

### Current Learning Status

I can independently implement basic Python functions, loops, conditions, file handling and exception handling.

However, I am still developing my understanding of unit testing and automated test structures. I currently cannot independently explain every test in `test_issue_dashboard.py`.

These tests are being retained as a learning reference rather than treated as proof of complete testing knowledge.

### Unit-Test Example

The test file uses `unittest` to verify one behavior at a time. Temporary storage prevents tests from modifying the repository's real `issue.txt` file.

```python
def test_read_missing_file(self):
    with patch.object(IssueDashboard, "ISSUE_FILE", self.issue_file):
        self.assertEqual(
            IssueDashboard.read_issues(),
            "There is no log file yet",
        )
```

**Code concepts demonstrated:**

- `unittest.TestCase` groups related tests.
- `setUp()` creates temporary test resources before each test.
- `tearDown()` removes those resources after each test.
- `patch.object()` temporarily replaces the issue-file path.
- `assertEqual()` verifies that actual behavior matches the expected result.

### Implementation Example

Append mode can create the file automatically, so append operations do not need `FileNotFoundError` handling.

```python
def add_issue(name):
    name = name.strip()
    if not name:
        return "Issue cannot be empty"

    with ISSUE_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{name}\n")
    return "Issue added successfully"
```

This function also validates empty input before opening or creating the issue file.

### Development Philosophy

My intended workflow is:

**Learn → Implement → Review → Delegate → Verify → Understand → Document**

The objective is not to let AI replace programming fundamentals, but to use AI agents to improve development speed, code quality and exposure to professional engineering practices.

I remain responsible for understanding the requirements, reviewing changes, verifying implementations and progressively learning the concepts behind AI-assisted modifications.

### Future Learning Objectives

- Understand the structure and purpose of every unit test.
- Learn assertions, test cases and test-driven development fundamentals.
- Become comfortable reviewing Git diffs and agent-generated changes.
- Learn debugging and software testing independently.
- Apply AI agents to progressively larger development tasks.

**Key Principle:** AI can assist with implementation, but engineering understanding and ownership must remain with me.

## Lesson 04 — Modules & Packages

**Status:** Completed  
**Date:** 24 December 2026  
**Final Score:** 9.4/10  
**Project:** Mini Developer Toolkit

### Topics Covered

- Python modules and their purpose.
- Built-in functions versus standard library modules.
- `import`, `from ... import`, and aliases.
- Creating custom modules.
- Python packages and folder structures.
- `__init__.py` and relative imports.
- Separating program responsibilities across modules.

### Practical Work

1. Created `student.py` and imported its function into `main.py`.
2. Practised standard library modules using `math` and `random`.
3. Created custom modules and imported their functions.
4. Built the Mini Developer Toolkit using a package-based structure.

### Capstone Features

- Text Analyzer — counts words and characters.
- Number Utility — calculates square roots and checks even or odd values.
- Random Generator — generates a random number from 1 to 100.
- Main menu interface.
- Package-level function imports through `toolkit/__init__.py`.

### Assessment

| Area | Result |
|---|---|
| Module fundamentals | 4/4 |
| Import styles | Completed |
| Standard library concept check | Correct |
| Custom modules | Completed |
| Packages and `__init__.py` | 3/3 |
| Final assessment MCQs | 5/5 |
| Code prediction | Correct |
| Package import prediction | Correct |
| Student module exercise | 10/10 |
| Mini Developer Toolkit | 9/10 |

### Key Learning

Modules help organize reusable code, while packages group related modules into a structured project. Separating responsibilities improves maintainability and makes code easier to reuse.

`main.py` manages the program flow, while each toolkit module handles a focused responsibility. When `main.py` imports `toolkit`, Python loads the package and the functions exposed through `toolkit/__init__.py` become available to the application.

### Reflection

I learned to organize a Python project across multiple files and packages. I also practised debugging import paths and module filenames, using aliases and exposing package functions through `__init__.py`.

**Next focus:** Object-Oriented Programming — Lesson 05.

## Lesson 05 — Object-Oriented Programming

**Status:** Completed  
**Date:** 27 December 2026  
**Final Score:** 9.5/10  
**Assessment:** 8/8 (100%)  
**Project:** Developer Management System

### Topics Covered

- Classes and objects.
- Attributes and methods.
- The `__init__()` constructor.
- The purpose of `self`.
- Instance attributes versus class attributes.
- Encapsulation with private-style attributes and getters/setters.
- Inheritance and `super()`.
- Method overriding.
- Polymorphism through common methods.
- Organizing classes and application code into separate modules.

### Performance Breakdown

| Topic | Result |
|---|---|
| Classes and Objects | 9.5/10 |
| Attributes and Methods | 10/10 |
| `__init__()` Constructor | 10/10 |
| Understanding `self` | 8/10 |
| Instance vs Class Attributes | 10/10 |
| Encapsulation | 10/10 |
| Inheritance | 9.5/10 |
| Polymorphism | 9.2/10 |
| Mini OOP Project | 10/10 |

### Final Project

Created the Developer Management System with the following structure:

```text
DeveloperManagementSystem/
├── main.py
└── developer.py
```

### Project Features

- Created a parent `Developer` class.
- Implemented `PythonDeveloper` and `JavaDeveloper` child classes.
- Used private-style attributes and getter/setter methods.
- Initialized inherited state with `super().__init__()`.
- Overrode `write_code()` in the child classes.
- Applied polymorphism through `start_coding()`.
- Separated class definitions from application execution.
- Verified platform information, framework information, username updates and empty-username validation.

### Testing

- Verified Python and Java developer objects.
- Verified username updates.
- Verified empty username validation.
- Verified that invalid updates preserve the previous username.
- Verified framework and platform output.
- Verified common polymorphic function behavior.

### Key Learning

Object-oriented programming provides a way to represent related data and behavior through classes and objects. Inheritance reuses parent functionality, while method overriding and polymorphism allow child classes to provide specialized behavior.

Separating the `Developer` classes from the application entry point also improved the project structure and made each file's responsibility clearer.

### Areas to Improve

- Independent design and problem decomposition.
- Applying OOP concepts to unfamiliar requirements.
- Consistent `snake_case` naming conventions.
- Unit testing and test-driven development.
- Reviewing and understanding larger codebases.

### Learning Outcome

I can now implement the fundamental OOP concepts in Python.

I understand the difference between initializing attributes and accessing data. I can use inheritance to reuse parent functionality and method overriding to provide specialized behavior.

### Roadmap Status

- 01 — Functions & Dictionaries — Complete
- 02 — Lists, Loops & Conditions — Complete
- 03 — Strings, Files & Exceptions — Complete
- 04 — Modules & Packages — Complete
- 05 — Object-Oriented Programming — Complete
- 06 — APIs & JSON — Unlocked
- 07 — Testing & Debugging
- 08 — Practical Python Projects

**Next focus:** APIs & JSON.
