#!/usr/bin/env python3
"""List recent public GitHub projects by the people and teams behind what the user saved.

Reads any text that holds GitHub links or X post links (a saved posts export, the new tools list) and follows
them: the owner of each linked repo, each poster whose GitHub profile names that same X account, and the
public teams those posters belong to. Needs the GitHub CLI (`gh`), signed in. Only account names are sent.
A row is a lead. It matches by name and description, so open the project before you pick it.

    python3 makers.py FILE [FILE ...] --out makers.tsv [--months 6]     # "-" reads standard input
    grep -iE 'mail|inbox' makers.tsv
    python3 makers.py --self-test

Columns: created, project, stars, licence, last push, how it was found, description. Newest first.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

LOGIN = re.compile(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?')
REPO = re.compile(r'github\.com/([A-Za-z0-9-]+)/[\w.-]+', re.I)
POST = re.compile(r'(?<![\w.-])(?:www\.|mobile\.)?(?:x|twitter)\.com/(\w+)/status/', re.I)
NOT_OWNERS = {'about', 'apps', 'collections', 'enterprise', 'explore', 'features', 'login', 'marketplace', 'orgs',
              'search', 'security', 'settings', 'sponsors', 'stars', 'topics', 'trending', 'users'}


def read_leads(text):
    """Return (repo owners, posters) named in the text, lower case."""
    owners = {m.lower() for m in REPO.findall(text) if LOGIN.fullmatch(m)} - NOT_OWNERS
    posters = {m.lower() for m in POST.findall(text) if LOGIN.fullmatch(m)} - {'i'}
    return owners, posters


def ask_github(fields):
    """Run one GraphQL query. An unknown account comes back empty with an error, which is expected."""
    why = ''
    for _ in range(2):
        run = subprocess.run(['gh', 'api', 'graphql', '-f', 'query={' + ' '.join(fields) + '}'],
                             capture_output=True, text=True)
        try:
            data = json.loads(run.stdout).get('data')
        except ValueError:
            data = None
        if data is not None:
            return [value for value in data.values() if value]
        why = (run.stderr or run.stdout).strip()[:200]
    raise RuntimeError(why or 'no answer from GitHub')


def in_batches(names, size, field, ask, failed):
    names = sorted(names)
    batches = [names[i:i + size] for i in range(0, len(names), size)]

    def one(batch):
        try:
            return ask([field(i, name) for i, name in enumerate(batch)])
        except RuntimeError as error:
            failed.append((len(batch), str(error)))
            return []
    with ThreadPoolExecutor(5) as pool:
        return [item for found in pool.map(one, batches) for item in found]


def follow(owners, posters, ask, failed):
    """Return {account: how it was found}. A poster counts only when their GitHub profile names their X account."""
    people = in_batches(posters, 25, lambda i, n: (
        f'a{i}: user(login:"{n}"){{login twitterUsername organizations(first:30){{nodes{{login}}}}}}'), ask, failed)
    found = {}
    for person in people:
        login = person['login']
        if (person.get('twitterUsername') or '').lower() != login.lower():
            continue
        found[login.lower()] = 'saved post'
        for team in person['organizations']['nodes']:
            if team:
                found.setdefault(team['login'].lower(), 'team of ' + login)
    for owner in owners:
        found[owner] = 'saved project'
    return found


def recent(found, since, ask, failed):
    accounts = in_batches(found, 15, lambda i, n: (
        f'a{i}: repositoryOwner(login:"{n}"){{login repositories(first:60,ownerAffiliations:OWNER,isFork:false,'
        'privacy:PUBLIC,orderBy:{field:CREATED_AT,direction:DESC}){nodes{name createdAt pushedAt isArchived '
        'stargazerCount description licenseInfo{spdxId}}}}'), ask, failed)
    rows = []
    for account in accounts:
        how = found.get(account['login'].lower(), 'saved project')
        for repo in account['repositories']['nodes']:
            if not repo or repo['isArchived'] or repo['createdAt'][:10] < since:
                continue
            about = ' '.join((repo['description'] or '').split())
            licence = (repo['licenseInfo'] or {}).get('spdxId') or 'none'
            rows.append((repo['createdAt'][:10], account['login'] + '/' + repo['name'], str(repo['stargazerCount']),
                         licence, (repo['pushedAt'] or '')[:10], how, about))
    return sorted(rows, reverse=True)


def save(path, rows):
    """Replace the file in one step and keep it readable by its owner only."""
    folder = os.path.dirname(os.path.abspath(path))
    handle, temporary = tempfile.mkstemp(dir=folder)
    with os.fdopen(handle, 'w', encoding='utf-8') as out:
        out.writelines('\t'.join(row) + '\n' for row in rows)
    os.replace(temporary, path)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('files', nargs='+')
    parser.add_argument('--out', required=True)
    parser.add_argument('--months', type=int, default=6)
    args = parser.parse_args(argv)
    text = '\n'.join(sys.stdin.read() if name == '-' else open(name, encoding='utf-8', errors='replace').read()
                     for name in args.files)
    owners, posters = read_leads(text)
    if not owners and not posters:
        sys.exit('No GitHub or X post links in the input, so there is nobody to follow.')
    since = (datetime.date.today() - datetime.timedelta(days=30 * args.months)).isoformat()
    failed = []
    found = follow(owners, posters, ask_github, failed)
    rows = recent(found, since, ask_github, failed)
    if not rows:
        sys.exit('Found no projects, so the old list was left alone. ' + (failed[0][1] if failed else ''))
    save(args.out, rows)
    print(f'{len(owners)} project owners and {len(posters)} posters read, {len(found)} makers followed, '
          f'{len(rows)} projects since {since} written to {args.out}')
    if failed:
        print(f'INCOMPLETE: {sum(count for count, _ in failed)} accounts were not read. {failed[0][1]}', file=sys.stderr)
        return 1
    return 0


class SelfTest(unittest.TestCase):
    def test_reads_links(self):
        owners, posters = read_leads('https://github.com/Acme/tool, github.com/topics/mail github.com/orgs/acme/people '
                                     'https://x.com/ann/status/12 https://twitter.com/Bob/status/3 x.com/i/status/4 '
                                     'https://netflix.com/eve/status/5 https://x.com/has_underscore/status/6')
        self.assertEqual(owners, {'acme'})
        self.assertEqual(posters, {'ann', 'bob'})

    def test_follows_only_confirmed_people_and_their_teams(self):
        def person(login, handle, *teams):
            return {'login': login, 'twitterUsername': handle, 'organizations': {'nodes': [{'login': t} for t in teams]}}
        people = [person('Ann', 'ann', 'Works', 'acme'), person('bob', None, 'Wrong'), person('cat', 'other', 'Wrong2')]
        found = follow({'acme'}, {'ann', 'bob', 'cat'}, lambda fields: people, [])
        self.assertEqual(found, {'ann': 'saved post', 'works': 'team of Ann', 'acme': 'saved project'})

    def test_keeps_recent_live_projects_newest_first(self):
        def repo(name, created, archived=False, about='a\tb\nc'):
            return {'name': name, 'createdAt': created + 'T00:00:00Z', 'pushedAt': created + 'T00:00:00Z',
                    'isArchived': archived, 'stargazerCount': 0, 'description': about, 'licenseInfo': None}
        nodes = [repo('old', '2020-01-01'), repo('a', '2026-05-01'), repo('gone', '2026-06-01', True), repo('b', '2026-06-02')]
        rows = recent({'acme': 'team of Ann'}, '2026-04-01',
                      lambda fields: [{'login': 'Acme', 'repositories': {'nodes': nodes}}], [])
        self.assertEqual([row[1] for row in rows], ['Acme/b', 'Acme/a'])
        self.assertEqual(rows[0][2:], ('0', 'none', '2026-06-02', 'team of Ann', 'a b c'))

    def test_a_failed_batch_is_reported_and_the_rest_kept(self):
        def ask(fields):
            if '"n00"' in fields[0]:
                raise RuntimeError('limit')
            return [{'login': 'n20'}]
        failed = []
        got = in_batches({f'n{i:02}' for i in range(30)}, 15, lambda i, n: f'"{n}"', ask, failed)
        self.assertEqual((got, failed), ([{'login': 'n20'}], [(15, 'limit')]))

    def test_saved_file_is_private_and_replaced(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'makers.tsv')
            save(path, [('x',)])
            save(path, [('a', 'b')])
            self.assertEqual(open(path).read(), 'a\tb\n')
            self.assertEqual(os.stat(path).st_mode & 0o077, 0)


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    sys.exit(main(sys.argv[1:]))
