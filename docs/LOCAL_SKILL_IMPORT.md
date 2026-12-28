# Local skill import

> This is the record of one past import. `ai-video-editor`, `creator-teardown`, `archify-review`, `autofix` and `code-review` were removed on 2026-12-28.

## Scope

Compared the GitHub `main` branch with ten local skill roots: Claude Code, Codex, the common agent root, Pi, Cursor user skills, Cursor bundled skills, Gemini, OpenCode, and both Hermes homes. Deduplicated linked installs and preserved the existing 70 canonical skills.

Added nine missing user-installed packages, bringing the canonical portfolio to **79 skills**:

| Skill | Category | Provenance / license |
|---|---|---|
| ai-video-editor | video | Local NextWork adapter; [upstream](https://github.com/nextwork-projects/ai-video-editor), license retained |
| creator-teardown | video | Local NextWork adapter; same upstream, license retained |
| archify | design | [tt-a1i/archify](https://github.com/tt-a1i/archify), MIT and third-party notices retained |
| archify-review | checking | Same Archify upstream, MIT retained |
| autofix | checking | [coderabbitai/skills](https://github.com/coderabbitai/skills), MIT retained |
| code-review | checking | Same CodeRabbit upstream, MIT retained |
| tailscale | building | [tailscale/tailscale-skill](https://github.com/tailscale/tailscale-skill), BSD-3-Clause retained |
| leaf | workspace | Local viewer adapter referencing [RivoLink/leaf](https://github.com/RivoLink/leaf); no viewer binary vendored |
| linkedin-marketing | writing | [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills), MIT retained |

## Exclusions

The recursive inventory found 224 distinct skill-folder names, including managed bundles and generated mirrors. The 154 names absent from the initial canonical inventory were accounted for as follows:

- **9 imported packages.**
- **12 bundled/generated LinkedIn names:** component workflows are included as resources of `linkedin-marketing`, not separate canonical installs. The generated marketplace mirror is excluded. The existing standalone `linkedin-post-writer` is unchanged.
- **19 managed Cursor skills:** automate, autopilot, canvas, create-hook, create-rule, create-subagent, loop, migrate-to-skills, onboard, rename-chat, review, review-bugbot, review-security, sdk, shell, split-to-prs, statusline, update-cli-config, update-cursor-settings. These are bundled exports, not user-owned canonical skills; redistribution provenance was not established.
- **112 Hermes-only bundled/vendor skills:** left under Hermes management rather than copying its distribution into this repository. Their full local inventory remains in the private import receipt.
- **2 command exports:** `source-command-greploop` duplicates the existing canonical Greploop workflow; `source-command-next-post` depends on a separate project's private social queue and is not a portable skill package.

System skills, package/plugin caches, credentials, personal profiles, logs, usage data, dependency directories, and generated runtime files were not imported. No local installed skill was overwritten or synchronized back from the repository.

## Integration adaptations

- Added discovery metadata and quality profiles; used the existing generator to normalize portable frontmatter and adaptive sections. Preserved upstream licenses separately.
- Corrected the Archify Review links to upstream repository guidance.
- Corrected one metadata file's character encoding to UTF-8.
- Kept Archify's runtime, generated validators, fonts, examples, schemas, and notices. Its upstream-only development suite and npm manifests were excluded: they expect the full upstream repository, browser tooling, and development dependencies. The original sources remain installed; the attempted full-suite run was incomplete and failed. Added a portable offline smoke test instead; this is not a claim that the upstream suite passed.
- Stored LinkedIn components as `WORKFLOW.md`, with explicit routing links, avoiding duplicate canonical skill names. Preserved libraries, runtime scripts, fixtures, and applicable offline tests. Excluded upstream plugin/release infrastructure and tests of that excluded infrastructure.
- Renamed the optional hosted-detector CLI to `detector_checks.py` so test discovery cannot run a potentially billable tool. Updated its workflow and test references.
- Corrected offline LinkedIn tests to resolve their bundle's import root when launched from the portfolio root.
- Included clean upstream voice/story templates rather than local copies; runtime exclusions preserve private profiles. Filled templates must never be committed.

## Validation and limits

- Structural validation: 79 skills, zero errors and warnings.
- Portfolio release gate: 310 commands passed, zero failures; relative-link and syntax checks passed.
- LinkedIn offline regression suite: 81 tests passed, using mocked service calls.
- Archify portable checks: doctor, demo render, validators for all five diagram types, and invalid-input rejection passed.
- LSP diagnostics could not run because `typescript-language-server` is unavailable. Node syntax checks and runtime smoke tests ran instead; no tool was installed to bypass this limitation.

## OCR delegation review

The final preview contained 230 changed files: 104 reviewable and 126 excluded by OCR's file-selection rules. The scoped packaging review examined 39 files (including relevant Markdown excluded by OCR); 191 remaining upstream/runtime/resource files were explicitly skipped as a comprehensive code/content audit. The private receipt accounts for every file with its disposition and reason. All staged files still received credential/runtime-path screening; applicable source files received syntax checks.

Validated integration findings corrected before publication:

| Severity | Location | Evidence / correction |
|---|---|---|
| Major | `skills/video/creator-teardown/agents/openai.yaml:1` | Installed metadata was not valid UTF-8 and had malformed line endings; normalized the imported metadata. |
| Major | `skills/checking/archify-review/SKILL.md:20` | Repository-relative guidance did not resolve after relocation; linked the official upstream guidance. |
| Major | `skills/writing/linkedin-marketing/tests/test_client_behaviour.py:18` and sibling tests | Portfolio-root execution could not import the bundle's `lib`; added explicit bundle-root resolution and reran all 81 offline tests. |
| Major | `skills/writing/linkedin-marketing/skills/linkedin-humanizer/WORKFLOW.md:143` | A hosted-detector CLI's original test-prefixed filename would be auto-executed by the portfolio release runner; renamed it and updated references without running hosted services. |

No remaining blocking finding was identified in the reviewed integration scope. This is a partial, scoped review, not a claim that all vendored code is clean.

The import review concerns packaging, provenance, runtime-data exclusion, metadata, routing, and locally changed integration code. It is not a full security audit of vendored upstream libraries, generated renderers, brand assets, or reference material. Browser/perceptual verification, live publishing, paid detector calls, network changes, and editor/media production were not exercised.
