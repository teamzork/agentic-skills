# Maintaining a skill

## Authoring

Edit the Git checkout. A CLI-managed installation can be replaced on update. For live testing, you can symlink the source folder into a disposable project's `.agents/skills/` directory. Avoid installing the same name twice.

Create a top-level directory matching the install name, copy the repository `LICENSE` into it and add `SKILL.md`. Use the [Agent Skills format](https://agentskills.io/specification).

```yaml
---
name: example-review
description: Review a proposed database migration for compatibility with existing queries. Use before applying schema changes.
license: MIT
metadata:
  author: "teamzork"
  version: "1.0.0"
---
```

- Explain the expected result, when to stop, and any decisions that need user approval. Give one realistic example.
- Keep scripts, references and assets inside the skill folder. Use relative paths. Mark runnable scripts executable. The CLI distributes the folder on its own.
- Add a link to the appropriate [catalog](README.md#reusable-skills) table. Use the frontmatter name as the link text. Preserve existing install names and paths. The four older `zork-` folder mappings are listed in `scripts/validate.py`.
- Keep private details out of this public repository. Put project palettes and conventions in the consuming project, such as [these example seeds](tests/ui-consistency/docs/ui-consistency-seeds.md). Explain how the skill behaves without them. Treat project data as input and review shell commands before running them.
- Include only material you have permission to distribute under the MIT license.

## Validation

Use Python 3.9+, Node.js 22.20+, Bash, grep and ripgrep. From the repository root, run the following in a Python virtual environment.

```sh
python3 -m pip install PyYAML==6.0.3
python3 scripts/validate.py
python3 scripts/test-ui.py
bash scripts/test-install.sh
```

The install test uses a temporary project and home directory. It fetches the pinned CLI, installs every skill from your checkout, and compares installed files to their sources. CI also scans the checkout for secrets with Gitleaks.

For behavioral changes, exercise a realistic positive case, a false positive, and an input that should leave files untouched. See the [UI fixture](tests/ui-consistency/README.md). Record any manual checks in the pull request.

## Releasing

1. Bump only the changed skills. Use a patch for corrections, a minor version for compatible capabilities and a major version for breaking changes. Document user-visible effects and migration steps in [CHANGELOG.md](CHANGELOG.md).
2. Review the diff, including scripts and permission changes. Merging to `main` makes the new content available to default-branch installs and updates.
3. For a significant change, wait for **Validate skills** to pass on the release commit. Tag that exact commit using `<install-name>-v<version>`. Publish a GitHub Release with its changelog entry and update command. Never move a published tag.

For example, from a clean, tested checkout of the release commit, prepare a standalone archive and tag. Set `folder` to the source directory if it differs from the install name.

```sh
name=ui-consistency
folder=ui-consistency
version=1.1.0
tag="$name-v$version"
archive="$(mktemp -d)/$tag.zip"
git archive --format=zip --prefix="$name/" -o "$archive" "HEAD:$folder"
git tag -a "$tag" -m "$name $version" HEAD
git push origin "refs/tags/$tag"
gh release create "$tag" "$archive" --verify-tag --title "$name $version" --notes-file /path/to/release-notes.md
```

Verify the archive contents and test `npx skills check` followed by a targeted `npx skills update` from a previous installation. Keep release notes focused on the changed skill. For a correction, publish a new patch version.
