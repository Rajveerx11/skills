# Testing a skill

Use this before replacing a skill that people rely on, or when a new skill's value is unproven.

## Who does what

- **Parent agent:** picks the topic, freezes the versions, runs the test and reports.
- **Eval writer:** a separate agent from the other vendor (Codex when Claude does the work, Claude when Codex does). It gets the topic and the setup, not the skill text.
- **Worker:** a fresh agent for each run. It gets only the task, the project files and the version under test. It never sees the checks or answers.
- **Judge:** also from the other vendor. It sees outputs under shuffled letters, never version names.

## Steps that must hold

1. Freeze every version with a checksum before any eval is written.
2. Compare three: no skill, the current skill, the new brief.
3. Write realistic cases, including one ordinary, one messy and one open-ended. Aim for tasks a strong agent only partly passes; if every version scores near 100%, the evals are too easy to decide anything.
4. Store each case as a prompt, project files, yes/no checks and grader notes, outside the skill folder and out of the worker's reach.
5. Run each case at least twice, each in a fresh sandboxed container without credentials. Clear old containers before starting and delete them all afterwards.
6. Have the judge use the output (open it, run it, click it), not just read it.
7. Look at the failures yourself before believing the scores.

## Decide

- Replace the current skill when the new one is at least as good and cheaper, or clearly better. Otherwise keep it.
- Say when a lead comes from one case or could be luck.
- Turn a repeated failure into one `Must know` line. Mark it untested until a later round covers it.

## Report

Output files, eval results by version, the decision with its weak points, and the cost.
