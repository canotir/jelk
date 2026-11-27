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
