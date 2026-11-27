# jelk – package manager skill for Claude

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

## Purpose

jelk installs, lists, updates and removes packages in a claude.ai chat.
A package can contain an artifact (a page), a skill, automations (scheduled task templates), or a bundle of these parts.
The registry is the repository `canotir/jelk-repo`. It pins each package version by tag, commit and file hashes.

Status: private. Only the owner and invited contacts use it.

## Setup

1. Get read access to `canotir/jelk` and `canotir/jelk-repo` from the owner.
2. Connect GitHub to claude.ai.
3. Add the skill: open `skill/jelk/SKILL.md` and save it as a skill named `jelk` in claude.ai.
4. Run `/jelk`. jelk installs the jelk page from the package `jelk`.

## Screenshots

Screenshots of the jelk page, made with Chrome and sample data (not real artifacts). AI-generated page code.

| Installed (light) | Updates (dark) | Phone |
|---|---|---|
| ![Installed view of the jelk page, light theme, sample data](docs/images/jelk-installed-light.png) | ![Updates view of the jelk page, dark theme, sample data](docs/images/jelk-updates-dark.png) | ![Available view of the jelk page on a phone, sample data](docs/images/jelk-phone.png) |

## Use

| Command | Action |
|---|---|
| `/jelk` | Update the jelk page: installed packages, versions, updates and available packages. |
| `/jelk search <words>` | Search names and descriptions. |
| `/jelk info <name>` | Show versions, kinds, capabilities, flags and revocations. |
| `/jelk install <name>[@<version>]` | Install the parts that you approve. |
| `/jelk list` | Show installed packages. This command changes nothing. |
| `/jelk update [<name>]` | Update the copies that you select. `/jelk update jelk` updates jelk. |

The chat needs a shell, git access to GitHub, and the artifact and skill tools.

## Tests

The registry repository holds the tests (`python3 -m unittest discover -s tests -v`).
The live tests of the skill are in `docs/live-tests.md`.

## License

MIT. See `LICENSE`. External resources: see `NOTICE.md`.

## AI disclosure

Claude (Anthropic) wrote the first version of the skill and the documentation.
The owner examines all AI output before use. Commits with AI support carry the trailer `Assisted-by: Claude (Anthropic)`.
