---
name: faceless-explainer
description: "Make a narrated topic explainer from text without product capture or an existing voiceover."
---

# faceless-explainer - dispatch entry

Input is **arbitrary text** (article / notes / topic / brief). Output is a **faceless explainer** video: no captured website, no product screenshots — every visual is invented by the LLM (typography / abstract graphics / diagram / data-viz), chosen per scene by content. The style preset is **auto-selected per input** by the scriptwriting agent (Step 2) from the 5 shipped presets (`block-frame` / `capsule` / `claude` / `pin-and-paper` / `scatterbrain`; default `pin-and-paper` when nothing clearly fits).

> **Confirm the route before Step 0.** This skill explains a **topic / concept** with **no product and no site to capture**. If the text actually **markets a product / names its site** → `/product-launch-video`; there's a **URL to turn into a video** → `/website-to-video`; a **GitHub PR** → `/pr-to-video`; **existing footage** to caption / package → `/embedded-captions` · `/graphic-overlays`. **Out of scope**: timing visuals to a **user-supplied / pre-recorded voiceover** (faceless generates its own TTS → `/general-video`), or live / at-render-time data. Unsure product-vs-topic, or routed here on a vague request? **Use `/hyperframes` for the current routing table first.**

All artifacts go to `PROJECT_DIR = videos/<project-name>/` (created in Step 0); all paths below are relative to it. Dispatch is harness-portable: before the first subagent dispatch, read `<SKILL_DIR>/../hyperframes-core/references/subagent-dispatch.md` once — it maps the dispatch verbs (parallel fan-out / background / wait) to your harness's primitives; a concurrency cap below N means waves of the cap size, never fewer workers. **This file is a binding runbook, not background reading**: execute the steps in order and produce every phase artifact with its designated script or agent role — do not substitute a freestyle pipeline, and do not skip a pause step because the request seems clear. A step you cannot perform → stop and report.

| Phase                    | Execution                                                                                                                                                                                        | Primary artifact                                                     | Detailed flow                             |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ----------------------------------------- |
| init                     | Bash                                                                                                                                                                                             | `hyperframes.json`                                                   | Step 0                                    |
| scaffold                 | Bash (no agent)                                                                                                                                                                                  | `capture/extracted/tokens.json` + `visible-text.txt`                 | Step 1                                    |
| scriptwriting            | subagent                                                                                                                                                                                         | `narrator_scripts.json` (incl. chosen `stylePreset` + `orientation`) | Step 2 / `agents/scriptwriting.md`        |
| design-system            | Bash (no agent, deterministic — style = `narrator_scripts.stylePreset`)                                                                                                                          | `design-system/design.html` + `chunks/`                              | Step 2b                                   |
| audio                    | `audio.mjs` in Bash                                                                                                                                                                              | `audio_meta.json`                                                    | `phases/audio/guide.md`                   |
| visual-design            | subagent                                                                                                                                                                                         | `section_plan.md`                                                    | `agents/visual-design.md`                 |
| prep                     | `prep.mjs` in Bash                                                                                                                                                                               | `group_spec.json`                                                    | `scripts/prep.mjs`                        |
| captions (deterministic) | `captions.mjs group` -> `captions.mjs html` in Bash (no subagent)                                                                                                                                | `caption_groups.json` + `compositions/captions.html`                 | `scripts/captions.mjs`                    |
| scenes                   | N x subagent (parallel)                                                                                                                                                                          | `compositions/scene_*.html` or `compositions/group_w*.html`          | `agents/hyperframes-scene.md`             |
| finalize (Phase 4c)      | Bash prelude (wait-bgm + assemble + inject/verify-transitions + hoist-videos + sfx-verify + preflight) -> finalize subagent (fix brief findings in place + one lean contact-sheet look + render) | `renders/video.mp4`                                                  | Step 7 / `agents/hyperframes-finalize.md` |

## Production

Start at the earliest incomplete stage in the resume table. Read the prerequisites and matching steps in [production.md](production.md) before running that stage. Preserve input checks, pause points, timing, output paths and verification. Obtain permission before uploads or paid operations.

## Resume table

Read `$PROJECT_DIR/context.log` and resume from:

| State                                                                                            | Continue from                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| log missing or empty                                                                             | Full pipeline                                                                                                                                                                                           |
| `capture/extracted/tokens.json` **or** `visible-text.txt` missing                                | Step 1 (scaffold)                                                                                                                                                                                       |
| scaffold done, `narrator_scripts.json` missing                                                   | Step 2 (scriptwriting). If the user supplied a final `narrator_scripts.json`, place it in `$PROJECT_DIR/` to skip this state (add a top-level `stylePreset`, or Step 2b defaults to `pin-and-paper`)    |
| `narrator_scripts.json` exists, `design-system/chunks/index.json` missing                        | Step 2b (design-system; `--style` = `narrator_scripts.stylePreset`, default `pin-and-paper`)                                                                                                            |
| `narrator_scripts.json` exists, `audio_meta.json` missing                                        | Step 3 (audio)                                                                                                                                                                                          |
| `audio_meta.json` exists, `section_plan.md` missing                                              | Step 4 (visual-design)                                                                                                                                                                                  |
| `section_plan.md` exists, `group_spec.json` missing                                              | Step 5 (prep)                                                                                                                                                                                           |
| `group_spec.json` exists, any `visual_clips[].file` missing **or** `caption_groups.json` missing | Step 5.5+6 (run `captions.mjs group` -> `html`, then dispatch workers for missing clips). Captions-ran criterion = `caption_groups.json` exists (NOT `captions.html`, since a legal skip produces none) |
| all `visual_clips[].file` exist + captions decided, `renders/video.mp4` missing                  | Step 7 (rerun assemble + sfx-verify + preflight, overwriting `finalize_brief.json` / `index.html`, then dispatch finalize)                                                                              |
| `renders/video.mp4` exists                                                                       | Report completed and stop                                                                                                                                                                               |

## Directory shape

```text
./                            # workspace root
├── .claude/skills/
├── node_modules/  package.json
└── videos/<project-name>/    # PROJECT_DIR - HyperFrames project root
    ├── hyperframes.json  context.log
    ├── capture/              # synthetic package (NOT a scrape) — kept for backend layout compatibility
    │   ├── extracted/        # tokens.json (synthetic) + visible-text.txt (the input text)
    │   └── assets/           # empty (faceless)
    ├── design-system/        # build-design outputs: inference.json / design.html / chunks/ / fonts/
    ├── narrator_scripts.json  audio_meta.json  section_plan.md  group_spec.json
    ├── public/  assets/  compositions/  snapshots/
    └── renders/video.mp4
```

<!-- skill-evolver:adaptive-start -->
## Professional execution

- **Discover automatically:** extract the usable brief, claims, audience clues, desired platform, duration hints, brand files, prior project artifacts, and available provider keys before asking questions. Reuse an existing `PROJECT_DIR` only when its request fingerprint matches.
- **Default intelligently:** when the user delegates choices, use the input's natural structure, 30-90 seconds, the platform-implied orientation, auto-selected style preset, local provider fallbacks, concise captions, and one visual explanation job per scene.
- **Reduce human coordination:** consolidate only material unknowns into one short round. Do not ask users to select implementation details already covered by deterministic provider/style routing.
- **Resume safely:** use the documented phase artifacts as checkpoints. Verify each checkpoint's schema and source fingerprint, continue from the first missing or invalid artifact, and rebuild all dependants after narration, duration, orientation, or design-system changes.
- **Protect contracts:** preserve factual grounding, exact phase order, project-local dispatch packets, concurrency caps, deterministic caption/preflight scripts, audio timing, and final render gates. Visuals must explain the narration, not decorate it or fabricate evidence.
- **Finish the handoff:** return the approved narration source, chosen style/orientation, artifact manifest, validation/preflight results, final path, media metadata, provider fallbacks used, and explicit remaining uncertainties.
- **Learn only from evidence:** record retention signals, approved metaphors, timing corrections, and reproduced render failures through `skill-evolver`; never infer success from completion or silence.
<!-- skill-evolver:adaptive-end -->
