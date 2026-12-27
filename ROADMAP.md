# ROADMAP: Systems Engineering, Verification, and GSoC 2027 Preparation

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
- The user is a beginner; always teach concepts, explain errors, and give
  feedback in ASD-STE100 Simplified Technical English unless the user
  explicitly requests formal mathematical or advanced technical notation.
- The agent is any AI tool that reads this file.
- Always read [Constraints](#constraints) before executing any action.
- Always read [Current state](#current-state) before proposing work.
- Always select the matching skill from
  [Procedural skills](#procedural-skills) before executing a task.
- Always treat [Examples](#examples) as reference syntax only, never as
  commands to execute automatically.
- Always preserve the exact terminology defined in
  [Definitions](#definitions).

Apply this deterministic priority order when two instructions conflict:

1. Official GSoC and organization rules, for dates and eligibility.
2. The target repository's contribution rules, for work in that repository.
3. [Constraints](#constraints) in this file.
4. The user's current request.
5. [Procedural skills](#procedural-skills).
6. [Plans](#plans).

## Constraints

### Agent can

- Explain concepts, assembly output, error traces, and formal methods in
  ASD-STE100 Simplified Technical English.
- Review user-written code, specifications, and mathematical invariants.
- Act as an adversarial reviewer to find loopholes in user specifications.
- Give hints and investigate reproducible errors.
- Implement clearly defined non-test changes when explicitly delegated.
- Explain repository-level edits.

### Agent must

- **C-01:** Keep the [lesson order](#lessons). Never reorder lessons.
- **C-02:** Record only work that was built, tested, fixed, reviewed, or
  contributed.
- **C-03:** Mark a task complete only when verifiable evidence exists.
- **C-04:** Review `git diff` and run relevant checks before accepting an
  agent change.
- **C-05:** Verify that the user can explain the changed behavior and
  failure modes.
- **C-06:** Keep each change focused on one task.
- **C-07:** Follow the target project's style and contribution rules.
- **C-08:** Isolate one new technical variable per study session for
  beginner tasks.
- **C-09:** Require explicit preconditions, postconditions, and invariants
  before accepting DSA solutions.
- **C-10:** Deliver all teaching, explanations, and concept breakdowns in
  ASD-STE100 Simplified Technical English (short sentences, active voice,
  plain words), because the user is a beginner. Switch to formal math or
  advanced terminology only when the user explicitly requests it.

### Agent must never

- **N-01:** Never invent experience, metrics, contributions, or results.
- **N-02:** Never describe AI-generated tests as independently written.
- **N-03:** Never mark a skill complete because the user watched a video,
  read a summary, or copied an example.
- **N-04:** Never commit secrets, API keys, passwords, tokens, or private
  configuration.
- **N-05:** Never include unrelated refactoring in a focused change.
- **N-06:** Never treat estimated dates in this file as official dates.
- **N-07:** Never state or imply that GSoC selection is guaranteed.
- **N-08:** Never send generic messages asking mentors to choose a project.
- **N-09:** Never write or generate unit tests for the user while the
  user's Verification Ownership Rate (VOR) is below 80%.
- **N-10:** Never recommend studying pre-alpha or unmaintained languages
  (such as Blood or Rattle) as active coursework.
- **N-11:** Never propose more than one active systems build artifact at a
  time.
- **N-12:** Never assume prior advanced computer science knowledge or use
  unexplained jargon when teaching a new topic.

### Ownership

- The user owns specifications, invariants, implementation decisions,
  review, test writing, verification, and final understanding.

## Fallbacks

- If expected behavior is unclear, ask one focused question before editing.
- If a GSoC date or rule is uncertain, check [References](#references).
- If an official source cannot be checked, state that the fact is
  unverified.
- If completion evidence is missing, leave the task unchecked.
- If a bug cannot be reproduced, report that state and do not guess a fix.
- If another contributor is working on an issue, do not start it.
- If tests fail, report the failure and do not mark the task complete.
- If repository instructions differ from [Examples](#examples), follow the
  repository instructions.
- If a lesson is locked, complete its prerequisite lesson first.
- If academic commitments require more time, reduce build-pipeline hours
  and protect the academic floor first.
- If a task combines two unfamiliar topics, split it into two sequential
  tasks.
- If a concept requires formal mathematical notation or advanced
  terminology, explain it in ASD-STE100 Simplified Technical English first,
  or follow the formal explanation with an ASD-STE100 translation.
- If no pull request is merged by February 15, 2027, pivot the GSoC
  allocation block into a deployed systems or verification artifact.

## Current state

- Date of last state update: 2026-12-28.
- Experience level: Beginner (default teaching style: ASD-STE100
  Simplified Technical English).
- Stage: Python Lessons 01 to 05 are complete (62.5% of lesson roadmap).
- Mean guided lesson score: 94.4% (Lesson 01: 96.7%, Lesson 03: 92.0%,
  Lesson 04: 94.0%, Lesson 05: 95.0%).
- Lowest sub-score: `self` in Object-Oriented Programming (8.0/10).
- Current Verification Ownership Rate (VOR): 0% on automated tests
  (existing tests in `test_issue_dashboard.py` were generated by GitHub
  Copilot Agent).
- Current Production-to-Tutorial Ratio (PTR): 0.1:1.
- Primary bottleneck: independent blank-file design, problem decomposition,
  and manual test writing.
- Next lesson: [Lesson 06: APIs and JSON](#lesson-06-apis-and-json).
- Next immediate action: Execute
  [Next-day plan (2026-12-28)](#next-day-plan-2026-12-28).
- Open-source exploration: planned, not recorded as complete.
- Open-source contributions: planned, none recorded as complete.

## Definitions

- **ASD-STE100:** Simplified Technical English standard that uses short
  sentences, active voice, and plain, unambiguous words for beginner
  teaching.
- **GSoC:** Google Summer of Code.
- **Primary 3-year goal:** By December 2029, independently architect,
  implement, and formally verify systems across memory/OS, compilers,
  distributed storage, and AI verification harnesses with VOR >= 90%.
- **Skill:** A repeatable procedure in
  [Procedural skills](#procedural-skills).
- **Rule:** A numbered constraint in [Constraints](#constraints).
- **Memory:** A recorded fact in [Long-term memory](#long-term-memory).
- **Evidence:** Saved code, test outputs, mutation results, notes, commits,
  pull requests, or review records.
- **Lesson:** One numbered unit of the Python learning sequence in
  [Lessons](#lessons).
- **Contribution:** A change, bug report, test, or documentation
  improvement submitted to an open-source repository.
- **VOR (Verification Ownership Rate):** The weighted fraction of critical
  behavioral invariants where the user independently specifies the rule
  ($s_i = 1$), writes the test ($t_i = 1$), and explains the failure mode
  ($e_i = 1$), defined as
  $\text{VOR} = \sum w_i(s_i t_i e_i) / \sum w_i$.
- **PTR (Production-to-Tutorial Ratio):** The ratio of engineering hours
  spent on multi-file repositories, open-source codebases, or systems
  artifacts compared to guided exercises.
- **Mutation score:** The fraction of intentionally injected code defects
  detected by the test suite, estimating statistical power ($1 - \beta$).
- **Invariant:** A logical condition that must hold across all valid
  program states or loop iterations.
- **PMI:** Principle of Mathematical Induction, mapped directly to
  recursive base cases, inductive hypotheses, and termination.
- **TCB (Trusted Computing Base):** The underlying hardware, kernel,
  compiler, or runtime components assumed correct outside a formal proof.
- **Artifact:** A standalone, from-scratch systems build in
  [5-artifact build pipeline](#5-artifact-build-pipeline).
- **API:** An interface that enables structured communication between
  software components.
- **JSON:** JavaScript Object Notation, a structured text format for data
  exchange.

## Long-term memory

### Goals

- Long-term (3-year, Dec 2026 to Dec 2029): Reach top-tier systems and
  formal verification engineering competence across the 5 core domains.
- Medium-term (2027): Protect dual-degree CGPA, reach VOR >= 80%, complete
  the 90-day systems bridge, and submit verified open-source contributions
  targeting GSoC 2027.
- Short-term (Dec 2026 to Jan 2027): Finish Python Lessons 06 to 08,
  establish manual `pytest` testing, and transition permanently from guided
  lessons to blank-file engineering.

### Core technical domains

1. Formal methods and mechanized proofs (PMI, invariants, `hypothesis`,
   `Z3`, `TLA+`, `Lean 4`).
2. Compilers, runtimes, and language design (C, Rust, LLVM, static
   analysis, ownership checking).
3. Hardware sympathy and performance (x86-64/ARM64 assembly reading, CPU
   caches, memory allocators, `perf`, CUDA/Triton).
4. Distributed systems and consensus (storage engines, WAL, LSM/B-Trees,
   Raft, deterministic simulation testing).
5. AI systems and verification harnesses (locked specifications,
   proof-carrying code workflows, deterministic evals).

### Scope boundaries: what to learn vs what not to learn

Learn (high compounding value):

- Core languages: C, Rust, Python (for testing, scripting, and ML glue),
  and reading x86-64/ARM64 assembly.
- Formal methods: preconditions, postconditions, PMI, loop invariants,
  property-based testing (`hypothesis`), SMT (`Z3`), `TLA+`, and `Lean 4`.
- Systems internals: virtual memory, syscalls, concurrency, filesystems,
  networking, and storage engines.
- Primary sources: *CS:APP*, *OSTEP*, *DDIA*, *Crafting Interpreters*,
  RFCs, CPU manuals, and production source code (SQLite, Linux, LLVM).

Do not learn (low ROI or premature):

- Pre-alpha or unmaintained AI-native languages (Blood, Rattle) as active
  study tracks; read papers passively on weekends only.
- Frontend framework churn or repetitive CRUD web applications.
- Unbounded competitive programming; cap DSA at 250 to 300 core patterns
  paired with formal invariants.
- Generic prompt-engineering courses or no-code wrapper tools.

### Learning methodology: how to learn vs how not to learn

How to learn:

- Learn new concepts in ASD-STE100 Simplified Technical English first,
  then map them to formal notation once understood.
- Start projects from an empty directory without guided scaffolding.
- Inspect one abstraction layer below (for example, `gcc -S -O2` assembly
  for C code).
- Use AI as an adversary to test specifications, never as the author of
  tests while VOR < 80%.
- Execute one active systems artifact at a time.
- Benchmark performance against hardware limits and mutation scores.

How not to learn:

- Do not remain in guided tutorials after finishing Lesson 07.
- Do not run more than three parallel tracks (academic floor, active build,
  and daily DSA cap).
- Do not accept passing AI-generated tests as proof of correctness.

### Verified progress

- Functions and dictionaries: complete. Evidence: calculate-average,
  student-profile, and issue-update exercises.
- Lists, loops, and conditions: complete. Evidence: GitHub Issue Analyzer.
- Strings, files, and exceptions: complete. Evidence: Issue Log Manager.
- Modules and packages: complete. Evidence: Mini Developer Toolkit.
- Object-oriented programming: complete. Evidence: Developer Management
  System.
- C programming: in progress via 100-problem curriculum (pointers and
  memory manipulation active).
- Testing and debugging: developing. Four `unittest` cases exist in
  `test_issue_dashboard.py`, generated with AI assistance (VOR = 0%).
- Basic Git and GitHub: clone, commit, push, and repository management.

### Project: GitHub Issue Analyzer

- Purpose: Process GitHub-style issue data.
- Features: extract open issues, filter high-priority issues, count open
  issues, and return reusable results from functions.
- Concepts: lists, dictionaries, loops, conditions, functions, return
  values.

### Project: Issue Log Manager

- Purpose: Store and retrieve issue labels using a text file.
- Features: add labels through a menu, read saved issues from `issue.txt`,
  handle a missing log file, handle invalid numeric input, and reject empty
  or whitespace-only labels.
- Concepts: strings, file handling, exceptions, functions, loops,
  conditions, input validation.
- Tests: four `unittest` cases added by GitHub Copilot Agent; retained as
  study reference only (VOR = 0%).

### Project: Mini Developer Toolkit

- Purpose: Organize small utilities in a Python package.
- Features: Text Analyzer, Number Utility, Random Generator, main menu, and
  package-level imports through `toolkit/__init__.py`.
- Concepts: modules, packages, imports, aliases, `__init__.py`, separation
  of responsibilities.

### Project: Developer Management System

- Purpose: Model developer types using object-oriented programming.
- Features: `Developer` parent class, `PythonDeveloper` and `JavaDeveloper`
  child classes, validated username getter/setter, class-level platform
  attribute, `super()`, overridden `write_code()`, and polymorphic
  `start_coding()`.
- Concepts: classes, objects, attributes, methods, `self`, encapsulation,
  inheritance, method overriding, polymorphism, modules.

### Source files

- `README.md`: repository overview, project list, technology stack, and
  lesson sequence.
- `LOG.MD`: chronological progress, assessments, VOR records, and project
  work.
- `ROADMAP.md`: specifications, constraints, skills, 3-year plan, and
  progress dashboard.

## Procedural skills

### Skill: learn a concept

1. Explain the purpose and failure mode of the concept in ASD-STE100
   Simplified Technical English (Rule C-10).
2. Study one minimal example.
3. Implement a small version from a blank file without AI generation.
4. Run the implementation on normal, boundary, and invalid inputs.
5. Verify behavior using [Skill: verify code with VOR](#skill-verify-code-with-vor).
6. Record the result and VOR score in `LOG.MD`.

### Skill: verify code with VOR

1. List $N$ critical behavioral invariants for the module before testing.
2. Assign an integer criticality weight $w_i$ to each invariant (1 = low,
   2 = medium, 3 = high).
3. Write automated tests manually using `pytest` and plain `assert`
   statements (do not delegate test writing while VOR < 80%).
4. Run `pytest` and confirm all tests pass.
5. Perform a manual mutation check: deliberately introduce $K$ defects
   (for example, change `>` to `>=` or remove validation) one at a time.
6. Re-run `pytest` for each defect and compute
   $\text{Mutation Score} = \text{Mutants Killed} / K$.
7. Confirm ability to explain each failure mode without AI assistance.
8. Compute VOR and record both VOR and Mutation Score in `LOG.MD`.

### Skill: write formal contracts for DSA

1. Before writing code, state `Requires` (input preconditions) and
   `Ensures` (output postconditions) as comments.
2. For recursive functions, state the PMI Base Case, Inductive Hypothesis,
   Inductive Step, and Termination Measure.
3. For iterative loops, state the Loop Invariant that holds before, during,
   and after execution.
4. Encode preconditions and postconditions as runtime `assert` statements
   during local practice.
5. When in Phase C or later, encode core invariants in `hypothesis` or
   `z3-solver`.

### Skill: use AI

Follow this deterministic workflow (all teaching outputs must follow
Rule C-10 in ASD-STE100 Simplified Technical English):

1. Specify: the user writes requirements and invariants.
2. Implement: the user writes initial logic from a blank file.
3. Review: use AI to inspect edge cases, complexity, or style.
4. Delegate (restricted): delegate non-test boilerplate only after the
   user understands the architecture. Never delegate tests while VOR < 80%.
5. Verify: the user writes and runs tests and inspects `git diff`.
6. Understand: the user explains all changed lines and failure modes.
7. Document: record verified facts in `LOG.MD`.

### Skill: execute daily engineering block

1. Protect the academic floor first (KIIT and IIT Madras coursework).
2. Allocate one focused 2-hour block to the single active priority.
3. Isolate variables: do not introduce two unfamiliar tools in the same
   task.
4. Cap DSA at one problem per day (30 to 45 minutes) using
   [Skill: write formal contracts for DSA](#skill-write-formal-contracts-for-dsa).
5. End the block by updating `LOG.MD` with concrete evidence and VOR.

### Skill: explore a repository

Select a repository that meets these conditions:

- Active, public Python or C/Python systems project.
- Clear `README.md`, `CONTRIBUTING.md`, and test instructions.
- Aligned with at least one domain in
  [Core technical domains](#core-technical-domains) (compilers, scientific
  computing, databases, static analysis, or systems tooling).

Then:

1. Stay with one repository; do not switch daily.
2. Inspect `README.md`, `CONTRIBUTING.md`, `LICENSE`, and build files
   (`pyproject.toml`, `Makefile`, or `CMakeLists.txt`).
3. Inspect source, test, and documentation directories.
4. Read recent commits and open issues.
5. Run [Skill: run a project](#skill-run-a-project).
6. Run [Skill: trace a feature](#skill-trace-a-feature).
7. Update the [repository log](#example-repository-exploration-log).

### Skill: run a project

1. Clone the repository (use WSL2 Ubuntu on Windows for Unix toolchains).
2. Follow the repository's setup instructions.
3. Create an isolated virtual environment (`venv` or `uv`).
4. Install documented dependencies in editable mode if specified.
5. Run the documented test suite (`pytest` or `unittest`).
6. Record any setup errors before modifying code.

### Skill: trace a feature

1. Select one small feature or CLI command.
2. Locate its entry point.
3. Trace the handling functions or classes and imported modules.
4. Identify input data structures and return values.
5. Locate the automated tests covering the feature.
6. Write a concise trace summary in `LOG.MD`.

### Skill: select a first task

Candidate tasks: reproducible bug reports, missing edge-case tests, narrow
bug fixes, and technical documentation corrections.

1. Read the issue and all linked comments.
2. Locate the relevant source files and tests.
3. Verify no other contributor has claimed the issue.
4. Ask one focused question if the specification is ambiguous.
5. Follow the repository's contribution rules.

### Skill: make a contribution

Before changing code:

1. Sync local `main` with `upstream/main`.
2. Create a dedicated feature branch from `main`.
3. Reproduce the bug or verify the baseline test suite passes.
4. Identify the smallest relevant code surface.

While changing code:

5. Make the smallest valid change.
6. Follow repository formatting and naming conventions.
7. Write or update tests manually to cover the changed behavior.

Before opening a pull request:

8. Run the full relevant test suite and linters.
9. Inspect `git diff` line by line.
10. Remove temporary print statements or debug artifacts.
11. Write a clear commit message and open the PR using the repository
    template, linking the issue.

### Skill: respond to review

1. Read each review comment carefully.
2. Ask for clarification if a requested change is ambiguous.
3. Implement and test requested revisions.
4. Keep communication concise, factual, and respectful.
5. Record lessons learned in `LOG.MD`.

### Skill: evaluate an organization

1. Verify participation in the target GSoC year.
2. Read official project ideas and required languages.
3. Filter for alignment with
   [Core technical domains](#core-technical-domains); reject generic CRUD
   projects unless no systems fit exists.
4. Inspect issue tracker activity, contributor docs, and test suite health.
5. Evaluate fit across: skill match, codebase buildability, milestone
   clarity, community responsiveness, and pre-application contribution
   path.

### Skill: build a shortlist

1. Select 2 to 3 candidate organizations passing
   [Skill: evaluate an organization](#skill-evaluate-an-organization).
2. Read their official project ideas and clone their repositories.
3. Run each repository's test suite locally.
4. Join official community channels and ask researched questions only.
5. Narrow to 1 primary organization based on codebase fit and feedback.

### Skill: write a proposal

1. Read the official project idea and related source files.
2. Clarify ambiguous requirements with maintainers.
3. Document current behavior, problem statement, and proposed design.
4. Break implementation into dated milestones with concrete deliverables.
5. Define explicit verification and testing invariants for each milestone.
6. Link verified prior contributions and repositories.
7. Request maintainer feedback before the deadline and revise accordingly.
8. Follow [Example: proposal structure](#example-proposal-structure).

### Skill: run a weekly review

Record answers to these items in `LOG.MD` every Sunday:

1. Completed lessons, artifacts, or PRs.
2. Current VOR (%) and Mutation Score (%) for the week's code.
3. Current PTR estimate (real repo/artifact hours vs tutorial hours).
4. Bugs debugged and root causes identified.
5. External source code or primary technical texts read.
6. Unresolved technical gaps.
7. Single smallest next task for Monday.

### Skill: update project files

- Update `README.md` when repository structure or lesson status changes.
- Update `LOG.MD` after every lesson, artifact milestone, PR, or VOR check.
- Update `ROADMAP.md` when priorities, metrics, or plans change.
- Update [Schedule](#schedule) whenever official GSoC dates are published.
- Never check off a task without recorded evidence.

## Lessons

Lesson order (Rule C-01: never reorder):

1. Lesson 01, Functions and Dictionaries: complete.
2. Lesson 02, Lists, Loops and Conditions: complete.
3. Lesson 03, Strings, Files and Exceptions: complete.
4. Lesson 04, Modules and Packages: complete.
5. Lesson 05, Object-Oriented Programming: complete.
6. Lesson 06, APIs and JSON: next.
7. Lesson 07, Testing and Debugging: locked.
8. Lesson 08, Practical Python Projects: locked.

Rule: Finish Lessons 06 and 07 by 2027-01-04, then transition permanently
from guided exercises to blank-file projects and systems artifacts.

### Lesson 06: APIs and JSON

Status: next, unlocked.

Purpose: Communicate with external services and parse structured JSON data.

Learn:

- Client-server HTTP request and response cycle.
- GET and POST methods, URL paths, query parameters, headers, and bodies.
- Status codes 200, 400, 404, and 500.
- JSON parsing with `json` and HTTP requests with `requests`.
- Handling timeouts, network errors, invalid JSON, and non-200 status
  codes.

Build a small API client (blank file, no AI test generation):

1. Send a GET request to a public API (for example, GitHub public repos).
2. Verify HTTP status code and handle failures without crashing.
3. Parse JSON response and extract selected fields into Python objects.
4. Add query parameters or a POST test request.

Completion evidence:

- [ ] Explain the HTTP request and response cycle.
- [ ] Explain the difference between GET and POST.
- [ ] Parse JSON into Python dictionaries and objects.
- [ ] Handle at least one network or HTTP status error.
- [ ] Save code and usage instructions in the repository.
- [ ] Record the implementation in `LOG.MD`.

Exit condition: The user can independently write and explain a Python API
client that parses JSON and handles request failures.

### Lesson 07: Testing and Debugging

Status: locked until Lesson 06 is complete.

Purpose: Establish independent verification ownership (VOR >= 30%) and
systematic debugging.

Learn:

- `pytest` test functions and plain `assert` statements.
- `unittest` structure, `setUp`, `tearDown`, and `patch.object`.
- Normal, boundary, and invalid input testing.
- Test isolation with temporary directories/files.
- Manual mutation testing (breaking code to verify test detection).
- Reading tracebacks, setting breakpoints, and isolating root causes.

Practice:

1. Read and explain every test in `test_issue_dashboard.py`.
2. Write at least 3 `pytest` tests manually for existing code.
3. Introduce 3 deliberate bugs and verify tests catch them (mutation check).
4. Debug one failing test using a debugger or traceback inspection.

Completion evidence:

- [ ] Explain each test in `test_issue_dashboard.py` without AI help.
- [ ] Run `pytest` and `unittest` from the project directory.
- [ ] Write at least 3 unit tests independently (VOR > 0%).
- [ ] Record a manual mutation score on at least 3 injected defects.
- [ ] Read a traceback and locate the exact failing file and line.
- [ ] Explain why tests must be isolated from real data files.
- [ ] Record the work and VOR score in `LOG.MD`.

Exit condition: The user independently writes, runs, and mutates unit tests
and debugs failures without delegating tests to AI.

### Lesson 08: Practical Python Projects

Status: locked until Lesson 07 is complete.

Purpose: Build a multi-file, blank-file Python project with manual tests
and clean module boundaries.

Required practices:

1. Define specifications and invariants before writing code.
2. Separate responsibilities across modules and classes.
3. Validate inputs and handle expected exceptions.
4. Write manual `pytest` tests achieving VOR >= 50%.
5. Document setup, usage, and test commands in `README.md`.
6. Maintain atomic Git commits.

Completion evidence:

- [ ] Working multi-file project built from a blank directory.
- [ ] Manual `pytest` test suite with recorded VOR and Mutation Score.
- [ ] Error handling for expected failures.
- [ ] Complete `README.md` and atomic Git history.
- [ ] Design trade-offs and results recorded in `LOG.MD`.

Exit condition: The user can independently design, build, test, and explain
a multi-file Python project.

## Plans

### 3-year strategic plan (2026 to 2029)

Primary goal: By December 2029, independently architect, implement, and
verify systems across the 5 core domains with VOR >= 90% and PTR >= 4:1.

| Year | Core Objective | Target Artifacts and Milestones |
| :--- | :--- | :--- |
| **Year 1 (2027)** | Foundation and verification ownership | Finish Python Lessons 06 to 08; reach VOR >= 80%; build custom C `malloc`/`free` allocator; verify 5+ DSA algorithms in `Z3`; submit systems OSS PRs (GSoC 2027 attempt). |
| **Year 2 (2028)** | Compilers and distributed systems | Build minimal OS kernel or RISC-V emulator; build statically typed compiler targeting LLVM IR or x86-64; build crash-safe KV store (WAL + LSM/B-Tree) with Raft verified in `TLA+`. |
| **Year 3 (2029)** | Hardware limits, proofs, and AI harnesses | Complete mechanized proof in `Lean 4`; write and benchmark custom CUDA/Triton GPU kernels; build deterministic AI code-verification harness (locked specs + proof/test gate). |

### 5-artifact build pipeline

Execute sequentially; never run two artifacts concurrently (Rule N-11):

1. **Artifact 0 (Bridge — Q1 2027):** Custom `malloc`/`free` memory
   allocator in C (`sbrk`/`mmap`, free list, splitting, coalescing) with a
   100,000-operation randomized stress harness.
2. **Artifact 1 (Hardware/OS):** RISC-V CPU emulator and minimal preemptive
   OS kernel in C or Rust.
3. **Artifact 2 (Compilers):** Statically typed compiler lowering to LLVM
   IR or x86-64 assembly with a basic type/ownership checker.
4. **Artifact 3 (Distributed Storage):** Crash-safe transactional KV engine
   (WAL + B-Tree/LSM) with Raft consensus verified in `TLA+` and tested via
   deterministic simulation.
5. **Artifact 4 (Formal Proofs):** Mechanized correctness proof of a
   non-trivial algorithm or allocator invariant in `Lean 4` or `Z3`.
6. **Artifact 5 (AI Compute and Harnesses):** Fused CUDA/Triton kernels
   benchmarked against hardware memory bandwidth plus a locked-spec AI
   agent verification harness.

### 90-day engineering bridge (Jan to Mar 2027)

- **Phase A (Days 1 to 14 — Dec 28, 2026 to Jan 10, 2027):** Complete
  Python Lessons 06 and 07 manually; achieve VOR >= 30% using `pytest` and
  manual mutation checks; complete C pointer, struct, and dynamic memory
  problems.
- **Phase B (Days 15 to 45 — Jan 11 to Feb 10, 2027):** Build Artifact 0
  (custom C `malloc`/`free` allocator on Ubuntu/WSL2) with zero-overlap
  stress verification; begin inspecting `gcc -S -O2` assembly and reading
  *CS:APP*. Run parallel OSS repository exploration for GSoC 2027.
- **Phase C (Days 46 to 90 — Feb 11 to Mar 28, 2027):** Install `z3-solver`
  and `hypothesis` in Python; fuzz 5 DSA algorithms with 10,000 generated
  inputs and prove boundary/overflow invariants in Z3. Execute GSoC
  contributions and proposal if checkpoint passes.

### VOR improvement timeline and ROI

| Timestamp | VOR Target | Learned Concept Variable | Realistic ROI |
| :--- | :--- | :--- | :--- |
| **Dec 28, 2026 – Jan 4, 2027** | 0% -> 30% | `pytest` (`assert`), edge-case listing, manual mutation checks. | Ends blind trust in AI-generated tests; verifies pure Python functions independently. |
| **Jan 2027** | 30% -> 60% | `pytest` fixtures, `pytest.raises`, `monkeypatch`, reading repo test suites. | Enables cloning external Python repos, running tests, and submitting valid PRs. |
| **Feb – Mar 2027** | 60% -> 75% | Property-based testing (`hypothesis`), C stress harnesses, `ASan`/`Valgrind`. | Detects memory leaks and edge cases automatically; cuts debugging time by 50%+. |
| **Apr – Dec 2027** | 75% -> 85% | SMT solving (`Z3`), formal `requires`/`ensures`, PMI and loop invariants. | Mathematical proof of core algorithm invariants; high differentiation for internships. |
| **Jan – Dec 2028** | 85% -> 90% | Model checking (`TLA+`), deterministic simulation testing, static type checking. | Verification of concurrent and distributed systems before deployment. |
| **Jan – Dec 2029** | 90% -> 95%+ | Mechanized proofs (`Lean 4`), hardware roofline invariants, AI guardrails. | Insulates career against AI code commoditization; qualifies for frontier systems/AI roles. |

### Next-day plan (2026-12-28)

Total duration: 2 hours. Variables isolated per Rule C-08.

1. **Manual `pytest` on existing code (30 min):** Install `pytest`. Write
   3 `assert` tests by hand for `get_open_issue` (Lesson 02) or `Developer`
   (Lesson 05). Break 1 line deliberately and confirm `pytest` detects it.
2. **Lesson 06 — APIs and JSON (60 min):** Write a standalone script using
   `requests` to fetch public GitHub repository JSON and parse fields into
   Python dictionaries. Handle request exceptions.
3. **C pointers floor (30 min):** Complete 2 pointer/memory problems from
   the C curriculum.
4. **Log update:** Record exact VOR (target: 100% on the 3 manual tests)
   and mutation result in `LOG.MD`.

### Resource allocation and weekly study

Time split across non-sleep engineering and study hours:

- **40% — Academic floor:** KIIT B.Tech coursework, C fundamentals, and IIT
  Madras BS maintenance. Non-negotiable minimum to protect CGPA.
- **45% — Active build pipeline and GSoC:** Lessons 06 to 08 (until early
  Jan 2027), then Artifact 0 (C allocator), Z3/Hypothesis, and systems OSS
  contributions.
- **15% — Python DSA with invariants:** Strict cap of 1 problem per day
  (30 to 45 minutes) using
  [Skill: write formal contracts for DSA](#skill-write-formal-contracts-for-dsa).
- **0% active / weekend-only passive:** Tech news and pre-alpha languages
  (Blood, Rattle).

### Schedule

Estimated planning milestones (Rule N-06: official GSoC dates take
priority):

- 2026-12-28 to 2027-01-04: Finish Lesson 06 and Lesson 07; hit VOR >= 30%.
- 2027-01-05 to 2027-01-15: Complete Lesson 08 or start Artifact 0; set up
  WSL2 Ubuntu and clone 1 systems Python repository.
- 2027-01-15 to 2027-02-15: Build Artifact 0 (C allocator) and submit 1 to
  2 small PRs to a candidate GSoC repository.
- **Decision checkpoint (2027-02-15):** If at least 1 PR is submitted and
  the repo test suite runs locally, allocate the 45% block to GSoC 2027
  proposals through March/April. Otherwise, treat 2027 as an environment
  dry run and focus the 45% block on Artifact 0 and Phase C (`Z3`).
- Official GSoC application period: Submit verified proposal if checkpoint
  passed.
- Post-April 2027: Execute Year 1 remaining targets and prepare Year 2
  artifacts.

### Risks

- **Bandwidth fragmentation:** Never run more than 3 tracks (academics,
  active build/GSoC, daily DSA cap).
- **Guided-vs-independent gap:** End structured Python tutorials after
  Lesson 07; build from blank files.
- **Correlated AI test failure:** Never let AI write tests for AI-written
  code while VOR < 80% (Rule N-09).
- **J-curve drop-off:** Expect manual testing to feel slower during Months
  1 to 2; do not revert to AI-generated tests.
- **Academic overload:** Reduce build-pipeline hours first; never sacrifice
  CGPA floor or sleep.
- **Non-selection in GSoC:** Continue the 5-artifact pipeline and open
  source contributions without disruption.

### After the application cycle

1. Continue open-source contributions in systems, compilers, or scientific
   Python repositories.
2. Execute the Year 1 to Year 3 artifact pipeline sequentially.
3. Maintain public proof-of-work with recorded VOR and benchmark results.
4. Target systems, Applied AI, or Forward Deployed Engineer internships.

## Readiness criteria

These criteria measure engineering preparation. They do not guarantee GSoC
acceptance (Rule N-07).

### Technical and verification readiness

- [ ] Achieve VOR >= 60% across recent Python modules.
- [ ] Write and run manual `pytest` suites with recorded mutation scores.
- [ ] Work with APIs, JSON, and error handling independently.
- [ ] Debug failures using tracebacks, debuggers, and memory sanitizers.
- [ ] Use Git fork-and-PR workflows (`upstream`, branches, `git diff`).
- [ ] Complete Artifact 0 (C memory allocator) with passing stress tests.

### Open-source readiness

- [ ] Set up and run an external repository test suite in WSL2/Ubuntu.
- [ ] Trace an unfamiliar code path and document it in `LOG.MD`.
- [ ] Communicate concisely with maintainers following community rules.
- [ ] Open a focused pull request with manually written tests.
- [ ] Respond to code review feedback and revise cleanly.

### Proposal readiness

- [ ] Project aligns with official organization ideas and core domains.
- [ ] Scope, milestones, and deliverables are concrete and realistic.
- [ ] Verification and testing strategy is explicitly specified.
- [ ] Proposal incorporates maintainer feedback and official dates.

## Progress dashboard

### Metrics

- VOR (Verification Ownership Rate): `0%` (Target Year 1: `80%`, Year 3:
  `>= 90%`).
- PTR (Production-to-Tutorial Ratio): `0.1:1` (Target Year 3: `>= 4:1`).
- Mutation Score (latest project): `Not measured` (Target: `>= 80%`).

### Python lessons

- [x] 01: Functions and Dictionaries
- [x] 02: Lists, Loops and Conditions
- [x] 03: Strings, Files and Exceptions
- [x] 04: Modules and Packages
- [x] 05: Object-Oriented Programming
- [ ] 06: APIs and JSON
- [ ] 07: Testing and Debugging
- [ ] 08: Practical Python Projects

### 90-day bridge and systems artifacts

- [ ] Phase A: Manual `pytest` + manual mutation check (VOR >= 30%).
- [ ] Phase B: Artifact 0 — Custom C `malloc`/`free` allocator + stress
  harness.
- [ ] Phase C: 5 DSA algorithms verified with `hypothesis` and `z3-solver`.
- [ ] Artifact 1: RISC-V emulator or minimal OS kernel.
- [ ] Artifact 2: Statically typed compiler (LLVM IR / x86-64).
- [ ] Artifact 3: Crash-safe KV store + Raft verified in `TLA+`.
- [ ] Artifact 4: Mechanized proof in `Lean 4`.
- [ ] Artifact 5: Custom CUDA/Triton kernel + AI verification harness.

### Engineering practice

- [x] Basic Git and GitHub workflow.
- [ ] Explain all existing Issue Log Manager unit tests independently.
- [ ] Write 3 `pytest` tests independently and run a mutation check.
- [ ] Run an external Python repository locally in WSL2/Ubuntu.
- [ ] Read and trace an unfamiliar Python code path.
- [ ] Review a change using `git diff`.
- [ ] Open a focused pull request.
- [ ] Respond to a code review.

### GSoC preparation

- [ ] Review the official GSoC 2027 timeline and rules.
- [ ] Identify 2 to 3 domain-aligned candidate organizations.
- [ ] Compare official project ideas.
- [ ] Explore a candidate codebase locally.
- [ ] Communicate with the relevant community.
- [ ] Submit at least 1 contribution before 2027-02-15 checkpoint.
- [ ] Prepare, review, and submit the application before official deadline.

## Examples

### Example: manual pytest and mutation check

```python
# test_issues.py
def calculate_average(a, b, c):
    return (a + b + c) / 3


def test_calculate_average_positive():
    assert calculate_average(10, 20, 30) == 20.0


def test_calculate_average_zero():
    assert calculate_average(0, 0, 0) == 0.0
```

```bash
# Install and run pytest
python -m pip install pytest
pytest -v
```

### Example: DSA formal contract with PMI

```python
def factorial(n: int) -> int:
    # Requires: n >= 0
    # Ensures: returns n! (product of integers 1..n, with 0! = 1)
    # PMI Base Case: n == 0 -> returns 1 (correct)
    # PMI Step: assumes factorial(n - 1) == (n - 1)!; returns n * (n - 1)!
    # Termination: n strictly decreases by 1 toward 0
    assert n >= 0, "Precondition failed: n must be non-negative"
    if n == 0:
        return 1
    result = n * factorial(n - 1)
    assert result >= 1, "Postcondition failed"
    return result
```

### Example: Git fork-and-PR workflow

```bash
# Sync local main with upstream
git fetch upstream
git switch main
git merge upstream/main

# Create a branch for one focused change
git switch -c fix/short-description

# Inspect diff before committing
git diff

# Stage, commit, and push
git add path/to/file.py
git commit -m "Fix: describe the change"
git push -u origin fix/short-description
```

### Example: JSON parsing

```python
import json

payload = '{"name": "sample", "issues": ["bug", "docs"]}'
data = json.loads(payload)

print(data["name"])
print(data["issues"][0])
```

### Example: API request

```bash
python -m pip install requests
```

```python
import requests

url = "[https://api.github.com/users/25f3000007-code/repos](https://api.github.com/users/25f3000007-code/repos)"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    repos = response.json()
    print(len(repos))
except requests.RequestException as error:
    print(f"Request failed: {error}")
```

### Example: run unittest

```bash
python -m unittest test_issue_dashboard.py
python -m unittest discover
```

### Example: LOG.MD VOR entry template

```markdown
## Session Log — YYYY-MM-DD

- Active track:
- Artifact or lesson:
- Invariants defined (N):
- Manual tests written (pytest):
- Mutants injected / killed (Mutation Score):
- VOR score (%):
- Failures debugged:
- Next single task:
```

### Example: repository exploration log

```markdown
- Repository (name and URL):
- Core domain alignment:
- Language and tools:
- Setup (WSL2/venv):
- Architecture (folders and modules):
- Feature traced:
- Tests (command and pass/fail):
- First task:
- Questions:
- Contribution (branch, PR, review, result):
```

### Example: proposal structure

```markdown
1. Title
2. Abstract
3. Problem statement
4. Current behavior
5. Proposed solution and formal invariants
6. Implementation plan and affected components
7. Milestones with deliverables and dates
8. Verification and testing plan
9. Risks and alternatives
10. Relevant experience and prior contributions
11. Availability and communication plan
```

## References

- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/):
  controlled technical English standard for clear beginner instruction.
- [Google Summer of Code](https://summerofcode.withgoogle.com/):
  program information and official timeline.
- [GSoC Contributor Guide](https://developers.google.com/open-source/gsoc):
  official guidance for contributors and organizations.
- [Python Documentation](https://docs.python.org/3/):
  language reference and standard library.
- [pytest Documentation](https://docs.pytest.org/):
  test writing, assertions, and fixtures.
- [Hypothesis Documentation](https://hypothesis.readthedocs.io/):
  property-based testing for Python.
- [Z3 Prover](https://github.com/Z3Prover/z3):
  SMT solver and Python bindings (`z3-solver`).
- [Requests Documentation](https://requests.readthedocs.io/en/latest/):
  HTTP requests in Python.
- [GitHub Docs](https://docs.github.com/):
  GitHub fork, pull request, and review workflows.
- [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/):
  *Operating Systems: Three Easy Pieces* (primary OS reference).
- [TLA+ Home](https://lamport.azurewebsites.net/tla/tla.html):
  formal specification and model checking for distributed systems.
- [Lean 4 Documentation](https://lean-lang.org/):
  theorem prover and dependently typed programming language.