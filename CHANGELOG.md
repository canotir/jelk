# Changelog

All dates are ISO 8601 (UTC). Newest version at the top.

## 1.0.0 – 2026-12-05

The version goes to 1.0.0 for all four jelk packages at the same time (owner decision 2026-12-05). The new package layout is the first stable layout.

jelk is no longer a package manager. It only shows the installed jelk packages (owner decision 2026-12-05). Reason: Claude skills can now contain files, so each package can contain its page and install and update itself.

### Changed
- New layout (jelk package layout 2): the skill folder `skill/jelk/` contains the skill, the jelk page (`assets/index.html`) and the scripts. Moved from `skill/SKILL.md` and `artifact/index.html`.
- Commands: `/jelk` (find the packages and write them to the jelk page), `/jelk list` (table in the chat), `/jelk update` (update the jelk page).
- The jelk page shows each package with its skill version and its pages. The document `jelk/state` has schema 2. The page has no tabs, no update state and no install commands.
- README: the new section "Install or update" has a one-prompt installer without the registry.

### Added
- `docs/package-layout.md`: the package layout for all jelk packages.
- `scripts/inventory.py`: builds the document `jelk/state` from the artifact list and the installed skills.
- `scripts/page_check.py`: the shared page script of all jelk packages.

### Removed
- `jelk.json`, the registry (`canotir/jelk-repo`) and the client tools.
- The commands `search`, `info`, `install`, and `update <name>`. The packages install and update themselves.
- The skill line `Skill version`.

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
