# Delivery workflow

1. Read repository instructions and acceptance criteria. Check current work, the base branch and any existing ticket or PR. Preserve unrelated edits.
2. Reproduce the problem, implement a scoped change and test both the intended behavior and relevant failure cases. Run the documented project checks. Distinguish baseline failures.
3. Obtain independent review within the permitted tools. Report an unavailable review as pending. Fix verified issues and rerun affected checks.
4. Check the final diff for secrets and scope. Require explicit user authorization and repository permission for commits, pushes, PR writes and comments. Otherwise deliver a draft locally.
5. For authorized delivery, reuse the correct branch and PR, follow the template, report the revision and check required CI. Bound polling and describe unresolved failures. Never merge without separate authorization.
