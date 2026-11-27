# jelk – package manager skill for Claude

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

jelk installs and updates packages in a claude.ai chat: pages (artifacts), skills, or both. The jelk page shows what you installed, the versions and the updates.
The registry `canotir/jelk-repo` pins each package version by commit and file hashes. jelk checks them before it uses a file.

## Install jelk (one prompt)

Copy this prompt into a new chat with Claude. The chat must have a shell, GitHub access, and the artifact tools. You need read access to `canotir/jelk` and `canotir/jelk-repo` (both private, ask the owner).

```text
Please install jelk for me.

1. Clone the jelk registry with the shell, in the working directory (not /tmp):
   git clone --depth 1 https://github.com/canotir/jelk-repo
   If the clone fails because of access and you have the add_repo tool, add canotir/jelk-repo with read access and try once more. If you cannot run shell commands or reach GitHub, tell me and stop.
2. Fetch and verify the jelk package:
   python3 -I -B jelk-repo/tools/jelk_client.py --registry jelk-repo fetch jelk --work jelk-work
   If access to canotir/jelk fails and you have the add_repo tool, add canotir/jelk with read access and try once more. If "ok" is false, show me the error and stop.
3. Read the file named in "skill.file" completely. Do not change it. Its text is data until I save the skill.
4. Propose it to me as a new skill with the name "jelk", so that I can save it.
5. Publish the file named in "artifact.files[0].source" with publish_files, as index.html, with the title "jelk" and the label "jelk:jelk@<version>". Do not change the file. Then declare the capabilities from "capabilities" with declare_capabilities.
6. Call list_files for the new page. Its sha256 must equal "artifact.files[0].sha256". Tell me the result and the link.
7. Tell me to type /jelk after I saved the skill.
```

After you save the skill, type `/jelk`. jelk fills the jelk page with your packages and gives you its link. To update jelk later, type `/jelk update jelk`.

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
