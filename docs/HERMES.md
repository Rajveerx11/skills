# Hermes Agent Setup

Bulk updates require a matching previous install receipt and an unchanged, link-free destination. If the installer reports local edits or links, keep the existing tree and reconcile individual files. Preserve private state and never remove links just to force installation.


This portfolio supports Hermes Agent through both its GitHub skill-source system and a local bulk installer.

## Choose an installation mode

### Custom tap: browse and install selectively

```bash
hermes skills tap add Rajveerx11/skills
hermes skills search video --source Rajveerx11/skills
```

`skills.sh.json` supplies seven category groupings to Hermes. Adding a tap registers the repository as a source; it does not install every skill locally.

### Bulk installer: enable the complete portfolio

```bash
git clone https://github.com/Rajveerx11/skills.git
cd skills
python scripts/install_hermes.py .
python scripts/install_hermes.py . --apply
python scripts/install_hermes.py . --verify-only
```

Default destination:

| Platform | Hermes home | Portfolio destination |
|---|---|---|
| Windows | `%LOCALAPPDATA%\hermes` | `%LOCALAPPDATA%\hermes\skills\rajveer-skills` |
| Linux/macOS | `~/.hermes` | `~/.hermes/skills/rajveer-skills` |
| Custom profile | `$HERMES_HOME` | `$HERMES_HOME/skills/rajveer-skills` |

The installer refuses a destination whose final directory is not `rajveer-skills`. This prevents accidental replacement of a broad skills directory.

## Verify Hermes visibility

```bash
hermes skills list --source local
```

Installed entries should show `rajveer-skills` as their category or local source. Start a new Hermes session after installation or update.

## Update an existing installation

```bash
cd skills
git pull --ff-only
python scripts/install_hermes.py .
python scripts/install_hermes.py . --apply
python scripts/install_hermes.py . --verify-only
```

Before replacement, the installer moves the previous portfolio to a timestamped directory under the active Hermes home's `skill-backups/`. A `receipt.json` records source, destination, skill count, hash, and backup path.

### Update individual files

When the installer refuses because of private state, links, or local edits:

1. Confirm that the installed file matches the previous repository version. If it does not, merge the local edits first.
2. Back up the installed file.
3. Copy the new version from `skills/<category>/<name>/` to the same path under `skills/rajveer-skills/`.
4. Compare the two files, then restart the Hermes session.

`--verify-only` also refuses these installs, so compare the files directly.

## Manual-only skills

Hermes ignores the `disable-model-invocation` flag, so it lists manual-only skills like any other. Their descriptions start with "Explicit use only", which discourages automatic use but does not block it.

To block a skill completely, add it to `config.yaml` in the active Hermes home:

```yaml
skills:
  disabled:
    - autofix
```

A disabled skill cannot be used at all until you remove it from the list. Check the result with `hermes skills list`.

## Import Claude Code or Codex configuration

Hermes has a separate preview-first importer:

```bash
hermes import-agent claude-code --dry-run
hermes import-agent codex --dry-run
```

These commands can translate global instructions, command rules, MCP server definitions, and skills. Important boundaries:

- Agent credential files are never imported.
- Secret-looking MCP environment variables and headers are stripped.
- Imported MCP credentials must be re-added deliberately through Hermes setup or its environment file.
- Applying either importer also copies skills into a separate import namespace. If this portfolio is already installed through `install_hermes.py`, applying the agent importer can create duplicate skill copies.
- Codex plugins and Claude plugins are product-specific packages, not portable `SKILL.md` files. This repository does not clone or install them.

Use the repository installer for skills. Use `import-agent` only when you also need settings or instructions and have reviewed its complete dry-run plan.

Official references:

- [Hermes skills system](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/skills.md)
- [Hermes import from other agents](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/import-from-other-agents.md)
- [Hermes skill authoring](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/developer-guide/creating-skills.md)

## Troubleshooting

### Installer succeeds but skills are absent

1. Run `hermes config path` and confirm the active Hermes home.
2. Check whether `HERMES_HOME` selects another profile.
3. Run `python scripts/install_hermes.py . --verify-only`.
4. Restart the Hermes session.
5. Run `hermes skills list --source local`.

### Skill loads but a command fails

Skill installation does not install external CLIs, runtimes, browsers, MCP servers, or API credentials. Read that skill's requirements and configure the missing dependency separately.

### Restore the previous portfolio

Find the latest receipt under the active Hermes home's `skill-backups/`. Move the current `skills/rajveer-skills` directory aside, then restore the receipt's `previous_install_backup` path. Do not replace the whole Hermes skills root.
