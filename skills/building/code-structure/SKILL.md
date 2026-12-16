---
name: code-structure
description: "Explicit use only. Refactoring reference for extracting shared services with behavior tests."
disable-model-invocation: true
---

# Shared-service extraction

Capture current behavior with a regression test at the callers. Extract the shared operation only where inputs, error behavior and ownership match. Keep retries, transaction boundaries and side effects intact. Run the focused tests and the repository check. Leave unrelated duplication alone.
