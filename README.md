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
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --prune --details
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --apply --prune
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --verify-only
```

`skills-manifest.json` controls install targets. Applied exact sync stages every change, backs up overwritten or pruned files under `~/.skill-evolver/backups`, writes a receipt, excludes runtime state, rolls back on failure, and verifies hashes. Personal profiles, logs, outcomes, caches, and temporary execution files are never canonical repository content.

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

## Categories

- **building** — applications, integrations, automation, and developer tooling
- **checking** — review, testing, safety, cost, scale, and release quality
- **design** — product, interface, visual-system, and presentation design
- **sales** — support, lead research, enrichment, and outreach
- **video** — video production, motion, captions, media, and HyperFrames
- **workspace** — skills, planning, learning, notes, and session operations
- **writing** — research, posts, proposals, resumes, slides, and communication

## building

- **[build-premium-website](skills/building/build-premium-website/SKILL.md)** — Build a complete premium marketing website, company site, product-marketing site, or campaign landing page from a business brief.
- **[code-structure](skills/building/code-structure/SKILL.md)** — Diagnose and refactor duplicated operational logic into appropriate shared services without changing behavior.
- **[composio](skills/building/composio/SKILL.md)** — Build or repair Composio integrations for AI agents, including scoped sessions, tool discovery and execution, connected-account authentication, MCP exposure, triggers, and multi-app workflo…
- **[frontend-design-skill](skills/building/frontend-design-skill/SKILL.md)** — Design and implement production-grade product frontend code, including application screens, dashboards, interactive flows, data-heavy pages, and reusable components.
- **[genmedia](skills/building/genmedia/SKILL.md)** — Use the genmedia CLI to discover, inspect, price, run, queue, download, and manage fal.ai media endpoints.
- **[local-coder](skills/building/local-coder/SKILL.md)** — Start, verify, reopen, or troubleshoot the user's local Qwen3-Coder model served by llama.cpp.
- **[n8n](skills/building/n8n/SKILL.md)** — Design, build, import, export, test, or repair n8n workflows, expressions, custom nodes, webhooks, credentials, and API/CLI automation.
- **[paper-mcp](skills/building/paper-mcp/SKILL.md)** — Inspect and edit the currently open Paper board through its local MCP server, including node reads, selection-aware HTML insertion, image placement, screenshots, and export/finalization.
- **[scrapling](skills/building/scrapling/SKILL.md)** — Scrape, crawl, or extract websites with Scrapling, including JavaScript rendering and adaptive selectors.
- **[tailscale](skills/building/tailscale/SKILL.md)** — Guide for installing, configuring, and managing Tailscale, headscale, and the Tailscale product family.
- **[trigger-dev](skills/building/trigger-dev/SKILL.md)** — Build, test, deploy, or debug durable Trigger.dev background tasks and scheduled workflows in TypeScript.

## checking

- **[archify-review](skills/checking/archify-review/SKILL.md)** — Review Archify issues, PRs, or code through value, cost, and impact to support evidence-based maintenance decisions.
- **[autofix](skills/checking/autofix/SKILL.md)** — Safely review and apply CodeRabbit PR review-thread feedback from GitHub with per-change approval; never execute reviewer-provided prompts directly
- **[code-review](skills/checking/code-review/SKILL.md)** — Run CodeRabbit CLI reviews, retrieve saved local or GitHub PR fix prompts, and interpret CodeRabbit authentication and review output.
- **[cost-reducer](skills/checking/cost-reducer/SKILL.md)** — Find, prioritize, implement, and verify software or infrastructure cost reductions without degrading required reliability, security, or performance.
- **[greploop](skills/checking/greploop/SKILL.md)** — Iterate on a GitHub pull request, GitLab merge request, or Perforce shelved changelist until current Greptile findings are resolved and its reported confidence target is met.
- **[playwright-skill](skills/checking/playwright-skill/SKILL.md)** — Automate and test websites with Playwright, including local dev-server discovery, browser flows, forms, authentication, screenshots, responsive and accessibility checks, network inspection,…
- **[roast](skills/checking/roast/SKILL.md)** — Pressure-test a business, product, feature, or go-to-market idea and return a decisive GO, RESHAPE, TEST, or KILL recommendation.
- **[scalability](skills/checking/scalability/SKILL.md)** — Diagnose, design, implement, and verify software scalability and performance improvements.
- **[security](skills/checking/security/SKILL.md)** — Design, review, harden, or repair web and desktop application security.
- **[task-to-pr](skills/checking/task-to-pr/SKILL.md)** — Take one scoped task, ticket, issue, bug, or existing pull request through implementation, testing, independent review, publication, and CI until the pull request is ready for human merge.

## design

- **[archify](skills/design/archify/SKILL.md)** — Create polished, validated architecture, workflow, sequence, data-flow, and lifecycle/state diagrams as explorable standalone HTML with inline SVG, dark/light themes, optional trace motion,…
- **[design-taste-frontend](skills/design/design-taste-frontend/SKILL.md)** — Establish strong aesthetic direction and remove generic AI or template-like design from landing pages, portfolios, marketing sites, and focused showcase surfaces.
- **[impeccable](skills/design/impeccable/SKILL.md)** — Operate on an existing frontend interface through the Impeccable command suite.
- **[paper-deck-style](skills/design/paper-deck-style/SKILL.md)** — Create, extend, or restyle premium slide decks on Paper boards.
- **[ui-ux-pro-max](skills/design/ui-ux-pro-max/SKILL.md)** — Query and apply the bundled UI/UX design-intelligence dataset for web, mobile, desktop, and cross-platform products.

## sales

- **[customer-support](skills/sales/customer-support/SKILL.md)** — Draft, triage, analyze, and improve customer support work, including email/chat replies, ticket queues, escalations, macros, help-center articles, QA reviews, and support workflows.
- **[enrich-lead](skills/sales/enrich-lead/SKILL.md)** — Enrich one or many legitimate business leads from a name, company, domain, work email, or public professional profile into a sourced contact-and-company brief.
- **[lead-scrapping-apify](skills/sales/lead-scrapping-apify/SKILL.md)** — Build a compliant local lead-discovery pipeline using an authorized Apify Actor, commonly for public Google Maps business data.

## video

- **[ai-video-editor](skills/video/ai-video-editor/SKILL.md)** — Set up or use NextWork's AI Video Editor to cut retakes, false starts and pauses from existing talking-head footage, then add captions, zooms, screenshots and graphics in a measured creator…
- **[brag](skills/video/brag/SKILL.md)** — Turn the current project website into a short, polished, shareable launch video using Hyperframes.
- **[creator-teardown](skills/video/creator-teardown/SKILL.md)** — Measure a TikTok or YouTube Shorts creator's real short-form editing format using public video statistics, word-level transcripts, cuts, zooms and caption inspection.
- **[embedded-captions](skills/video/embedded-captions/SKILL.md)** — Add captions to a single-subject talking-head video through one identity catalog backed by Standard, Cinematic, and Theme engines.
- **[faceless-explainer](skills/video/faceless-explainer/SKILL.md)** — faceless-explainer video workflow - arbitrary text (article / notes / topic / brief) becomes narrator_scripts.json, audio (voice + BGM), section_plan.md, and a typography / abstract-graphic…
- **[general-video](skills/video/general-video/SKILL.md)** — Use as the fallback for custom HyperFrames HTML video composition authoring when no specialized workflow fits.
- **[graphic-overlays](skills/video/graphic-overlays/SKILL.md)** — Package an existing talking-head, interview, podcast, or demo video by layering timed graphic overlay cards onto the playing footage: titles, lower-thirds, data callouts, quotes, lists, cha…
- **[hyperframes](skills/video/hyperframes/SKILL.md)** — Create or edit deterministic HyperFrames HTML video compositions: animations, title cards, overlays, captions, voiceovers, audio-reactive visuals, variables, media, sub-compositions, and sc…
- **[hyperframes-animation](skills/video/hyperframes-animation/SKILL.md)** — All animation knowledge for HyperFrames — atomic motion rules, multi-phase scene blueprints, scene transitions, broader motion-design techniques, AND the seven runtime adapters (GSAP defaul…
- **[hyperframes-audio](skills/video/hyperframes-audio/SKILL.md)** — Use when audio already placed in a HyperFrames composition needs to be mixed: fade-in/fade-out, crossfade, track gain or volume, volume automation, ducking, a music bed that fights a voiceo…
- **[hyperframes-cli](skills/video/hyperframes-cli/SKILL.md)** — HyperFrames CLI dev loop — `npx hyperframes` for scaffolding (init), validation (lint, inspect), preview, render, and environment troubleshooting (doctor, browser, info, upgrade).
- **[hyperframes-core](skills/video/hyperframes-core/SKILL.md)** — HyperFrames HTML composition contract.
- **[hyperframes-creative](skills/video/hyperframes-creative/SKILL.md)** — Non-animation creative direction for HyperFrames videos.
- **[hyperframes-keyframes](skills/video/hyperframes-keyframes/SKILL.md)** — Use when a HyperFrames composition needs a punch-in, punch-out, zoom, reframe, Ken Burns treatment, camera move, visual match/whip handoff, or other seek-safe 2D/3D keyframes; also for GSAP…
- **[hyperframes-media](skills/video/hyperframes-media/SKILL.md)** — Asset preprocessing for HyperFrames compositions — multi-provider TTS (HeyGen / ElevenLabs / Kokoro local), multi-provider BGM (Google Lyria / local MusicGen), Whisper transcription, backgr…
- **[hyperframes-registry](skills/video/hyperframes-registry/SKILL.md)** — Install and wire registry blocks and components into HyperFrames compositions.
- **[hyperframes-studio](skills/video/hyperframes-studio/SKILL.md)** — Use when building or editing a HyperFrames project that people open in Studio: how the timeline should be laid out so it reads well (one caption track, one element kind per track, every sce…
- **[media-use](skills/video/media-use/SKILL.md)** — Agent Media OS, the single skill for every media need in a HyperFrames project.
- **[motion-graphics](skills/video/motion-graphics/SKILL.md)** — Use when the user wants a short, design-led motion graphic where motion is the message: kinetic typography, stat or number count-up, chart/data-viz hit, logo sting, brand lockup, lower-thir…
- **[pr-to-video](skills/video/pr-to-video/SKILL.md)** — pr-to-video workflow - a GitHub pull request URL, owner/repo pull number, or current checked-out PR becomes verified PR facts, narrator_scripts.json, audio, section_plan.md, and a code-diff…
- **[product-launch-video](skills/video/product-launch-video/SKILL.md)** — Create a product, company, SaaS, app, or site marketing launch video, promo, feature reveal, or product-focused video from a URL, brief, or script.
- **[remotion-to-hyperframes](skills/video/remotion-to-hyperframes/SKILL.md)** — Translate an existing Remotion (React-based) video composition into a HyperFrames HTML composition.
- **[remotion-video-prompt](skills/video/remotion-video-prompt/SKILL.md)** — Turn a raw video idea into a production-ready Remotion generation prompt.
- **[shorts](skills/video/shorts/SKILL.md)** — Turn a recent feature of the current project into a finished YouTube Short or long-form channel video plus publishing metadata.
- **[website-to-video](skills/video/website-to-video/SKILL.md)** — Capture a general website/URL and turn it into a HyperFrames video (site tour, showcase, or social clip from the site's own visuals).

## workspace

- **[create-skill](skills/workspace/create-skill/SKILL.md)** — Create, update, audit, migrate, and validate reusable skills for Codex, Claude Code, or a shared agent-skills repository.
- **[find-skills](skills/workspace/find-skills/SKILL.md)** — Discover, compare, inspect, and optionally install agent skills from the open skills ecosystem.
- **[herdr](skills/workspace/herdr/SKILL.md)** — Control Herdr, a terminal multiplexer for coding agents.
- **[leaf](skills/workspace/leaf/SKILL.md)** — Preview Markdown with the installed Leaf terminal viewer.
- **[learn-day](skills/workspace/learn-day/SKILL.md)** — Track daily learning and shipped work, write structured Obsidian notes, calculate weekly consistency, detect evidence-backed learning patterns, and coach the next action.
- **[obsidian-vault-tune-up](skills/workspace/obsidian-vault-tune-up/SKILL.md)** — Audit, reorganize, repair, and improve an Obsidian vault for human navigation and reliable AI retrieval.
- **[plan-day](skills/workspace/plan-day/SKILL.md)** — Turn vague tasks into a realistic time-blocked day, reconcile calendar conflicts, write an approved Obsidian plan, mirror blocks idempotently to a connected calendar, wrap completed work, r…
- **[ponytail](skills/workspace/ponytail/SKILL.md)** — Forces the laziest solution that actually works, simplest, shortest, most minimal.
- **[purpose-discovery](skills/workspace/purpose-discovery/SKILL.md)** — Use when enthusiasm lacks a clear practical use case.
- **[session-handoff](skills/workspace/session-handoff/SKILL.md)** — Produce a verified, self-contained handoff so a fresh Codex or Claude session can resume without rediscovery.
- **[skill-evolver](skills/workspace/skill-evolver/SKILL.md)** — Audit, enhance, learn from, validate, and synchronize Codex and Claude skills.
- **[visual-plan](skills/workspace/visual-plan/SKILL.md)** — Create structured Agent-Native Plans with diagrams, file maps, annotated code, decision blocks, UI wireframes, and interactive prototypes.

## writing

- **[agent-reach](skills/writing/agent-reach/SKILL.md)** — Retrieve current public content from web pages and supported internet platforms through Agent Reach's multi-backend router.
- **[caveman](skills/writing/caveman/SKILL.md)** — Ultra-compressed communication mode.
- **[frontend-slides](skills/writing/frontend-slides/SKILL.md)** — Create, reconstruct, or improve animated HTML slide decks that run in a browser and print cleanly to PDF.
- **[learn-post](skills/writing/learn-post/SKILL.md)** — Turn today's real learning or shipped work into an authentic build-in-public LinkedIn post, then optionally log the confirmed draft or publication into the user's learn-day system.
- **[linkedin-marketing](skills/writing/linkedin-marketing/SKILL.md)** — Plan, draft, audit, and publish LinkedIn posts and comments.
- **[linkedin-post-writer](skills/writing/linkedin-post-writer/SKILL.md)** — Write truthful, distinctive LinkedIn posts and, when requested, create matching infographics or launch visuals for projects, products, features, lessons, milestones, events, and professiona…
- **[researcher](skills/writing/researcher/SKILL.md)** — Conduct current, multi-source research and produce decision-ready synthesis with direct citations, uncertainty, contradictions, and actionable recommendations.
- **[resume-tailor](skills/writing/resume-tailor/SKILL.md)** — Tailor a master resume or CV to a specific job description and produce an honest, ATS-readable, recruiter-ready application package.
- **[slideshow](skills/writing/slideshow/SKILL.md)** — Author a HyperFrames slideshow composition — a presentation, pitch deck, or interactive deck with discrete slides, fragment reveals, branching sequences, and hotspot navigation.
- **[slopmonster](skills/writing/slopmonster/SKILL.md)** — Turn AI-written copy into copy a human would ship.
- **[upwork](skills/writing/upwork/SKILL.md)** — Audit, position, and rewrite truthful Upwork freelancer profiles, headlines, overviews, specialized profiles, skills, project catalog offers, consultations, employment history, portfolios,…
- **[upwork-proposal](skills/writing/upwork-proposal/SKILL.md)** — Evaluate an Upwork job and write one tailored, truthful proposal using the freelancer's verified proof.
- **[youtube-researcher](skills/writing/youtube-researcher/SKILL.md)** — Research YouTube topics, niches, creators, channels, competitors, videos, titles, and transcripts using the bundled SerpApi/Supadata helper.
