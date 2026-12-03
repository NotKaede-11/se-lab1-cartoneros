# se-lab1-cartoneros

BSCS 3213L Software Engineering Laboratory - Week 1 Lab

## About me

- **Name:** Beomarc Andrew D. Cartoneros
- **Section:** 9413 - AY226
- **Course Goal:** Build the habit of pairing code changes with automated unit and regression tests before pushing, instead of relying only on manual checks or trusting first-draft code by eye.

## Project idea

I want to build an **offline-first student course and lab tracker** web app tailored for college students. Many students either juggle messy spreadsheets or lose track of weighted prelim, midterm, and final grades alongside lab deadlines. A fast, lightweight tracker that saves entries locally first and syncs cleanly when online would help students see their standing, upcoming deliverables, and target scores from either a phone or a laptop without bloat.

## Setup

```text
$ git --version
git version 2.56.1.windows.1

$ python --version
Python 3.15.2

$ code --version
1.146.0
69047191fc427f2f92828279aae1d90d8eeda7ab
x64
```

## Reflection

1. **What did the AI get right, and what did it get wrong or leave out?**
   The initial AI output got the basic arithmetic right for regular non-empty inputs like `[80, 90, 100]` and `[75]`. What it left out was the empty-list case required by the lab, so `average([])` crashed with a `ZeroDivisionError` instead of returning `0`. It also didn't verify edge cases on its own, which meant the bug only surfaced once I ran `pytest`.

2. **Why should you write tests before trusting AI-generated code?**
   AI-generated code almost always looks clean on the happy path, so reading it by eye makes it easy to miss an edge case or a specific rule like returning `0` on `[]`. Writing tests up front locks down the expected behavior in code and catches runtime crashes before they get committed or shipped. It also gives me a fast check I can re-run whenever I tweak the function later.

3. **Why does it matter that your commits show your real name and email?**
   Using my real name and the email linked to my GitHub account ties every commit directly to my profile so my work gets credited properly for grading and on GitHub. On shared projects, accurate commit metadata also keeps `git log` and `git blame` reliable when checking who made a change and why. Leaving mismatched aliases or wrong emails in commits just creates confusion over authorship.
