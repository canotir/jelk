# Live tests

> This content was generated with AI support (Claude, Anthropic) and subsequently checked and, where necessary, revised by a human. Examine it before use.

Date: 2026-11-27 (UTC). Surface: claude.ai cloud session (Claude Code based), owner account.
The package and the registry were local git repositories (client option `--test-allow-local`).
The artifact tools were real.

## M1 platform tests

| # | Test | Result |
|---|---|---|
| 1 | `publish_files` with `label` `jelk:jelk-test@0.0.1`; then `get_artifact` and `read_artifact` | The label is not returned. |
| 2 | `list_artifacts` with `query: "jelk:jelk-test@0.0.1"` | The artifact is found. The label is a search hint. |
| 3 | `list_files` after `publish_files` | Returns `sha256` of `index.html`. It equals the local SHA-256. |
| 4 | `edit_version` with a one-word change; then `list_files` | `sha256` changes. A local edit is detectable. |
| 5 | `publish_files` with `title` different from `<title>` | `<title>` stays unchanged. |
| 6 | Synced skills | `~/.claude/skills/synced/<id>/<name>/SKILL.md` is readable. |
| 7 | Page sandbox (pages guide) | `fetch`, `XMLHttpRequest` and `WebSocket` to other hosts are blocked by the content security policy. Scripts load from a fixed CDN list. |

## M4 install and update

| # | Step | Result |
|---|---|---|
| 1 | `jelk_client.py` without `--test-allow-local` on a local repository | Refused: `transport 'file' not allowed`. |
| 2 | `fetch hello-page@0.1.0`, `rehash` | OK, 5 files. |
| 3 | `publish_files` from `verified/` with label `jelk:hello-page@0.1.0` | OK. `list_files` `sha256` = entry hash. |
| 4 | `identify` with the live hash | `hello-page@0.1.0`. With another hash: no match. |
| 5 | Revoke 0.1.0; `identify` and `resolve` | `identify` reports the revocation. `resolve` refuses: "the newest version 0.1.0 is revoked". |
| 6 | Release 0.1.1; `resolve`; `fetch` | Newest = 0.1.1. |
| 7 | `publish_files` to the same slug, `mode: replace`, no `title` | OK. `list_files` `sha256` = 0.1.1 entry hash. Title kept. |

## Not tested yet

- The skill part with `propose_skills` and the read-back of the saved text.
- A registry clone of the private `canotir/jelk-repo` from a chat of another account.
- `fetch-client` against the real `canotir/jelk` (no release yet).
- Capabilities and `read_declaration` with a page that declares `db`.

Test artifacts (owner may delete): "jelk test page", "hello-page (jelk test)".

## Demo store test (2026-11-27, UTC)

Registry: local copy of `jelk-repo`; package `jelk` from the local commit (test mode). Artifact tools: real.

| # | Step | Result |
|---|---|---|
| 1 | `fetch jelk@0.1.0`, `publish_files` with label `jelk:jelk@0.1.0`, `declare_capabilities` (`db`) | OK. `list_files` `sha256` = entry hash. |
| 2 | Detection of the owner's pages: `list_files` and, without a hash match, the first 8 lines (meta tag) | "Mini Code Editor" = `mini-code@0.6.0` unchanged. Five renamed Mini Code copies: locally modified. "mini-spice demo" (`mini-spice@0.2.0`): not in registry. |
| 3 | Skill detection by digest in `~/.claude/skills` | The saved `/mini-code` skill = `mini-code@0.6.0` unchanged, although its bytes differ from the source (quotes, last newline). |
| 4 | `store-state`, then `db_write` `set` `jelk/state` | Version 1 written (3.5 KB). |
| 5 | Render with a database mock (Chrome, Playwright): 1200 px light, 1200 px dark, 380 px | No script errors, no network requests, no horizontal scroll. Without a database: "No data connection" after 10 s. |
| 6 | Update: republish to the same slug, `mode: replace` | New hash = entry hash. The database document and the `db` declaration stay. |

Store test page: "jelk store".
