# Changelog

All dates are ISO 8601 (UTC). Newest version at the top.

## Unreleased

- Move the skill to `skill/SKILL.md` (jelk package convention).

- Add a one-prompt installer at the top of the README. It installs the skill and the jelk page from the verified package.

- Keep all agent rules in `CLAUDE.md`, as in the Mini Code repository. Remove `GLOBAL_AGENTS.md` and `AGENTS.md`.

- Show edited copies as "up to date" (version based). An update asks before it replaces an edited page file.

- Add screenshots of the jelk page to the README (sample data).
- Remove artifact links from `docs/live-tests.md`.
- Add the jelk page (`artifact/index.html`). The skill writes `jelk/state` into its database on each command.
- Redesign the jelk page: light layout, icons for page, skill and automation, GitHub links, installed copies in a fold-out list.
- Change the skill for the demo: `/jelk` updates the jelk page, self-update through the package `jelk`, skill detection by digest.
- Add the jelk skill 0.1.0 (`skill/jelk/SKILL.md`): search, info, install, list, update, update-self.
- Apply the clean-review findings: argument validation, wrapper command file, `--registry` ancestor check, own artifacts only.
- Add the live test record (`docs/live-tests.md`).
- Record the demo store test in `docs/live-tests.md`.
- Add the repository files (README, CLAUDE, NOTICE, CHANGELOG).
