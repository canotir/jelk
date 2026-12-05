# jelk – inventory of your jelk packages for Claude

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

jelk shows the jelk packages that you installed in claude.ai: the version of each skill and of each page. A jelk package is one Claude skill that can contain a page (an artifact). Each package installs and updates itself with the one-prompt installer of its README.

Status: version 0.2.0-dev. The package layout is in [docs/package-layout.md](docs/package-layout.md).

| Package | Repository |
|---|---|
| mini-code (Mini Code, a code editor) | [canotir/mini-code-editor](https://github.com/canotir/mini-code-editor) |
| mini-spice (a schematic editor with SPICE netlists) | [canotir/mini-spice-editor](https://github.com/canotir/mini-spice-editor) |
| mini-ui (Mini UI Designer, a UI designer) | [canotir/mini-ui-designer](https://github.com/canotir/mini-ui-designer) |

## Install or update

Send this prompt to Claude in a chat on claude.ai. The chat must have a shell that can reach GitHub. Use the same prompt for an update of the skill.

```text
Install or update the Claude skill jelk from https://github.com/canotir/jelk.
1. Find the newest release tag vX.Y.Z (no suffix) with git ls-remote. Clone this tag into a new, empty folder. Do not use a branch.
2. Check that skill/jelk/SKILL.md exists and has the line "Jelk-package: jelk@X.Y.Z" with the version of the tag. If not, tell me and stop.
3. Make the file jelk.skill: a ZIP file of the folder skill/jelk, with the folder jelk/ at the top level.
4. Send me the file. Tell me the version and the files in it.
```

Then do these steps:

1. Save the skill from the file card. If the card cannot save skills, download the file and upload it in **Customize > Skills**. If the upload refuses the extension `.skill`, rename the file to `jelk.zip`.
2. Type `/jelk`. jelk publishes the jelk page if it is missing, fills it with your packages and gives you its link.

Read `CHANGELOG.md` before an update. A prompt cannot save a skill for you. You always save it yourself.

> [!NOTE]
> jelk 0.1 was a package manager with a registry (`canotir/jelk-repo`). jelk 0.2 only shows your packages. Install it with the prompt above, then type `/jelk update` to update your jelk page. The packages install and update themselves: see the README of each package.

## Skill commands

The skill folder is `skill/jelk/`. It contains the skill (`SKILL.md`), the jelk page (`assets/index.html`), the inventory script (`scripts/inventory.py`) and the page script (`scripts/page_check.py`).

| Command | Function |
|---|---|
| `/jelk` | Find your packages, write them to the jelk page and give its link. Publish the jelk page if it is missing |
| `/jelk list` | Show your packages as a table in the chat. Also write them to the jelk page |
| `/jelk update` | Update the jelk page to the version of the skill. Asks first |

## Use

jelk finds a package by its version tag `<name>@<version>`: a meta tag in the first 15 lines of a page, and the line `Jelk-package:` in a skill. It shows no updates. To update a package, use the installer prompt of its README, then `/<name> update`.

The first `/jelk` reads the first 15 lines of each of your pages. jelk keeps the result of each page with its artifact version in the jelk page. Later commands read only new or changed pages.

## Screenshots

Screenshots of the jelk page, made with Chrome and sample data (not real artifacts). AI-generated page code.

| Light | Phone (dark) |
|---|---|
| ![The jelk page in the light theme: four packages with their skill versions and pages, sample data](docs/images/jelk-light.png) | ![The jelk page on a phone in the dark theme, sample data](docs/images/jelk-phone-dark.png) |

## Limits

- jelk needs a chat with a shell, Python 3 and the artifact tools.
- Skill versions: jelk reads the installed skills in `/mnt/skills/user` (claude.ai chat) or in the synced skills folder (Claude Code based chats). If a chat has neither, the jelk page shows "no skill" for each package. A saved skill can appear in the synced folder only after a delay.
- The publish tool makes Claude read the page file in full before it publishes (jelk page: about 11 KB).
- Claude copies the state from the script output into the database write. No check compares the written data with the script output.

## Tests

No automated tests are in this repository. The live tests are in `docs/live-tests.md` (section 0: jelk 0.2). The page render test of section 0 used a temporary script that is not in the repository. The package checks of mini-spice and mini-ui run `scripts/page_check.py`.

## License

MIT. See `LICENSE`. External resources: see `NOTICE.md`.

## AI disclosure

This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human.

- Claude (Anthropic) wrote the skill, the page, the scripts and the documentation.
- The owner examines all AI output before use. Commits with AI support carry the trailer `Assisted-by: Claude (Anthropic)`.
- The screenshots show sample data. They are not edited.
