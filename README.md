# Team Zork Agentic Skills

![Team Zork Agentic Skills — a library of reusable skills your agents load on demand, each defined by a single SKILL.md. Shown as a terminal loading the app-security-audit skill and listing the available skills.](assets/hero.png)

Install individual skills for Codex, Claude Code, or another [supported agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Each folder contains instructions and any files the skill needs.

## Install and update

Use Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). To install `ui-consistency` for your user account, select your agent when prompted.

```sh
npx skills add teamzork/agentic-skills --skill ui-consistency -g
```

To browse the collection without installing anything, run `npx skills add teamzork/agentic-skills --list`. Use the **install name** from the tables below with `--skill`. Add `-a codex` to target Codex.

Pushing a change to GitHub leaves installed copies untouched. Check for updates, review the [changelog](CHANGELOG.md), then update the skills you want.

```sh
# Check all your global Team Zork skills
npx skills check -g --source teamzork/agentic-skills

# Update one skill
npx skills update -g ui-consistency

# Or update all your installed Team Zork skills
npx skills update -g --source teamzork/agentic-skills
```

These commands track the default branch. For announcements, select **Watch → Custom → Releases** on GitHub. [Browse releases](https://github.com/teamzork/agentic-skills/releases).

### Moving from a manual install or Codex skill-installer

1. Find the existing folder, for example `~/.codex/skills/ui-consistency`. Check whether it's a symlink. Back up the entire skill outside every agent's skill search path and preserve any local edits.
2. Move the old folder or link out of the search path. Run the install command above. Keep a single active copy per scope to avoid duplicate entries.
3. Compare the backup with the installed files. Put project conventions in your application repository. For example, `ui-consistency` reads `docs/ui-consistency-seeds.md` for palettes, existing components and search patterns. [Example seeds](tests/ui-consistency/docs/ui-consistency-seeds.md).
4. Run `npx skills list -g` and try the skill. Restart the agent if its list is stale. To roll back, remove the managed copy with `npx skills remove ui-consistency -g` and restore the backup.

### Sharing a version with a team

Run these commands from the **consuming project**. Choose project scope if prompted.

```sh
npx skills add teamzork/agentic-skills --skill ui-consistency -a codex -y
```

Commit `skills-lock.json`. Either commit the installed project files alongside it, or ignore the generated files and have teammates run `npx skills install` after checkout. Use `npx skills install --frozen-lockfile` in CI for a reproducible install.

For upgrades, run `npx skills update -p ui-consistency` on a branch. Review the lockfile and any tracked skill files together in a pull request. To roll back, revert that change and restore with `npx skills install`. Keep local edits backed up before updating or restoring.

## Reusable skills

| Install name | What it does |
| --- | --- |
| [ai-press-release-placement](ai-press-release-placement/SKILL.md) | Plan press releases for product discovery in AI search. |
| [app-design-audit](app-design-audit/SKILL.md) | Review hierarchy, typography, accessibility and interaction design. |
| [app-security-audit](app-security-audit/SKILL.md) | Review authentication, secrets, rate limits and production readiness. |
| [backstory-maker](backstory-maker/SKILL.md) | Draft a founder or company story in eight beats. |
| [code-ux-review](code-ux-review/SKILL.md) | Review code quality and the user experience of a change together. |
| [daniel-testing-approach](daniel-testing-approach/SKILL.md) | Plan service-level tests for APIs with routes, controllers and services. |
| [mobile-responsiveness](zork-mobile-responsiveness/SKILL.md) | Design responsive layouts, touch targets and mobile navigation. |
| [private-public-export](private-public-export/SKILL.md) | Publish selected files from a private repository using an allowlist. |
| [product-image-maker](product-image-maker/SKILL.md) | Design and render marketing graphics from an existing product's visual style. |
| [reddit-growth-research-zero-to-100](reddit-growth-research-zero-to-100/SKILL.md) | Research communities and draft outreach for early users. |
| [saas-launch-architect](saas-launch-architect/SKILL.md) | Plan product development and go-to-market work for a SaaS launch. |
| [ui-consistency](ui-consistency/SKILL.md) | Find duplicate markup, missing dark-mode pairs and inconsistent surface elevation. |

## Artis project skills

These assume the Artis codebase and conventions. Install them in that project or adapt them before use elsewhere. A few historical `zork-` folders have shorter or Artis-specific install names. The links preserve existing paths.

| Install name | What it does |
| --- | --- |
| [artis-automated-tests](artis-automated-tests/SKILL.md) | Write and run integration and end-to-end tests. |
| [artis-class-naming](zork-class-naming/SKILL.md) | Apply Artis HTML class conventions. |
| [artis-search-commands](zork-search-commands/SKILL.md) | Search the Artis repository with ripgrep and fd. |
| [artis-ui-review](zork-ui-review/SKILL.md) | Check Astro and Tailwind changes against Artis UI conventions. |

## Contributing

See the [maintainer guide](CONTRIBUTING.md) for the skill format, local checks and release process. Each skill includes the [MIT license](LICENSE).
