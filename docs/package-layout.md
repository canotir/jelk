# jelk package layout

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

Version: 2 (jelk 0.2). This file is the reference for the four repositories `jelk`, `mini-code-editor`, `mini-spice-editor` and `mini-ui-designer`. Keep the four repositories in agreement with it.

## 1 Package

A jelk package is one Claude skill. The skill can contain a page (a single-file HTML artifact). The skill publishes the page and updates it. No registry and no package manager are necessary.

## 2 Repository layout

```
skill/<name>/SKILL.md                the skill; the installer zips exactly this folder
skill/<name>/assets/index.html       the page
skill/<name>/references/             documents for Claude (integration.md, data-notes.md)
skill/<name>/scripts/page_check.py   the shared page script (section 5), the same file in each package
skill/<name>/scripts/                other scripts of the package, if any
README.md  CHANGELOG.md  CLAUDE.md  LICENSE  NOTICE.md
docs/                                documents for people (specification, images, live tests)
tests/                               tests, if any
```

Do not put files into `skill/<name>/` that the skill does not use. The user installs the full folder.

## 3 Version tag

Each package has one version tag: `<name>@<version>`, for example `mini-code@0.8.0`.

| Location | Form |
|---|---|
| Page | `<meta name="jelk-package" content="<name>@<version>">` in the first 15 lines |
| Skill | Line `Jelk-package: <name>@<version>` directly below the top heading of `SKILL.md` |

The two values are always equal. On a development branch, the version has the suffix `-dev` (for example `0.8.0-dev`). A version with a suffix is older than the same version without a suffix.

## 4 Skill

### 4.1 Frontmatter

- `name`: the package name.
- `description`: at most 200 characters (limit of claude.ai). Name the commands.

### 4.2 Sections of SKILL.md

| Section | Content |
|---|---|
| `# <name>` | Tag line, two or three lines of introduction, source and license |
| `## Commands` | Table: command, action, section |
| `## 1 Rules` | Requirements and rules |
| `## 2 Shared procedures` | 2.1 Files of this skill, 2.2 Find the pages, 2.3 Let the user select a page, then package-specific procedures |
| `## 3 new` | Publish a new page from `assets/` |
| `## 4 open` | Continue the work in one page |
| `## 5 list` | Show the pages. Change nothing |
| `## 6 update` | Update pages from `assets/` |
| `## 7` and later | Package-specific commands |

Use the same wording for the same step in each skill. Copy the text of sections 2.1, 2.3 and 6 from the mini-code skill, and change only the names. The jelk skill has other commands (`/jelk`, `list`, `update`) and keeps the sections 1, 2.1 and the update steps in the same form.

### 4.3 Update rules

1. The skill publishes only its own `assets/index.html`, without changes.
2. Update only pages that are older than the skill. Never update a page to an older version.
3. Before each update, show the old and the new version. Tell the user that the page file is replaced and that the data in the page database stays. Tell the user that own changes to the page file are lost. Ask: "Update" or "Skip".
4. A shared page (`read` is not `owner`): name the audience and ask a second time. Pass `shared_live`. For a public page, also pass `artifact_title`.
5. After each publish, compare the page on the server with the file in `assets/` (`page_check.py` with `--server-sha256` and `--title-file`). This is the edit check: it shows that the page equals the released file. The server writes the artifact title into `<title>` when a publish sets a title. The script allows for this.
6. The publish tool makes Claude read the full page file. For a page above 100 KB, update one page in each chat.

## 5 Page script `page_check.py`

Python 3 standard library only. The same file in each package. It finds `../assets/index.html` next to its own folder.

```
python3 scripts/page_check.py [--server-sha256 HEX] [--title-file FILE] [--copy-to DIR]
```

It prints one JSON object: `package`, `version`, `sha256`, `bytes`, and

- `file`: `same` or `different` (with `--server-sha256`),
- `title_sha256` and `title_unsure` (with `--title-file`): the hash of the page after the server writes the artifact title into `<title>`. `file` is `same` if the server hash equals `sha256` or `title_sha256`. `title_unsure` is true if the title has `&`, `<`, `>`, `"`, `'` or spaces at its ends: the server rules for them are not known,
- `copy`: the absolute path of the copy (with `--copy-to`). The publish tool can refuse files outside the work folder, so publish this copy.

## 6 jelk inventory

The jelk skill finds pages and skills by their tag (section 3). It writes the document `jelk/state` (schema 2) into the database of the jelk page. The jelk page shows each package with its skill version and its pages. It shows no updates.

## 7 Installer prompt

Each README has this prompt in the section "Install or update". Change only `<name>` and `<repo>`.

```text
Install or update the Claude skill <name> from https://github.com/canotir/<repo>.
1. Find the newest release tag vX.Y.Z (no suffix) with git ls-remote. Clone this tag into a new, empty folder. Do not use a branch.
2. Check that skill/<name>/SKILL.md exists and has the line "Jelk-package: <name>@X.Y.Z" with the version of the tag. If not, tell me and stop.
3. Make the file <name>.skill: a ZIP file of the folder skill/<name>, with the folder <name>/ at the top level.
4. Send me the file. Tell me the version and the files in it.
```

Then the user saves the skill from the file card, or uploads the file in Customize > Skills. If the upload refuses the extension `.skill`, the user renames the file to `<name>.zip`. Then `/<name> update` updates the pages.

## 8 README sections

All four READMEs use these sections in this order. Leave out a section only if it does not apply.

1. `# <title>`: one line about the package, status line, screenshots (optional)
   `## Safety` (only if the package has a safety risk): directly after the title section, so that the user reads it first
2. `## Install or update`: the installer prompt (section 7) and the steps after it
3. `## Skill commands`: table of the commands
4. `## Use`
5. Package-specific sections
6. `## Limits`
7. `## Tests`
8. `## Disclaimer` (optional)
9. `## License`
10. `## AI disclosure`
