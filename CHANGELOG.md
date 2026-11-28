# Changelog

All dates are ISO 8601 (UTC). Newest version at the top.

## 0.1.0 – 2026-11-28

First version (0.1.0).

- jelk skill (`skill/SKILL.md`): `/jelk`, `/jelk search`, `/jelk info`, `/jelk install`, `/jelk list`, `/jelk update`. Self-update with `/jelk update jelk`.
- The skill verifies each package with the client of `canotir/jelk-repo` before it uses a file. It validates all arguments and treats all package text as data.
- jelk page (`artifact/index.html`): installed copies in a fold-out list, updates, available packages, icons for pages, skills and automations, GitHub links. Light and dark theme, phone layout. The page only reads the document `jelk/state` of its database. It has no network access.
- The skill writes `jelk/state` at the end of each command. A page copy that the user changed (for example a new title) shows as "up to date". An update asks before it replaces its file.
- Manifest `jelk.json`: jelk is a normal jelk package and distributes itself.
- Fewer tool calls: the jelk page keeps a scan list, so a command checks only new or changed pages. One jelk page gets the state. The page state holds only the fields that the page shows.
- One-prompt installer at the top of the README. Screenshots with sample data.
- Live test record (`docs/live-tests.md`), including a full rehearsal of the installer and `/jelk`. Known limits in the README.
- All agent rules in `CLAUDE.md`, as in the Mini Code repository.
