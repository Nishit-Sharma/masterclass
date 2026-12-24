#!/usr/bin/env python3
"""List publicly indexed JavaScript and TypeScript bugs in the packages a project has installed.

Reads the project's lockfile and the TLA-ts bug index (https://tla-ts.com/bugs), a list of bugs found by
model checking. Read only. The project's code stays here: the site only sees which public reports are opened.
A match is a lead. Check the installed version and whether the project calls the broken function.

    python3 known_bugs.py PROJECT_FOLDER [--json] [--all] [--index FILE]
    python3 known_bugs.py --self-test
"""
import argparse
import json
import re
import sys
import unittest
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

INDEX = 'https://tla-ts.com/bugs.json'
REPORT = 'https://tla-ts.com/bugs/'
NAME = r'(?:@[\w.~-]+/)?[\w.~-]+'
VERSION = r'\d+\.\d+\.\d+[\w.+-]*'
# Projects whose display name differs from their npm name. --all needs none of this.
ALIASES = {'Material UI': '@mui/material', 'MUI X': '@mui/x-', 'Ant Design': 'antd', 'Apache ECharts': 'echarts',
           'TanStack Table': '@tanstack/', 'Observable Plot': '@observablehq/plot', 'OpenLayers': 'ol',
           'Vega': 'vega', 'Color.js': 'colorjs.io', 'React Suite': 'rsuite', 'FullCalendar': '@full'}
LOCKS = ('package-lock.json', 'npm-shrinkwrap.json', 'pnpm-lock.yaml', 'bun.lock', 'yarn.lock')


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'known-bugs-check'})
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)


def installed(name, text):
    """Return {package: {versions}} from one lockfile."""
    found = {}

    def add(package, version):
        found.setdefault(package, set()).add(version)

    if name in ('package-lock.json', 'npm-shrinkwrap.json'):
        data = json.loads(text)
        for path, entry in (data.get('packages') or {}).items():
            if 'node_modules/' in path and entry.get('version'):
                add(entry.get('name') or path.split('node_modules/')[-1], entry['version'])

        def walk(tree):
            for package, entry in (tree or {}).items():
                if entry.get('version'):
                    add(package, entry['version'])
                walk(entry.get('dependencies'))

        if not data.get('packages'):
            walk(data.get('dependencies'))
    elif name == 'pnpm-lock.yaml':
        for match in re.finditer(rf"^  ['\"]?/?({NAME})@({VERSION})", text, re.M):
            add(*match.groups())
    elif name == 'bun.lock':
        for match in re.finditer(rf'\[\s*"({NAME})@({VERSION})"', text):
            add(*match.groups())
    elif name == 'yarn.lock':
        for match in re.finditer(rf'^"?({NAME})@[^\n]*:\n\s+version:? "?({VERSION})', text, re.M):
            add(*match.groups())
    return found


def direct(folder):
    """Package names listed in the project's own package.json files, workspaces included."""
    names = set()
    for depth in ('', '*/', '*/*/', '*/*/*/'):
        for path in Path(folder).glob(depth + 'package.json'):
            if 'node_modules' in path.parts:
                continue
            try:
                data = json.loads(path.read_text())
            except (OSError, ValueError):
                continue
            for key in ('dependencies', 'devDependencies', 'optionalDependencies'):
                names |= set(data.get(key) or {})
    return names


def forms(value):
    """Loose spellings of a name, so Day.js meets dayjs and Decimal.js meets decimal."""
    whole = re.sub(r'[^a-z0-9]', '', value.lower())
    return {whole, whole[:-2]} if whole.endswith('js') and len(whole) > 4 else {whole}


def lookalikes(project, packages):
    """Installed packages whose name, scope or last part looks like the project's name."""
    if project in ALIASES:
        return [package for package in packages if package.startswith(ALIASES[project])]
    wanted = forms(project)
    return [package for package in packages
            if any(part and wanted & forms(part) for part in (package, *package.split('/')))]


def named_packages(report):
    """Return {package: {versions}} for the npm links in a report."""
    text = json.dumps(report)
    found = {}
    for match in re.finditer(rf'npmjs\.com/package/({NAME})(?:/v/({VERSION}))?', text):
        found.setdefault(match.group(1), set())
        if match.group(2):
            found[match.group(1)].add(match.group(2))
    return found


def check(folder, bugs, get=fetch, everything=False):
    packages, used = {}, []
    for lock in LOCKS:
        path = Path(folder) / lock
        if path.is_file():
            used.append(lock)
            for package, versions in installed(lock, path.read_text(errors='replace')).items():
                packages.setdefault(package, set()).update(versions)
    if used and not packages:
        raise SystemExit(f'Found {", ".join(used)} in {folder} but could not read any package from it. The format may be too old.')
    if not packages:
        raise SystemExit(f'No lockfile in {folder}. Looked for: {", ".join(LOCKS)}. If the project is in a subfolder, pass that folder.')

    def report_for(bug):
        try:
            return bug, get(REPORT + bug['slug'] + '.json')
        except Exception as error:
            return bug, error

    wanted = [bug for bug in bugs if everything or lookalikes(bug['project'], packages)]
    chosen, hits, unread = direct(folder), [], []
    with ThreadPoolExecutor(6) as pool:
        for bug, report in pool.map(report_for, wanted):
            if isinstance(report, Exception):
                unread.append(bug['slug'])
                continue
            named = named_packages(report) or {name: set() for name in packages if forms(name) & forms(bug['project'])
                                                 and '/' not in name}
            for package, versions in named.items():
                if package in packages:
                    hits.append({'package': package, 'direct': package in chosen, 'installed': sorted(packages[package]),
                                 'reported_in': sorted(versions), 'title': bug['title'],
                                 'file': bug['file'], 'url': bug['url']})
    hits.sort(key=lambda hit: (not hit['direct'], hit['package'], hit['title']))
    return {'lockfiles': used, 'packages': len(packages), 'bugs_in_index': len(bugs),
            'reports_read': len(wanted) - len(unread), 'hits': hits, 'could_not_read': unread}


class Tests(unittest.TestCase):
    def test_lockfiles(self):
        cases = {
            'package-lock.json': json.dumps({'packages': {'': {}, 'node_modules/@a/b': {'version': '1.2.3'},
                                                          'node_modules/x/node_modules/c': {'version': '2.0.0'}}}),
            'pnpm-lock.yaml': "packages:\n\n  '@a/b@1.2.3':\n    x: 1\n\n  c@2.0.0(d@1.0.0):\n    x: 1\n",
            'bun.lock': '"@a/b": ["@a/b@1.2.3", "", {}],\n"c": ["c@2.0.0", "", {}],',
            'yarn.lock': '"@a/b@^1.0.0":\n  version "1.2.3"\n\nc@^2.0.0, c@^2.0.1:\n  version "2.0.0"\n',
        }
        for name, text in cases.items():
            self.assertEqual(installed(name, text), {'@a/b': {'1.2.3'}, 'c': {'2.0.0'}}, name)

    def test_same_family_is_not_a_match(self):
        bugs = [{'slug': 's', 'project': 'Effect', 'title': 't', 'file': 'f', 'url': 'u'}]
        report = [{'text': 'https://www.npmjs.com/package/effect/v/4.2.2'}]
        self.assertEqual(lookalikes(bugs[0]['project'], ['@effect/vitest', 'other']), ['@effect/vitest'])
        self.assertEqual(lookalikes('Material UI', ['@mui/material', '@mui/x-charts']), ['@mui/material'])
        self.assertEqual(named_packages(report), {'effect': {'4.2.2'}})

    def test_check(self):
        import tempfile
        bugs = [{'slug': 'one', 'project': 'Day.js', 'title': 't', 'file': 'f', 'url': 'u'},
                {'slug': 'two', 'project': 'dayjs', 'title': 't2', 'file': 'f', 'url': 'u'},
                {'slug': 'no', 'project': 'other', 'title': 't', 'file': 'f', 'url': 'u'}]

        def get(url):
            if 'two' in url:
                raise OSError('offline')
            return [{'text': 'https://www.npmjs.com/package/dayjs/v/1.11.0'}]
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'package.json').write_text('{"dependencies": {"dayjs": "^1.11.0"}}')
            Path(folder, 'bun.lock').write_text('"dayjs": ["dayjs@1.11.0", "", {}],')
            result = check(folder, bugs, get)
        self.assertEqual([(hit['package'], hit['direct']) for hit in result['hits']], [('dayjs', True)])
        self.assertEqual(result['could_not_read'], ['two'])

    def test_missing_and_unreadable_lockfiles_say_so(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(SystemExit, 'No lockfile'):
                check(folder, [])
            Path(folder, 'pnpm-lock.yaml').write_text('lockfileVersion: 5.4\n\npackages:\n\n  /a/1.0.0:\n    x: 1\n')
            with self.assertRaisesRegex(SystemExit, 'could not read'):
                check(folder, [])

    def test_report_without_a_version_matches_the_whole_name_only(self):
        import tempfile
        bugs = [{'slug': 'one', 'project': 'Effect', 'title': 't', 'file': 'f', 'url': 'u'}]
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'bun.lock').write_text('["effect@4.1.2", ""], ["@effect/vitest@4.1.2", ""]')
            result = check(folder, bugs, lambda url: [])
        self.assertEqual([hit['package'] for hit in result['hits']], ['effect'])


def main():
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--all', action='store_true', help='read every report, slower and complete')
    parser.add_argument('--index', type=Path, help='use a saved copy of bugs.json')
    args = parser.parse_args()
    try:
        bugs = json.loads(args.index.read_text()) if args.index else fetch(INDEX)
    except (OSError, ValueError) as error:
        raise SystemExit(f'Could not read the bug index: {error}')
    result = check(args.folder, bugs, everything=args.all)
    if args.json:
        print(json.dumps(result, indent=1))
        return
    print(f"{result['packages']} packages from {', '.join(result['lockfiles'])}, {result['bugs_in_index']} bugs in the index")
    for hit in result['hits']:
        if hit['direct']:
            print(f"- {hit['package']} {', '.join(hit['installed'])} (reported in {', '.join(hit['reported_in']) or 'unknown'}): {hit['title']}\n  {hit['url']}")
    indirect = Counter(hit['package'] for hit in result['hits'] if not hit['direct'])
    if indirect:
        print('Only pulled in by other packages (--json lists each bug): '
              + ', '.join(f'{package} ({count})' for package, count in indirect.items()))
    if result['hits']:
        print('Matched by package name only. Check that your version has the bug and that the project calls that code.')
    else:
        print('No indexed bug names an installed package.')
    if result['could_not_read']:
        print(f"Not checked, the report did not load: {', '.join(REPORT + slug for slug in result['could_not_read'])}")


if __name__ == '__main__':
    main()
