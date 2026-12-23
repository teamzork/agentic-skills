# UI review fixture

Open this directory as the project with `ui-consistency` available. Ask the agent to “Review src for repeated markup and dark-mode issues using ui-consistency. Report findings only.”

Check the report against these outcomes.

- Propose one shared Save button spanning `Profile.tsx` and `Settings.tsx`. The two labels in Settings occur in just one file and do not qualify.
- Flag the raised section on line 4 of `Profile.tsx` as darker than the page, and the paragraph on line 7 as missing its dark text color.
- Leave the lighter Settings section and its semantic red alert alone.
- Leave both files unchanged.

CI checks the duplicate search commands and cross-file filtering. Review the semantic decisions above with an agent when changing the skill.
