# Live tests

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

These are the live tests of jelk 0.1 (registry version). jelk 0.2 uses no registry. Sections 1 and 3 still describe the platform and the jelk page.

All tests: 2026-11-27 (UTC), claude.ai cloud session (Claude Code based), owner account. The artifact tools were real.
Sections 1 to 3 used local git repositories for the package and the registry (client option `--test-allow-local`). Section 4 used GitHub.


## 0 jelk 0.2 (2026-12-05, UTC)

claude.ai cloud session (Claude Code based), owner account, real artifact tools. One new test page "jelk 0.2 test (delete me)".

| # | Test | Result |
|---|---|---|
| 1 | `publish_files` of `assets/index.html` with a `title` that differs from `<title>`; then `list_files` | The `sha256` differs from the local file. The server wrote the artifact title into `<title>` (21 more bytes). This changed since 0.1 (section 1, test 5). `page_check.py --title-file` gives the same hash as the server: `file` = `same`. |
| 2 | Republish to the same slug, `mode: "replace"`, without `title` | `<title>` stays as in the file. The `sha256` equals the local file. The `db` declaration and the document `jelk/state` stay. |
| 3 | `page_check.py` against the jelk 0.1 page | `file` = `different`, `page` = `older`. |
| 4 | Find the packages (2.2): `list_artifacts`, 17 own untyped pages, first 15 lines of each | 9 pages with a tag (jelk 2, mini-code 2, mini-spice 2, mini-ui 3), 8 without. No page text addressed Claude. |
| 5 | `inventory.py` with the installed skills of the session | Skill versions jelk 0.1.0, mini-code 0.7.0, mini-spice 0.1.0, mini-ui 0.1.0 (the installed 0.1 skills). Nothing skipped. |
| 6 | `db_write` of the document (about 2.9 KB), `db_get` | The data equals the script output. |
| 7 | Second run with `--previous` and no tags | `unread` is empty. The packages are the same. No page read was necessary. |
| 8 | Page render with a mock database (Chrome, Playwright): 960 px light, 380 px dark, no database | No script errors, no network requests from the page, no horizontal scroll, database text shown as text, a `javascript:` URL is not a link. Without a database: "No data connection" after 10 s. |

Not tested live: `/jelk update` of a real older jelk page, the skill commands from a saved `.skill` package, the mini-* commands `new` and `update`.

## 1 Platform facts

| # | Test | Result |
|---|---|---|
| 1 | `publish_files` with a `label`; then `get_artifact` and `read_artifact` | The label is not returned. |
| 2 | `list_artifacts` with the label as `query` | Found directly after the publish. Not found after `declare_capabilities`: the label belongs to one artifact version. jelk does not use the label to find pages. |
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

## 5 Rehearsal (2026-11-28, UTC, registry branch `dev`)

A full run as a new chat would do it: the README installer, then `SKILL.md` step by step. Only change: `git clone -b dev`.

| # | Step | Result |
|---|---|---|
| 1 | Installer steps 1 to 3: work folder, clone, `fetch jelk`, `rehash` | OK. 5 files verified. |
| 2 | Installer step 5: skill card (`propose_skills`), owner saves | OK. The saved skill has the normalized digest of the verified file: `jelk@0.1.0`, `unchanged`. |
| 3 | Installer steps 6 to 8: `publish_files`, `read_declaration`, `declare_capabilities` (owner read), `list_files` | OK. The hash equals the entry. |
| 4 | Read-back of the saved skill directly after the save | The synced folder did not have the skill yet. It had it a short time later (F3). |
| 5 | `/jelk` with the saved skill: 2.1, 2.2 `self` | OK, `current`. |
| 6 | 5.1: `list_artifacts`, 19 own untyped pages, `list_files` each | 12 pages give hashes, 7 older pages give none. |
| 7 | 5.1.3 `identify`; 5.1.4 `read_artifact` (15 lines) for 17 pages | 2 hash matches; meta tags on 8 more pages; 2 test pages with unknown names are not listed. No page text addressed Claude. |
| 8 | 5.2 `artifacts.json` with the file tool, `page-state` | OK, nothing skipped. jelk: 2 pages and the skill; mini-code: 6 pages and the skill; mini-spice: 1 page. |
| 9 | 5.3 `db_write` to both jelk pages (new and `ifVersion` 3) | OK. Claude copies about 3.8 KB of JSON into each write; nothing checks the copy (F2). |
| 10 | `/jelk install mini-code`: `resolve`, `fetch`, summary, approval question | OK. |
| 11 | Page part: publish | Stopped. The publish tool needs a full read of 170 KB first (F6). |
| 12 | Skill part | Skipped: `/mini-code` 0.6.0 is already installed and unchanged (F5). |

Findings and changes:

| # | Finding | Change |
|---|---|---|
| F1 | The installer showed the skill text twice (chat and card). | Installer step 4 shows only the flags; the card shows the text. |
| F2 | The page state is copied by Claude into `db_write`, without a check. | Known limit (README). Plan for 0.2: a digest that the page checks. |
| F3 | The synced skills folder lags after a save. | Skill 4.2.5: check again on the next command. |
| F4 | Two to three tool calls for each page of the account on each command. | Known limit (README). |
| F5 | An installed, unchanged skill part was offered again. | Skill 4.3: "already installed", no skill part. |
| F6 | Large pages cost much chat context on publish. | Skill 4.1.1: warn above 100 KB and ask. Known limit (README). |

## 6 Scan cache (2026-11-28, UTC)

| # | Step | Result |
|---|---|---|
| 1 | `page-state` with the artifact versions of all 19 pages | `scan` list with slug, artifact version, hashes and tag of each page. Document about 5.4 KB (before: 3.8 KB, but written to two pages). After the cache review, pages without a package also keep their hashes, so that a later registry change still finds them. |
| 2 | `db_write` of the document to the jelk page | OK. The artifact version of the jelk page does not change by a database write. |
| 3 | Next command: `list_artifacts`, `db_get` on the page titled "jelk", compare versions | 18 of 19 pages unchanged: no other tool calls. 1 changed page: one `list_files`. Before: 19 `list_files` and 17 `read_artifact`. |
| 4 | Render the compact document (Chrome) | No script errors. Missing `false` values show correctly. |

## 7 Not tested yet

- The skill and the installer against `main` (after the merge).
- `/jelk install` of a page up to the publish, and of a skill that is not installed yet.
- `/jelk update` of an `edited` copy (the question: update, publish as a new page, or skip).
- A chat of another account (access to the private repositories).
- A chat without the synced skills folder (skills then show as not detected).

Test artifacts that the owner may delete: "jelk test page", "hello-page (jelk test)". The test copy of the jelk page has the title "jelk".
