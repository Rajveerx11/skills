---
name: slopmonster
description: "Explicit use only. Optional local editorial lint for an explicitly requested prose review."
disable-model-invocation: true
---

# Local prose check

Run `python3 tools/deslop.py path/to/draft` from this directory with the absolute draft path. Treat the score as a suggestion. Preserve quotations, voice, facts and technical language. Edit for the audience, then compare the revision with the original. Do not send text to another model or make a numeric score a publication requirement.
