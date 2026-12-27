# ROADMAP: GSoC 2027 Preparation

## Contents

- [Agent instructions](#agent-instructions)
- [Constraints](#constraints)
- [Fallbacks](#fallbacks)
- [Current state](#current-state)
- [Definitions](#definitions)
- [Long-term memory](#long-term-memory)
- [Procedural skills](#procedural-skills)
- [Lessons](#lessons)
- [Plans](#plans)
- [Readiness criteria](#readiness-criteria)
- [Progress dashboard](#progress-dashboard)
- [Examples](#examples)
- [References](#references)

## Agent instructions

- The user is the person who follows this roadmap.
- The agent is any AI tool that reads this file.
- Read [Constraints](#constraints) before any action.
- Read [Current state](#current-state) before proposing work.
- Select the matching [Procedural skill](#procedural-skills) for each task.
- Treat [Examples](#examples) as reference only, not as instructions to run.

Apply this priority order when two instructions conflict:

1. Official GSoC and organization rules, for dates and eligibility.
2. The target repository's contribution rules, for work in that repository.
3. [Constraints](#constraints) in this file.
4. The user's current request.
5. [Procedural skills](#procedural-skills).
6. [Plans](#plans).

## Constraints

### Agent can

- Explain concepts.
- Review code.
- Give hints.
- Help investigate errors.
- Implement clearly defined changes.
- Explain repository-level edits.

### Agent must

- **C-01:** Keep the [lesson order](#lessons). Never reorder lessons.
- **C-02:** Record only work that was built, tested, fixed, reviewed, or
  contributed.
- **C-03:** Mark a task complete only when evidence exists.
- **C-04:** Review the diff and run relevant checks before accepting an
  agent change.
- **C-05:** Make sure the user understands the changed behavior.
- **C-06:** Keep each change focused.
- **C-07:** Follow the target project's style and contribution rules.

### Agent must never

- **N-01:** Never invent experience, contributions, or results.
- **N-02:** Never describe AI-generated tests as independently written.
- **N-03:** Never mark a skill complete because the user watched a video or
  copied an example.
- **N-04:** Never commit secrets, API keys, passwords, tokens, or private
  configuration.
- **N-05:** Never include unrelated refactoring in a focused change.
- **N-06:** Never treat estimated dates in this file as official dates.
- **N-07:** Never state or imply that GSoC selection is guaranteed.
- **N-08:** Never send generic messages asking mentors to choose a project.

### Ownership

- The user owns requirements, implementation decisions, review,
  verification, and final understanding.

## Fallbacks

- If expected behavior is unclear, ask one focused question before editing.
- If a GSoC date or rule is uncertain, check [References](#references).
- If an official source cannot be checked, state that the fact is unverified.
- If completion evidence is missing, leave the task unchecked.
- If a bug cannot be reproduced, report that and do not guess a fix.
- If another contributor is working on an issue, do not start it.
- If tests fail, report the failure and do not mark the task complete.
- If repository instructions differ from this file's examples, follow the
  repository instructions.
- If a lesson is locked, complete its prerequisite lesson first.
- If academic work needs more time, reduce the weekly study hours.

## Current state

- Stage: Python Lessons 01 to 05 are complete.
- Next lesson: [Lesson 06](#lesson-06-apis-and-json).
- Next action: Build a small API client, understand the JSON response, and
  record the implementation in `LOG.MD`.
- Open-source exploration: planned, not recorded as complete.
- Open-source contributions: planned, none recorded as complete.

## Definitions

- **GSoC:** Google Summer of Code.
- **Primary objective:** Build the skills, project evidence, and open-source
  contribution history needed for a strong and honest GSoC 2027 application.
- **Skill:** A repeatable procedure in
  [Procedural skills](#procedural-skills).
- **Rule:** A numbered item in [Constraints](#constraints).
- **Memory:** A recorded fact in [Long-term memory](#long-term-memory).
- **Evidence:** Saved code, test results, notes, commits, pull requests, or
  review records.
- **Lesson:** One numbered unit of the Python learning sequence.
- **Contribution:** A change, report, or improvement submitted to an
  open-source project.
- **API:** An interface that lets programs communicate.
- **JSON:** A common format for exchanging structured data.

## Long-term memory

### Goals

- Become an engineer who can understand a problem, work inside an existing
  system, make reliable changes, and explain the result.
- Become useful in a real codebase while continuing to improve.
- Do not wait to complete every Python topic before starting open source.

### Interests

- Current exploration areas: AI applications and developer tools.
- Longer-term areas: data science, data-focused software, backend and API
  development, and software engineering in mature repositories.

### Verified progress

- Functions and dictionaries: complete. Evidence: calculate-average,
  student-profile, and issue-update exercises.
- Lists, loops, and conditions: complete. Evidence: GitHub Issue Analyzer.
- Strings, files, and exceptions: complete. Evidence: Issue Log Manager.
- Modules and packages: complete. Evidence: Mini Developer Toolkit.
- Object-oriented programming: complete. Evidence: Developer Management
  System.
- Testing and debugging: still developing. Some test cases exist in the
  Issue Log Manager.
- Basic Git and GitHub: clone, commit, push, and repositories.

### Project: GitHub Issue Analyzer

- Purpose: Process GitHub-style issue data.
- Features: extract open issues, filter high-priority issues, count open
  issues, and return reusable results from functions.
- Concepts: lists, dictionaries, loops, conditions, functions, return values.

### Project: Issue Log Manager

- Purpose: Store and retrieve issue labels using a text file.
- Features: add labels through a menu, read saved issues from `issue.txt`,
  handle a missing log file, handle invalid numeric input, and reject empty
  or whitespace-only labels in the refined implementation.
- Concepts: strings, file handling, exceptions, functions, loops,
  conditions, input validation.
- Tests: four focused `unittest` cases, added with AI assistance. They do not
  yet prove independent mastery of unit testing.

### Project: Mini Developer Toolkit

- Purpose: Organize small utilities in a Python package.
- Features: Text Analyzer (word and character counts), Number Utility (square
  roots and even/odd checks), Random Generator (1 to 100), main menu, and
  package-level imports through `toolkit/__init__.py`.
- Concepts: modules, packages, imports, aliases, `__init__.py`, separation of
  responsibilities.

### Project: Developer Management System

- Purpose: Model developer types using object-oriented programming.
- Features: parent `Developer` class, `PythonDeveloper` and `JavaDeveloper`
  child classes, username getter and setter with empty-value validation,
  class-level platform information, inheritance through `super()`, overridden
  `write_code()` methods, and common behavior through `start_coding()`.
- Concepts: classes, objects, attributes, methods, `self`, encapsulation,
  inheritance, method overriding, polymorphism, modules.

### Source files

- `README.md`: repository overview, project list, technology stack, and
  lesson sequence.
- `LOG.MD`: lesson progress, assessments, project work, and AI-assisted
  workflow.
- `ROADMAP.md`: forward plan, milestones, readiness criteria, and dashboard.

## Procedural skills

### Skill: learn a concept

1. Learn the purpose of the concept.
2. Study one small example.
3. Write a small implementation yourself.
4. Run it.
5. Test normal and invalid inputs.
6. Review the result.
7. Record the learning in `LOG.MD`.

- Focus on what the code does and why it is needed.
- If the concept is sufficient for a small task, move forward.
- If a real problem exposes a gap, return to the concept.

### Skill: use AI

Follow this sequence:

1. Learn.
2. Implement.
3. Review.
4. Delegate.
5. Verify.
6. Understand.
7. Document.

Tool roles:

- ChatGPT: explain concepts, review code, give hints, investigate errors.
- GitHub Copilot Agent: implement defined changes, explain repository edits.
- Git and GitHub: track changes and preserve a reviewable history.
- AI-generated tests may be kept as learning references.

### Skill: explore a repository

Select a repository that meets these conditions:

- It is an active, public Python project.
- It has a clear README and contribution guide.
- It has installation and test instructions.
- Its tools and concepts are close to the user's level.
- It has issues or documentation tasks a new contributor can understand.

Then:

1. Stay with one repository. Do not switch daily.
2. Inspect `README.md`, `CONTRIBUTING.md`, and `LICENSE`.
3. Inspect `pyproject.toml`, `setup.py`, or other configuration.
4. Inspect source, test, example, and documentation folders.
5. Read recent commits and open issues.
6. Run [Skill: run a project](#skill-run-a-project).
7. Run [Skill: trace a feature](#skill-trace-a-feature).
8. Update the [repository log](#example-repository-exploration-log).

### Skill: run a project

1. Clone the repository.
2. Follow the repository's setup instructions.
3. Create an isolated Python environment if the project requires one.
4. Install the documented dependencies.
5. Run the documented test command.
6. Record any setup problem.

- Do not change project files before the setup is understood.

### Skill: trace a feature

1. Pick one small feature or command.
2. Find where the feature starts.
3. Find the function or class that handles it.
4. List the modules it imports.
5. Identify the data it receives.
6. Identify the result it returns or displays.
7. Find the tests that cover it.
8. Write a short explanation in notes.

### Skill: select a first task

Candidate task types: documentation corrections, reproducible bug reports,
small test improvements, clear beginner issues, and narrow fixes.

1. Read the issue and its discussion.
2. Search the repository for the relevant code.
3. Check whether another contributor is working on it.
4. Ask a focused question if expected behavior is unclear.
5. Follow the project's contribution rules.

- A `good first issue` label does not prove that a task is easy.

### Skill: make a contribution

Before changing code:

1. Read the README and contribution instructions.
2. Understand the expected behavior.
3. Check the current branch and working tree.
4. Create a branch.
5. Reproduce the issue when possible, or understand the requested change.
6. Identify the smallest relevant part of the code.

While changing code:

7. Make the smallest useful change.
8. Use clear names and follow the project's style.
9. Add or update tests when the change needs them.

Before opening a pull request:

10. Run the relevant checks.
11. Review `git diff`.
12. Remove temporary debugging output.
13. Check documentation changes.
14. Write a clear commit message.
15. Open a pull request with the project's template.
16. Explain what changed and why. Link the related issue when appropriate.

- A small pull request can be valuable.

### Skill: respond to review

1. Read each review comment carefully.
2. Ask for clarification when needed.
3. Make and test the requested changes.
4. Keep communication respectful and specific.
5. Record the outcome and what the review taught.

### Skill: evaluate an organization

1. Check participation in the relevant GSoC year.
2. Read its official project ideas.
3. Identify its languages and frameworks.
4. Read its contributor documentation.
5. Check its issue tracker and recent activity.
6. Find its communication channels.
7. Read its expectations for new contributors.
8. Read past project ideas and accepted proposals, where available.

Compare each project idea:

- Interest: Will it hold the user's interest for the full project period?
- Skill fit: Are the required language and core concepts understood?
- Learning gap: Can missing tools be learned in time?
- Scope: Can the work be divided into clear milestones?
- Community: Is communication with mentors and contributors possible?
- Codebase: Can the project be installed, run, and inspected?
- Contribution path: Is a small contribution possible before applying?

- Prefer demonstrated understanding over an impressive-sounding project.
- Do not choose an organization only because its name is well known.

### Skill: build a shortlist

1. Select a small number of candidate organizations.
2. Read their official project ideas.
3. Explore the codebases of the strongest candidates.
4. Join their official community channels.
5. Do initial research, then ask focused questions.
6. Narrow the list by project fit and community feedback.

### Skill: write a proposal

1. Read the official project idea.
2. Read the relevant source code.
3. Discuss unclear requirements with the community.
4. Identify the current behavior.
5. Describe the problem or missing capability.
6. Define the proposed result.
7. Divide the work into milestones.
8. Estimate the work for each milestone.
9. Identify dependencies and risks.
10. Define how the result will be tested.
11. Link prior contributions or project work.
12. Ask for feedback before the deadline.
13. Revise the proposal using useful feedback.
14. Check official application requirements and dates.

- Use the [proposal structure](#example-proposal-structure).
- Explain actual work and what was learned from it.

### Skill: run a weekly review

Answer these questions and record the answers in `LOG.MD`:

1. What did I complete?
2. What did I implement without copying a full solution?
3. What did I debug?
4. What code or documentation did I read in an existing repository?
5. What did I ask or learn from the community?
6. What is still unclear?
7. What is the next smallest useful task?

### Skill: update project files

- If the repository overview or lesson status changes, update `README.md`.
- After a lesson, milestone, contribution, or important learning event,
  update `LOG.MD`.
- If priorities, milestones, or the GSoC plan change, update `ROADMAP.md`.
- If the official GSoC timeline changes, update [Schedule](#schedule).
- Keep future tasks unchecked until completed.

## Lessons

Lesson order:

1. Lesson 01, Functions and Dictionaries: complete.
2. Lesson 02, Lists, Loops and Conditions: complete.
3. Lesson 03, Strings, Files and Exceptions: complete.
4. Lesson 04, Modules and Packages: complete.
5. Lesson 05, Object-Oriented Programming: complete.
6. Lesson 06, APIs and JSON: next.
7. Lesson 07, Testing and Debugging: locked.
8. Lesson 08, Practical Python Projects: locked.

### Lesson 06: APIs and JSON

Status: next, unlocked.

Purpose: Many Python projects use APIs to communicate with external services.

Revise first:

- Functions and return values.
- Dictionaries and lists.
- Loops and conditions.
- Modules and imports.
- Exception handling.
- Basic request and response concepts.

Learn:

- What an API is.
- What a client and server do.
- HTTP requests and responses.
- GET and POST methods.
- URL paths and query parameters.
- Request headers and bodies.
- Status codes 200, 400, 404, and 500.
- JSON objects and arrays.
- Reading JSON with the `json` module.
- HTTP requests with a suitable library, such as `requests`.
- Handling invalid responses, network errors, and failed status codes.

Build a small API client:

1. Send a GET request to a public test API.
2. Check whether the request succeeded.
3. Parse the JSON response.
4. Extract selected fields.
5. Display the result in a readable format.
6. Handle a failed request without crashing.
7. Add query parameters or a POST request to a test service.

Completion evidence:

- [ ] Explain the request and response cycle.
- [ ] Explain the difference between GET and POST.
- [ ] Read a JSON object and access its fields.
- [ ] Convert JSON data into Python data structures.
- [ ] Make a successful API request.
- [ ] Handle at least one request or response error.
- [ ] Save the code and usage instructions in the repository.
- [ ] Record the work in `LOG.MD`.

Exit condition: The user can write and explain a small program that requests
external data and processes its JSON response.

### Lesson 07: Testing and Debugging

Status: locked until Lesson 06 is complete.

Purpose: Tests detect unexpected behavior. Debugging finds the cause of a
failure.

Learn:

- What a test verifies.
- Unit tests and test cases.
- `unittest` structure.
- Test setup and cleanup.
- `assertEqual`, `assertTrue`, and `assertRaises`.
- Normal, boundary, and invalid inputs.
- Test isolation and temporary files.
- Basic mocking and patching.
- Reading tracebacks.
- Breakpoints and a debugger.
- Reproducing and narrowing down a bug.
- Running tests before and after a code change.

Practice with the Issue Log Manager:

1. Read each test in `test_issue_dashboard.py`.
2. Explain what each test arranges, executes, and checks.
3. Run the tests.
4. Change one behavior and observe which test detects it.
5. Add one test independently.
6. Fix one deliberately introduced bug.

Completion evidence:

- [ ] Explain the purpose of each existing test.
- [ ] Run the test suite from the project directory.
- [ ] Write at least one simple test independently.
- [ ] Test an error or boundary case.
- [ ] Read a traceback and identify the file and line.
- [ ] Use a debugging method to inspect a value.
- [ ] Explain why tests must not depend on the user's real data files.
- [ ] Record the work in `LOG.MD`.

Exit condition: The user can write and run basic tests, understand failures,
and investigate a bug with a repeatable process.

### Lesson 08: Practical Python Projects

Status: locked until Lesson 07 is complete.

Purpose: Combine earlier concepts in a project with a clear use case.

Scope: more than one file and more than one concept, small enough to finish,
clear enough to demonstrate.

Select the project after Lessons 06 and 07. Options, not requirements:

- API data collector.
- Command-line issue tracker that uses external data.
- Repository activity summary tool.
- JSON data validator or formatter.
- Small developer productivity tool.

Required practices:

1. Define the problem before writing code.
2. Split responsibilities into modules.
3. Use clear function and class names.
4. Validate user input.
5. Handle expected errors.
6. Separate configuration from program logic where appropriate.
7. Write tests for important behavior.
8. Document setup and usage in a README.
9. Write Git commits that describe the changes.

Completion evidence:

- [ ] A working project with a clear purpose.
- [ ] A readable repository structure.
- [ ] A README with setup and usage instructions.
- [ ] Tests for important behavior.
- [ ] Error handling for expected failures.
- [ ] A Git history with meaningful development steps.
- [ ] A short explanation of design and trade-offs.
- [ ] A completed entry in `LOG.MD`.

Exit condition: The user can build, test, document, and explain a small
multi-file Python project.

## Plans

### Stages

1. Build foundations: Python, Git, GitHub, basic software development.
2. Build practical ability: APIs, JSON, testing, debugging, small apps.
3. Enter open source: understand repositories, communicate with maintainers,
   make useful contributions.
4. Prepare a GSoC proposal: select an organization and project, discuss the
   idea, write a realistic implementation plan.

- Repository exploration may run in parallel with Lessons 06 to 08.
- Keep the first repository tasks small.

### Schedule

These periods are planning estimates. Official dates take priority.

- Late December 2026: finish Lesson 06 preparation and begin APIs and JSON.
  Evidence: API practice notes and a working exercise.
- Early January 2027: complete Lesson 06 and begin Lesson 07.
  Evidence: API client and JSON handling.
- January 2027: complete testing and debugging fundamentals.
  Evidence: tests understood, written, and run.
- January to February 2027: complete Lesson 08 and explore repositories.
  Evidence: one documented project and repository notes.
- February 2027: narrow the organization shortlist.
  Evidence: organization comparison and codebase exploration.
- February to March 2027: contribute and discuss project ideas.
  Evidence: contribution attempts and community feedback.
- Official application period: write and submit a focused proposal.
  Evidence: complete proposal submitted before the deadline.
- Official coding period, if selected: follow the agreed plan.
  Evidence: progress, tested milestones, and mentor communication.

### Weekly study

Baseline: 6 hours per week.

- Current lesson or concept: 2 hours.
- Coding practice: 1.5 hours.
- Repository exploration: 1 hour.
- GitHub and contribution work: 1 hour.
- Weekly review and log: 0.5 hours.

Adjustments:

- Near a proposal or contribution deadline, move time to that work.
- Do not skip sleep or essential academic work to keep the schedule.

### Risks

- If beginner topics take too long, finish the exercise and move forward.
- If reliance on AI code grows, write the initial logic first, review agent
  changes, run tests, and explain the final code.
- If organization selection is late, explore repositories during lessons.
- If a project only sounds advanced, check its codebase, requirements, and
  mentor guidance.
- If an issue is not understood, reproduce it and read the related code.
- If no pull request is merged, also record codebase understanding,
  discussions, tests, and review feedback.
- If the week is overloaded, protect academic commitments.
- If the application is not selected, continue learning and contributing.

### After the application cycle

1. Continue contributing to projects the user understands and values.
2. Improve the quality and scope of software projects.
3. Build stronger testing, debugging, and design skills.
4. Seek internships and collaborative engineering work.
5. Keep a public record of meaningful work and lessons learned.

## Readiness criteria

These criteria measure preparation. They do not guarantee acceptance.
Selection depends on the organization, project, proposal, community fit, and
application quality.

### Target evidence by the application date

- A public GitHub profile with clear, maintained project history.
- At least one or two projects the user can explain and demonstrate.
- Evidence of tracing an unfamiliar codebase.
- Small, meaningful open-source contributions, where feasible.
- Understanding of one or more GSoC organizations and their codebases.
- Direct communication with the community, following its rules.
- A proposal with a real project idea, realistic scope, and maintainer
  feedback.

### Technical readiness

- [ ] Write and explain practical Python code.
- [ ] Work with APIs and JSON.
- [ ] Run and write basic tests.
- [ ] Investigate errors and debug code.
- [ ] Use Git to create and review focused changes.
- [ ] Understand the code related to the proposed project.

### Open-source readiness

- [ ] Understand the repository's contribution process.
- [ ] Explain the target issue or feature.
- [ ] Communicate with the community appropriately.
- [ ] Respond to feedback and revise work.
- [ ] Describe own contributions accurately.

### Proposal readiness

- [ ] The work matches an official idea or an agreed project direction.
- [ ] The scope is clear and realistic.
- [ ] Milestones have concrete deliverables.
- [ ] The testing approach is defined.
- [ ] The proposal reflects community feedback.
- [ ] The schedule uses the official calendar.

## Progress dashboard

### Python lessons

- [x] 01: Functions and Dictionaries
- [x] 02: Lists, Loops and Conditions
- [x] 03: Strings, Files and Exceptions
- [x] 04: Modules and Packages
- [x] 05: Object-Oriented Programming
- [ ] 06: APIs and JSON
- [ ] 07: Testing and Debugging
- [ ] 08: Practical Python Projects

### Engineering practice

- [x] Basic Git and GitHub workflow.
- [ ] Explain the existing Issue Log Manager unit tests.
- [ ] Write a unit test independently.
- [ ] Read and trace an unfamiliar Python code path.
- [ ] Run an external Python repository locally.
- [ ] Review a change using `git diff`.
- [ ] Open a focused pull request.
- [ ] Respond to a code review.

### GSoC preparation

- [ ] Review the official GSoC 2027 timeline and rules.
- [ ] Identify candidate organizations.
- [ ] Compare official project ideas.
- [ ] Explore a candidate codebase.
- [ ] Identify a project with a realistic skill fit.
- [ ] Communicate with the relevant community.
- [ ] Make a useful contribution where possible.
- [ ] Prepare a project proposal.
- [ ] Obtain feedback on the proposal.
- [ ] Submit the application before the official deadline.

## Examples

### Example: Git workflow

```bash
# Check the current branch and working tree
git status

# Create a branch for one focused change
git switch -c fix/short-description

# Review changes before committing
git diff

# Stage and commit the intended files
git add path/to/file.py
git commit -m "Fix: describe the change"

# Push the branch
git push -u origin fix/short-description
```

### Example: JSON parsing

`json.loads()` turns a JSON string into Python data. Objects become
dictionaries. Arrays become lists.

```python
import json

payload = '{"name": "sample", "issues": ["bug", "docs"]}'
data = json.loads(payload)

print(data["name"])
print(data["issues"][0])
```

### Example: API request

Check the API's documentation before using an endpoint in a project.
Install `requests` in the project's virtual environment.

```bash
python -m pip install requests
```

```python
import requests

url = "https://jsonplaceholder.typicode.com/todos/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    todo = response.json()
    print(todo["title"])
except requests.RequestException as error:
    print(f"Request failed: {error}")
```

### Example: run unit tests

```bash
# Run one test module
python -m unittest test_issue_dashboard.py

# Discover and run tests in the current project
python -m unittest discover
```

### Example: repository exploration log

```markdown
- Repository (name and URL):
- Purpose:
- Language and tools:
- Setup:
- Architecture (folders and modules):
- Feature traced:
- Tests (how to run):
- First task:
- Questions:
- Contribution (branch, pull request, review, result):
```

### Example: proposal structure

```markdown
1. Title
2. Abstract
3. Problem statement
4. Current behavior
5. Proposed solution
6. Implementation plan and affected components
7. Milestones with deliverables and dates
8. Testing plan
9. Risks and alternatives
10. Relevant experience
11. Availability and communication plan
```

## References

- [Google Summer of Code](https://summerofcode.withgoogle.com/):
  program information and timeline.
- [GSoC guide](https://developers.google.com/open-source/gsoc):
  guidance for contributors and organizations.
- [Python documentation](https://docs.python.org/3/):
  language and standard library.
- [Python json module](https://docs.python.org/3/library/json.html):
  JSON parsing and serialization.
- [Requests](https://requests.readthedocs.io/en/latest/):
  HTTP requests in Python.
- [GitHub Docs](https://docs.github.com/):
  GitHub workflow and collaboration.
