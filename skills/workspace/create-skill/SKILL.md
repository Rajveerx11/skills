---
name: create-skill
description: "Explicit use only. Portable skill-authoring reference for skill-evolver and cross-host compatibility."
disable-model-invocation: true
---

# Create Skill

Build skills that give advanced models useful domain leverage without replacing judgment with boilerplate.

Read [references/platforms.md](references/platforms.md) when selecting runtime-specific metadata or install paths. Read [references/examples.md](references/examples.md) only when a concrete pattern is needed.

## Modes

- **Create**: build a new skill and reusable resources.
- **Update**: improve an existing skill while preserving its working contracts.
- **Audit**: diagnose trigger, portability, context, workflow, resource, and validation problems.
- **Migrate**: make a runtime-specific skill portable across Codex and Claude Code.

## End-to-end workflow

### 1. Discover context

Inspect repository instructions, target agent, skill roots, duplicate names, nearby conventions, expected artifacts, failure modes, and side effects before asking questions. Infer low-risk details. Ask one consolidated clarification only when scope, authority, cost, or irreversible behavior would materially change.

### 2. Model the skill

Write a compact internal contract:

- outcome the skill must produce;
- three realistic trigger examples and two near-miss examples;
- repeated human work to automate;
- required scripts, references, or assets;
- freedom class: high, medium, or low;
- hard safety, schema, platform, or tool constraints;
- three observable quality gates.

Use high freedom for writing, design, strategy, and synthesis. Use medium freedom for mixed workflows. Use low freedom for destructive operations, fragile APIs, exact formats, releases, and security invariants.

### 3. Choose scope and portability

Prefer a shared portable skill when both agents should use it:

```text
skill-name/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
├── references/
└── assets/
```

For portable `SKILL.md` frontmatter, use only `name` and `description`. Add runtime-specific fields only when the user explicitly wants a single-runtime skill and the current runtime supports them.

Default to project scope for project-specific behavior, global scope for cross-project behavior, and an existing canonical skills repository when it already controls installed copies. Never edit managed system skills, plugin caches, or package-generated vendor files; create an owned fork.

### 4. Initialize and build resources

For a new Codex-compatible skill, locate the installed `skill-creator` helper and run:

```bash
python scripts/init_skill.py skill-name --path <target-root> --resources scripts,references --interface "display_name=Skill Name" --interface "short_description=Short useful description" --interface "default_prompt=Use $skill-name to complete the task."
```

Request only needed resource directories. Delete placeholders. For updates, patch the smallest complete surface.

- Put deterministic or repeatedly rewritten operations in `scripts/`.
- Put optional domain detail in `references/`.
- Put output templates, fonts, icons, and boilerplate in `assets/`.
- Keep core routing and workflow in `SKILL.md`.

Run every new script on a representative fixture.

### 5. Author `SKILL.md`

```yaml
---
name: concise-kebab-case
description: What it does. Use when the user asks for concrete trigger contexts.
---
```

Write the body as a short brief. Capable agents work out the steps; tell them what they cannot know.

```markdown
# Why
Who needs this and what goes wrong without it.

# Output
- The finished thing, and what makes it good

# Must know
- Facts, limits and traps an agent would not guess

# Never
- Hard limits: safety, truth, cost, authority

# Check
- How to prove the result works
```

1. Leave out anything a strong agent already does well: generic steps, role-play openers, pep talk, repeated rules.
2. Add a `Must know` line only for a real fact or a failure someone has seen.
3. Keep exact steps where order or syntax matters: destructive operations, fragile APIs, exact formats, releases, security.
4. Put detail needed only sometimes one level down in `references/`, and say when to read it.
5. Aim for under 300 words. Going over is fine when every line earns its place.
6. Never embed secrets, personal runtime logs, temporary files, or generated caches.
7. Do not add README, changelog, install guide, or process diary inside the skill.

### 6. Add agent metadata

For Codex discovery, generate `agents/openai.yaml` with the official helper when available. Supply a clear display name, a 25–64 character short description, and a one-sentence default prompt explicitly mentioning `$skill-name`. Quote strings. Add no icon or brand fields without actual assets or values.

### 7. Validate behavior

Run the platform validator:

```bash
python scripts/quick_validate.py <skill-folder>
```

Then verify:

- name matches folder and description handles positive and negative triggers;
- every relative reference resolves;
- scripts pass representative success and failure fixtures;
- runtime metadata matches the body;
- a fresh agent can complete a realistic task without hidden context;
- safety and user authority remain intact.

For a substantial change, test it against the current version and no skill at all, following [references/evals.md](references/evals.md). Shorter is not proof of better: keep the current skill when it wins.

### 8. Install and hand off

Sync approved canonical files only. Back up overwritten globals, exclude runtime learning and caches, verify copied hashes, then report changed paths, targets, test evidence, dependencies, and rollback source.

## Guardrails

- A skill cannot grant authority beyond the user's request.
- Never make deterministic protocols “creative.”
- Never copy managed vendor skills into a public repository without checking license and provenance.
- Never learn from silence, model self-rating, or one unverified result.
- Prefer one sharp skill over overlapping instructions that compete for context.
