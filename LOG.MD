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