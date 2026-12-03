---
description: Review the entire project and report evidence-based findings without changing files.
---

# Project code review

Review the **entire project**, not only recent changes. Do not use `git diff`, changed-file lists, or commit history to limit the review's scope. Do not modify, create, or delete any project files while reviewing.

## Required workflow

1. Establish the project root and build an explicit inventory of **all project-owned source-code and test files** before reviewing. Include application code, templates, stylesheets, scripts, and tests, regardless of whether they are tracked by Git. Exclude dependencies, virtual environments, caches, and generated outputs. If the project contains other source or test file types, include those too.
2. Read every file in that inventory in full. Do not sample files or skip files because they seem small, familiar, or unrelated. Follow relevant calls, imports, and shared behavior across files so findings reflect the whole project.
3. Perform the review yourself. Do not delegate any part of it to subagents or other reviewers.
4. Do not change files or attempt to fix findings. You may run non-mutating inspection or test commands when useful; report when tests could not be run.
5. Base findings on concrete evidence in the project. Avoid speculation, duplicates, and style-only comments that do not identify a meaningful problem.

## Review perspectives

Give each perspective its own section in the report:

### Design principles

Assess whether the design divides the system into components with clear, cohesive responsibilities and well-defined interfaces.
Check whether each class, module, and function owns the behavior appropriate to it, and whether components communicate through suitable interfaces instead of depending unnecessarily on one another's implementation details.
Look for duplicated logic that should be shared, while avoiding abstractions that add complexity without a real reuse or change-management benefit.
Consider whether the structure supports the project's needs for maintainability, testability, and change without introducing unnecessary layers or dependencies.

### Test coverage and quality

Assess whether tests cover important behavior, boundary cases, and failure paths. Review whether tests are meaningful, reliable, maintainable, and capable of detecting regressions; note important untested behavior and weak or misleading tests.

### Security

Inspect security-relevant code and configuration. At minimum, check whether the application is run with debug mode enabled (for example, `debug=True`), whether secrets or credentials are hard-coded, and whether user-controlled input is validated before use. Also consider other risks supported by evidence in this project, such as unsafe output handling, session/authentication weaknesses, or insecure configuration.

## Report format

Write the report with a separate section for every review perspective above. For each finding, include:

- **Severity** (Critical, High, Medium, or Low)
- **Location:** file path and exact line number(s)
- **Finding:** what is wrong and why it matters
- **Suggested fix:** a concrete correction or mitigation

Only report actionable issues supported by the code. If a perspective has no findings, say so explicitly and briefly explain what you checked and why no issue was identified; do not omit the section.

End the report with a **Files reviewed** section listing every source-code and test file in the initial inventory. Do not claim to have reviewed any file that you did not read in full.
