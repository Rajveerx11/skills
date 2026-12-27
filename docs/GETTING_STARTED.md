# Getting Started

This repository is the canonical source for 79 portable skills shared across Codex, Claude Code, a common agent-skills root, and Hermes Agent.

## Requirements

- Git
- Python 3.10 or newer
- Node.js and Bash for the complete release test suite
- Any CLI, MCP server, API credential, or media dependency required by an individual skill

Installing a skill gives an agent its workflow instructions and bundled resources. It does not automatically install every external dependency mentioned by that skill.

## Clone

```bash
git clone https://github.com/Rajveerx11/skills.git
cd skills
```

## Install for Codex, Claude Code, and the shared agent root

The target mapping lives in [`skills-manifest.json`](../skills-manifest.json). Preview changes first:

```powershell
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --details
```

Apply the exact, backup-backed sync:

```powershell
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --apply
python skills/workspace/skill-evolver/scripts/sync_portfolio.py . --verify-only
```

The sync process:

- installs only targets declared in the manifest;
- stages all operations before changing an install root;
- backs up overwritten or pruned files under `~/.skill-evolver/backups`;
- excludes personal learning, caches, credentials, and execution output;
- rolls back the transaction if an operation or final verification fails.

## Use a skill

Agents load most skills on their own when a task matches. Skills marked *(manual-only)* in the [README](../README.md) wait until you ask for them:

| Agent | Run a skill by name |
|---|---|
| Claude Code | `/skill-name` |
| Codex | `$skill-name` |
| Pi | `/skill:skill-name` |
| Other agents | Ask for the skill by name |

Restart open agent sessions after an install or update. See [Automatic and manual-only skills](MAINTENANCE.md#automatic-and-manual-only-skills) for details.

## Install for Hermes Agent

For discovery without bulk installation, add the repository as a custom tap:

```bash
hermes skills tap add Rajveerx11/skills
hermes skills search scrapling --source Rajveerx11/skills
```

For full local access to all 79 skills, use the preview-first installer:

```bash
python scripts/install_hermes.py .
python scripts/install_hermes.py . --apply
python scripts/install_hermes.py . --verify-only
```

The installer honors `HERMES_HOME`. Without that variable, it uses `%LOCALAPPDATA%\hermes` on Windows and `~/.hermes` on Linux or macOS. It installs the portfolio under `skills/rajveer-skills`, creates a receipt, backs up an older portfolio copy, and verifies exact hashes.

Restart the Hermes session after installation so its skill index refreshes. See [Hermes Agent Setup](HERMES.md) for updates, configuration imports, and troubleshooting.

## Validate the repository

```powershell
python skills/workspace/skill-evolver/scripts/run_release_checks.py .
```

The release gate validates frontmatter, profiles, resources, relative links, Python syntax, JavaScript syntax, shell syntax, deterministic catalogs, the Hermes category index, and representative tests.

## Repository map

```text
skills/
├── docs/                         # User and maintainer documentation
├── scripts/                      # Hermes bulk installer and tests
├── skills/                       # Canonical category/skill packages
├── skills-manifest.json          # Codex, Claude, and shared-root mapping
├── skills.sh.json                # Hermes/skills.sh category groupings
└── README.md                     # Generated portfolio catalog
```

Each canonical package contains a required `SKILL.md` and may include `agents/`, `references/`, `scripts/`, `assets/`, templates, or tests.
