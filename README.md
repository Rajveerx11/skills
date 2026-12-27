# Agent Skills Portfolio

Canonical source for 79 skills shared across Codex, Claude Code, and the common agent-skills root.

Each skill is outcome-driven: strong model judgment where work is subjective, exact guardrails where correctness or safety is fragile, reusable scripts for repeated operations, and observable quality gates.

## Documentation

- [Getting Started](docs/GETTING_STARTED.md) — clone, install, and validate the portfolio.
- [Hermes Agent Setup](docs/HERMES.md) — tap registration, full installation, updates, config imports, and troubleshooting.
- [Portfolio Maintenance](docs/MAINTENANCE.md) — canonical model, inventory, release workflow, exclusions, backups, and contribution steps.

## Portfolio workflow

```powershell
python skills/workspace/skill-evolver/scripts/run_release_checks.py .
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --details
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --apply
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --verify-only
```

`skills-manifest.json` controls install targets. Sync leaves independent directories alone. The shared root serves Codex. Applied sync stages every change, backs up overwritten or pruned files under `~/.skill-evolver/backups`, writes a receipt, excludes runtime state, rolls back on failure, and verifies hashes. Personal profiles, logs, outcomes, caches, and temporary execution files are never canonical repository content.

## Hermes Agent

Register this repository as a categorized Hermes skill source:

```bash
hermes skills tap add Rajveerx11/skills
hermes skills search scrapling --source Rajveerx11/skills
```

For full local access, clone the repository and use the preview-first installer. It installs every canonical skill under the active Hermes home (`%LOCALAPPDATA%\hermes` on Windows, `~/.hermes` elsewhere, or `HERMES_HOME` when set), backs up a previous portfolio copy, and verifies content hashes:

```bash
git clone https://github.com/Rajveerx11/skills.git
cd skills
python scripts/install_hermes.py .
python scripts/install_hermes.py . --apply
python scripts/install_hermes.py . --verify-only
```

`skills.sh.json` preserves repository categories in Hermes discovery. Restart the Hermes session after installing so the skill index refreshes.

## Automatic and manual-only skills

Agents may load 43 of these skills on their own. The other 36 are marked *(manual-only)* below: they run only when you name them or another skill points to them. This keeps overlapping skills from competing. See [Portfolio Maintenance](docs/MAINTENANCE.md#automatic-and-manual-only-skills) for how each agent handles this.

## Categories

- **building** — applications, integrations, automation, and developer tooling
- **checking** — review, testing, safety, cost, scale, and release quality
- **design** — product, interface, visual-system, and presentation design
- **sales** — support, lead research, enrichment, and outreach
- **video** — video production, motion, captions, media, and HyperFrames
- **workspace** — skills, planning, learning, notes, and session operations
- **writing** — research, posts, proposals, resumes, slides, and communication

## building

- **[build-premium-website](skills/building/build-premium-website/SKILL.md)** — Build a new marketing site or campaign landing page from a business brief.
- **[code-structure](skills/building/code-structure/SKILL.md)** *(manual-only)* — Refactoring reference for extracting shared services with behavior tests.
- **[composio](skills/building/composio/SKILL.md)** — Build or repair Composio integrations for AI agents, including scoped sessions, tool discovery and execution, connected-account authentication, MCP exposure, triggers, and multi-app workflo…
- **[frontend-design-skill](skills/building/frontend-design-skill/SKILL.md)** — Design and implement production-grade product frontend code, including application screens, dashboards, interactive flows, data-heavy pages, and reusable components.
- **[genmedia](skills/building/genmedia/SKILL.md)** — Use the genmedia CLI for a requested fal.ai job, quote or download.
- **[local-coder](skills/building/local-coder/SKILL.md)** *(manual-only)* — Explicit Windows llama.cpp profile only.
- **[n8n](skills/building/n8n/SKILL.md)** — Design, build, import, export, test, or repair n8n workflows, expressions, custom nodes, webhooks, credentials, and API/CLI automation.
- **[paper-mcp](skills/building/paper-mcp/SKILL.md)** — Inspect or edit a live Paper board, including decks, using the Paper MCP tools.
- **[scrapling](skills/building/scrapling/SKILL.md)** — Scrape, crawl, or extract websites with Scrapling, including JavaScript rendering and adaptive selectors.
- **[tailscale](skills/building/tailscale/SKILL.md)** — Configure or troubleshoot Tailscale, headscale, tailnet access policies or clients.
- **[trigger-dev](skills/building/trigger-dev/SKILL.md)** — Build, test, deploy, or debug durable Trigger.dev background tasks and scheduled workflows in TypeScript.

## checking

- **[archify-review](skills/checking/archify-review/SKILL.md)** *(manual-only)* — Archify maintainer reference for issue value, cost and impact.
- **[autofix](skills/checking/autofix/SKILL.md)** *(manual-only)* — Triage existing CodeRabbit GitHub threads and apply individually approved fixes.
- **[code-review](skills/checking/code-review/SKILL.md)** *(manual-only)* — Run an explicitly authorized CodeRabbit review or interpret existing CodeRabbit output.
- **[cost-reducer](skills/checking/cost-reducer/SKILL.md)** — Compare measured cost per successful operation against a comparable baseline.
- **[greploop](skills/checking/greploop/SKILL.md)** — Handle an explicitly requested Greptile feedback cycle for an existing change.
- **[playwright-skill](skills/checking/playwright-skill/SKILL.md)** *(manual-only)* — Run a requested browser regression check using a project test suite or the locked Playwright runner.
- **[roast](skills/checking/roast/SKILL.md)** *(manual-only)* — Optional business viability critique for a discovery interview.
- **[scalability](skills/checking/scalability/SKILL.md)** — Diagnose a measured bottleneck or plan a workload-specific performance test.
- **[security](skills/checking/security/SKILL.md)** — Review a defined application security boundary, its threats and regression tests.
- **[task-to-pr](skills/checking/task-to-pr/SKILL.md)** *(manual-only)* — Run an explicitly requested PR delivery workflow within repository permissions.

## design

- **[archify](skills/design/archify/SKILL.md)** — Create polished, validated architecture, workflow, sequence, data-flow, and lifecycle/state diagrams as explorable standalone HTML with inline SVG, dark/light themes, optional trace motion,…
- **[design-taste-frontend](skills/design/design-taste-frontend/SKILL.md)** *(manual-only)* — Optional visual direction for a new marketing site or portfolio.
- **[impeccable](skills/design/impeccable/SKILL.md)** — Operate on an existing frontend interface through the Impeccable command suite.
- **[paper-deck-style](skills/design/paper-deck-style/SKILL.md)** *(manual-only)* — Slide composition reference for a deck on a Paper board.
- **[ui-ux-pro-max](skills/design/ui-ux-pro-max/SKILL.md)** *(manual-only)* — Query the bundled UI/UX dataset for style, palette, typography, UX, chart or stack guidance.

## sales

- **[customer-support](skills/sales/customer-support/SKILL.md)** — Triage a customer support case or draft a support response using the relevant product policy.
- **[enrich-lead](skills/sales/enrich-lead/SKILL.md)** — Verify business lead evidence from multiple sources when a provider-specific lookup is insufficient.
- **[lead-scrapping-apify](skills/sales/lead-scrapping-apify/SKILL.md)** — Run an authorized Apify lead-discovery actor with a spend limit and resumable output.

## video

- **[ai-video-editor](skills/video/ai-video-editor/SKILL.md)** *(manual-only)* — Explicit Windows NextWork editing requests only.
- **[brag](skills/video/brag/SKILL.md)** *(manual-only)* — Local project input for product-launch-video.
- **[creator-teardown](skills/video/creator-teardown/SKILL.md)** *(manual-only)* — Explicit Windows NextWork creator-style measurements only.
- **[embedded-captions](skills/video/embedded-captions/SKILL.md)** — Add timed rail and embedded captions to existing single-speaker footage.
- **[faceless-explainer](skills/video/faceless-explainer/SKILL.md)** — Make a narrated topic explainer from text without product capture or an existing voiceover.
- **[general-video](skills/video/general-video/SKILL.md)** *(manual-only)* — Custom composition reference for HyperFrames when no specialist matches.
- **[graphic-overlays](skills/video/graphic-overlays/SKILL.md)** — Package an existing talking-head, interview, podcast, or demo video by layering timed graphic overlay cards onto the playing footage: titles, lower-thirds, data callouts, quotes, lists, cha…
- **[hyperframes](skills/video/hyperframes/SKILL.md)** — Route HyperFrames video authoring, motion, media, Studio editing, interactive slides and rendering.
- **[hyperframes-animation](skills/video/hyperframes-animation/SKILL.md)** *(manual-only)* — Motion rules, adapters and blueprints for the HyperFrames authoring workflow.
- **[hyperframes-audio](skills/video/hyperframes-audio/SKILL.md)** — Diagnose or mix existing HyperFrames timeline audio, including ducking, fades and clipping.
- **[hyperframes-cli](skills/video/hyperframes-cli/SKILL.md)** *(manual-only)* — Run the project-local HyperFrames checks or troubleshoot a requested build.
- **[hyperframes-core](skills/video/hyperframes-core/SKILL.md)** *(manual-only)* — HyperFrames composition structure, clip timing and registration reference.
- **[hyperframes-creative](skills/video/hyperframes-creative/SKILL.md)** *(manual-only)* — HyperFrames design, typography and frame specification reference.
- **[hyperframes-keyframes](skills/video/hyperframes-keyframes/SKILL.md)** *(manual-only)* — HyperFrames zoom, crop and reframe mathematics for existing footage.
- **[hyperframes-media](skills/video/hyperframes-media/SKILL.md)** *(manual-only)* — Provider selection and asset preprocessing for HyperFrames media-use.
- **[hyperframes-registry](skills/video/hyperframes-registry/SKILL.md)** — Install and wire registry blocks and components into HyperFrames compositions.
- **[hyperframes-studio](skills/video/hyperframes-studio/SKILL.md)** *(manual-only)* — Editable scene and track conventions for HyperFrames Studio.
- **[media-use](skills/video/media-use/SKILL.md)** — Resolve and reuse local HyperFrames assets, record sources and select an authorized provider.
- **[motion-graphics](skills/video/motion-graphics/SKILL.md)** — Create a short standalone kinetic graphic, title hit or logo reveal.
- **[pr-to-video](skills/video/pr-to-video/SKILL.md)** — Create a video explaining a specific pull request from its verified diff.
- **[product-launch-video](skills/video/product-launch-video/SKILL.md)** — Make a product launch or promo clip.
- **[remotion-to-hyperframes](skills/video/remotion-to-hyperframes/SKILL.md)** *(manual-only)* — Explicit migration of an existing Remotion composition to HyperFrames with source linting and visual parity tests.
- **[remotion-video-prompt](skills/video/remotion-video-prompt/SKILL.md)** *(manual-only)* — Turn a video idea into a Remotion master prompt; also the storyboard reference for shorts.
- **[shorts](skills/video/shorts/SKILL.md)** — Create a YouTube Short or shipped-feature story.
- **[website-to-video](skills/video/website-to-video/SKILL.md)** — Capture a general website/URL and turn it into a HyperFrames video (site tour, showcase, or social clip from the site's own visuals).

## workspace

- **[create-skill](skills/workspace/create-skill/SKILL.md)** *(manual-only)* — Portable skill-authoring reference for skill-evolver and cross-host compatibility.
- **[find-skills](skills/workspace/find-skills/SKILL.md)** *(manual-only)* — Compare trusted skill sources for an explicit installation or discovery request.
- **[herdr](skills/workspace/herdr/SKILL.md)** — Control Herdr, a terminal multiplexer for coding agents.
- **[leaf](skills/workspace/leaf/SKILL.md)** — Preview Markdown with the installed Leaf terminal viewer.
- **[learn-day](skills/workspace/learn-day/SKILL.md)** — Track daily learning and shipped work, write structured Obsidian notes, calculate weekly consistency, detect evidence-backed learning patterns, and coach the next action.
- **[obsidian-vault-tune-up](skills/workspace/obsidian-vault-tune-up/SKILL.md)** — Audit a vault for navigation issues.
- **[plan-day](skills/workspace/plan-day/SKILL.md)** — Turn vague tasks into a realistic time-blocked day, reconcile calendar conflicts, write an approved Obsidian plan, mirror blocks idempotently to a connected calendar, wrap completed work, r…
- **[ponytail](skills/workspace/ponytail/SKILL.md)** *(manual-only)* — Apply /ponytail simplification to one explicitly selected change.
- **[purpose-discovery](skills/workspace/purpose-discovery/SKILL.md)** *(manual-only)* — Explicit discovery interview for an idea without a clear practical use case.
- **[session-handoff](skills/workspace/session-handoff/SKILL.md)** — Prepare a verified handoff for another session on explicit request.
- **[skill-evolver](skills/workspace/skill-evolver/SKILL.md)** — Audit, maintain or sync a cross-agent skill portfolio.
- **[visual-plan](skills/workspace/visual-plan/SKILL.md)** *(manual-only)* — Prepare a visual plan, diagram, wireframe or interactive planning artifact.

## writing

- **[agent-reach](skills/writing/agent-reach/SKILL.md)** *(manual-only)* — Retrieve public content through a named Agent Reach backend; requires its CLI.
- **[caveman](skills/writing/caveman/SKILL.md)** *(manual-only)* — Apply /caveman compression for one explicitly requested answer.
- **[frontend-slides](skills/writing/frontend-slides/SKILL.md)** — Create printable HTML browser slides.
- **[learn-post](skills/writing/learn-post/SKILL.md)** *(manual-only)* — Turn verified learning notes into input for a LinkedIn draft.
- **[linkedin-marketing](skills/writing/linkedin-marketing/SKILL.md)** — Plan, draft or review LinkedIn content.
- **[linkedin-post-writer](skills/writing/linkedin-post-writer/SKILL.md)** *(manual-only)* — LinkedIn drafting reference for factual claims, voice and optional imagery.
- **[researcher](skills/writing/researcher/SKILL.md)** — Synthesize multiple sources for a decision requiring evidence, uncertainty and citations.
- **[resume-tailor](skills/writing/resume-tailor/SKILL.md)** — Tailor a master resume or CV to a specific job description and produce an honest, ATS-readable, recruiter-ready application package.
- **[slideshow](skills/writing/slideshow/SKILL.md)** *(manual-only)* — Interactive deck schema and presenter controls for HyperFrames.
- **[slopmonster](skills/writing/slopmonster/SKILL.md)** *(manual-only)* — Optional local editorial lint for an explicitly requested prose review.
- **[upwork](skills/writing/upwork/SKILL.md)** — Audit an Upwork profile or evaluate and draft a proposal for one job using verified experience.
- **[upwork-proposal](skills/writing/upwork-proposal/SKILL.md)** *(manual-only)* — Job-specific fit and proposal reference for the Upwork workflow.
- **[youtube-researcher](skills/writing/youtube-researcher/SKILL.md)** — Research YouTube topics, niches, creators, channels, competitors, videos, titles, and transcripts using the bundled SerpApi/Supadata helper.
