#!/usr/bin/env python3
"""Inventory script of the jelk skill (jelk package layout 2, section 6).

Builds the document jelk/state (schema 2) for the jelk page from a list of artifacts and from the
installed skills. Python 3 standard library only. It reads no network and writes only to stdout.

Use:
  python3 inventory.py --artifacts FILE [--previous FILE] [--skills-root DIR ...] --now-utc TIME

FILE (--artifacts), written by Claude:
  {"artifacts": [{"slug": "...", "version": "...", "title": "...", "url": "...", "tag": "<name>@<version>" or null}]}
  "version" is the artifact version from the artifact list. "tag": null if the page has no tag.
  Leave out the key "tag" if the page was not read.
FILE (--previous): the previous jelk/state document (schema 2), or the database result that holds it.
  For an artifact with the same slug and the same artifact version, the tag of the previous scan is used.

Output: {"document": {...}, "unread": [slugs], "skipped": [{"slug": ..., "reason": ...}]}
  "unread": artifacts without the key "tag" and without a previous scan entry. Read their first 15 lines,
  add the tag, and run the script again.
"""
import argparse
import datetime
import glob
import json
import os
import re
import sys

SCHEMA = 2
TAG_RE = re.compile(r'^([a-z][a-z0-9-]{1,39})@((0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z.-]{1,40})?)$')
SLUG_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
URL_PREFIX = 'https://claude.ai/'
SKILL_LINE_RE = re.compile(r'^Jelk-package: (\S+)$')
SKILL_HEAD_LINES = 30          # the tag line is directly below the top heading of SKILL.md
TITLE_MAX_CHARS = 200
# Places where a chat can read the installed skills. claude.ai chat: /mnt/skills/user.
# Claude Code based chats: the synced copy of the account skills.
DEFAULT_SKILL_ROOTS = ['/mnt/skills/user', os.path.expanduser('~/.claude/skills/synced/*'),
                       os.path.expanduser('~/.claude/skills')]


def text(value, limit):
    return value[:limit] if isinstance(value, str) else ''


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def previous_scan(path):
    if not path:
        return {}
    data = load_json(path)
    if isinstance(data, dict) and isinstance(data.get('data'), dict):
        data = data['data']   # a db_get result
    if not isinstance(data, dict) or data.get('schema') != SCHEMA:
        return {}
    scan = {}
    entries = data.get('scan')
    for e in entries if isinstance(entries, list) else []:
        if isinstance(e, dict) and isinstance(e.get('slug'), str) and isinstance(e.get('v'), str):
            tag = e.get('tag')
            scan[(e['slug'], e['v'])] = tag if isinstance(tag, str) and TAG_RE.match(tag) else None
    return scan


def installed_skills(roots):
    """Return {package name: version} from the Jelk-package line of each installed skill."""
    found = {}
    for pattern in roots:
        for root in sorted(glob.glob(pattern)):
            if not os.path.isdir(root):
                continue
            for name in sorted(os.listdir(root)):
                path = os.path.join(root, name, 'SKILL.md')
                if not re.match(r'^[a-z][a-z0-9-]{1,39}$', name) or not os.path.isfile(path):
                    continue
                with open(path, encoding='utf-8', errors='replace') as f:
                    head = [next(f, '') for _ in range(SKILL_HEAD_LINES)]
                for line in head:
                    m = SKILL_LINE_RE.match(line.strip())
                    t = TAG_RE.match(m.group(1)) if m else None
                    if t and t.group(1) == name and name not in found:
                        found[name] = t.group(2)
                        break
    return found


def main():
    ap = argparse.ArgumentParser(description='Build the jelk/state document.')
    ap.add_argument('--artifacts', required=True)
    ap.add_argument('--previous')
    ap.add_argument('--skills-root', action='append')
    ap.add_argument('--now-utc', required=True)
    args = ap.parse_args()

    try:
        datetime.datetime.strptime(args.now_utc, '%Y-%m-%dT%H:%M:%SZ')
    except ValueError:
        print(json.dumps({'error': '--now-utc must be a valid time YYYY-MM-DDTHH:MM:SSZ'}))
        return 1
    try:
        items = load_json(args.artifacts).get('artifacts')
        prev = previous_scan(args.previous)
    except (OSError, ValueError, AttributeError) as e:
        print(json.dumps({'error': 'cannot read the input: %s' % e}))
        return 1
    if not isinstance(items, list):
        print(json.dumps({'error': 'the key "artifacts" must be a list'}))
        return 1

    packages, scan, unread, skipped = {}, [], [], []
    for a in items:
        slug = a.get('slug') if isinstance(a, dict) else None
        if not isinstance(slug, str) or not SLUG_RE.match(slug):
            skipped.append({'slug': text(slug, 60), 'reason': 'bad slug'})
            continue
        v = a.get('version')
        if not isinstance(v, str) or not v or len(v) > 80:
            skipped.append({'slug': slug, 'reason': 'bad artifact version'})
            continue
        if 'tag' in a:
            tag = a['tag']
        elif (slug, v) in prev:
            tag = prev[(slug, v)]
        else:
            unread.append(slug)
            continue
        m = TAG_RE.match(tag) if isinstance(tag, str) else None
        if tag is not None and not m:
            skipped.append({'slug': slug, 'reason': 'bad tag'})
            continue
        scan.append({'slug': slug, 'v': v, 'tag': tag})
        if m:
            url = text(a.get('url'), 300)
            page = {'title': text(a.get('title'), TITLE_MAX_CHARS), 'url': url if url.startswith(URL_PREFIX) else '',
                    'version': m.group(2)}
            packages.setdefault(m.group(1), {'pages': [], 'skill': None})['pages'].append(page)

    for name, version in installed_skills(args.skills_root or DEFAULT_SKILL_ROOTS).items():
        packages.setdefault(name, {'pages': [], 'skill': None})['skill'] = version

    document = {
        'schema': SCHEMA,
        'updatedUtc': args.now_utc,
        'packages': [{'name': n, 'skill': p['skill'], 'pages': sorted(p['pages'], key=lambda x: x['title'].lower())}
                     for n, p in sorted(packages.items())],
        'scan': scan,
    }
    print(json.dumps({'document': document, 'unread': unread, 'skipped': skipped}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
