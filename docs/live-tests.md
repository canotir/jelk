# Live tests

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

All tests: 2026-11-27 (UTC), claude.ai cloud session (Claude Code based), owner account. The artifact tools were real.
Sections 1 to 3 used local git repositories for the package and the registry (client option `--test-allow-local`). Section 4 used GitHub.

## 1 Platform facts

| # | Test | Result |
|---|---|---|
| 1 | `publish_files` with a `label`; then `get_artifact` and `read_artifact` | The label is not returned. |
| 2 | `list_artifacts` with the label as `query` | The artifact is found. The label is only a search hint. |
| 3 | `list_files` after `publish_files` | Returns the `sha256` of each file. It equals the local SHA-256. |
| 4 | `edit_version` with a one-word change; then `list_files` | The `sha256` changes. |
| 5 | `publish_files` with a `title` that differs from `<title>` | `<title>` stays unchanged. |
| 6 | Synced skills | `~/.claude/skills/synced/<id>/<name>/SKILL.md` is readable. |
| 7 | A saved skill compared with its source file | The bytes differ (quotes around frontmatter values, last newline). The normalized digest is the same. |
| 8 | Page sandbox (pages guide) | `fetch`, `XMLHttpRequest` and `WebSocket` to other hosts are blocked. |

## 2 Install and update of a test package

| # | Step | Result |
|---|---|---|
| 1 | Client without `--test-allow-local` on a local repository | Refused: `transport 'file' not allowed`. |
| 2 | `fetch`, `rehash` | OK. |
| 3 | `publish_files` from `verified/` | OK. The `list_files` `sha256` equals the entry hash. |
| 4 | `identify` with the live hash; with another hash | The package version; no match. |
| 5 | Revoke the newest version; `identify` and `resolve` | `identify` reports the revocation. `resolve` refuses and does not use an older version. |
| 6 | New version; `publish_files` to the same slug, `mode: replace`, no `title` | The new hash equals the new entry. The title stays. |

## 3 jelk page

| # | Step | Result |
|---|---|---|
| 1 | `fetch jelk`, `publish_files`, `declare_capabilities` (`db`) | OK. The `list_files` `sha256` equals the entry hash. |
| 2 | Page detection on the owner's account | One Mini Code copy `unchanged`. Five renamed Mini Code copies `edited` (shown as "up to date"). One Mini Spice copy with a version that the registry does not have: `not in registry`. |
| 3 | Skill detection by digest | The saved `/mini-code` skill: `mini-code@0.6.0`, `unchanged`. |
| 4 | `page-state`, then `db_write` `set` `jelk/state` | Written (about 3.5 KB). The page shows the data. |
| 5 | Render with a database mock (Chrome, Playwright): 960 px and 1200 px light and dark, 380 px and 390 px | No script errors, no network requests from the page, no horizontal scroll. Without a database: "No data connection" after 10 s. |
| 6 | Update of the page: republish to the same slug, `mode: replace` | The new hash equals the entry. The database document and the `db` declaration stay. |

## 4 From GitHub (branch `dev`)

| # | Step | Result |
|---|---|---|
| 1 | Clone `canotir/jelk-repo` (`dev`); `fetch` `jelk`, `mini-code`, `mini-spice` without `--test-allow-local` | All three verified. `mini-spice` is a private repository. |
| 2 | Installer prompt steps 1 to 3 in a new, empty folder (earlier prompt version, jelk still registry-side) | The verified skill file is at `skill/SKILL.md`. |
| 3 | `self --skill-version 0.1.0` | `current`. |

## 5 Not tested yet

- The installer prompt steps 4 to 7: save the skill from the card, publish the page from the prompt.
- A complete `/jelk` command by the skill itself (clone from `main`, page state, database write).
- `/jelk install` of a page and of a skill (update of an existing skill), and a second copy.
- `/jelk update` of an `edited` copy (the question: update, publish as a new page, or skip).
- A chat of another account (access to the private repositories).
- A chat without the synced skills folder (skills then show as not detected).

Test artifacts that the owner may delete: "jelk test page", "hello-page (jelk test)". The test copy of the jelk page has the title "jelk".
