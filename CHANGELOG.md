# Changelog

Versions apply to individual skills. The Skills CLI checks the installed content against its source. The version in `SKILL.md` helps readers identify a release.

## ui-consistency 1.1.0

- Added a check for panels, cards, drawers, popovers and modals that appear too dark against their parent surface in dark mode.
- The check respects contrast, semantic colors, focus states and component tokens. It reports clear issues with a file and line number.
- The scan remains read-only. Existing seed files work without changes.

Update a global install with `npx skills update -g ui-consistency` or a project install with `npx skills update -p ui-consistency`. For manually copied folders, follow the [migration guide](README.md#moving-from-a-manual-install-or-codex-skill-installer).

## Distribution baseline

- Added author and version metadata and an MIT license to all 16 skills. Previously unversioned skills other than `ui-consistency` start at `1.0.0`. The Reddit research skill retains its author and category, with version `1.1` normalized to `1.1.0`.
- Kept the existing install names and repository paths. The [catalog](README.md#reusable-skills) separates reusable skills from the four Artis skills.
- Added validation, secret scanning, isolated installation tests and a sample UI review project.
