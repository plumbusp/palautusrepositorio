---
name: katselmointi
description: Review the whole kivi-paperi-sakset project. Made with Sonnet 5.5 Medium. Reviewed manually 
---

Review the whole project. Write the report in simple language.

## How to work

- Review the WHOLE project. Do not only look at `git diff` or the latest changes.
- First make a list of ALL source code files and ALL test files in the project. Then read every file on the list, one by one.
- Do the review yourself. Do not give it to a subagent.
- Do not change any files while reviewing.
- Each perspective is discussed in its own section, and if there is nothing to be said about a particular perspective, it is explained with reasons.

## What to review

Write each of these in its own section.

### 1. Design principles (part 4)
- Repetition: is the same code or logic in many places?
- Unnecessary dependencies: does a class or file depend on something it does not need?
- Does each class and method have one clear job?

### 2. Tests
- Do the tests cover the important code (game rules, win logic, AI, web app)?
- Are the tests good quality? Are they clear, and do they check the right things?
- Is anything missing or out of date?

### 3. Security
- Is the app started with `debug=True`?
- Are there hard-coded secrets in the code (for example `SECRET_KEY`, passwords, tokens)?
- Is all user input checked (for example form fields, game mode, moves)?

If there is nothing to say about a section, write that section anyway and explain why there is nothing to say.

## Report format

- Every finding has: the file and line numbers (for example `src/tuomari.py:47-52`), a short explanation, and a suggested fix.
- At the end of the report, list ALL the files you reviewed.
