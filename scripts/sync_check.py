#!/usr/bin/env python3
"""Before a sync or publish, list every sentence that would be lost, and stop until each has a reason.

    sync_check.py --against REV --files DIR --reasons FILE [--repo DIR]
    sync_check.py --self-test

Compares the Markdown and text files of git revision REV with the files in DIR (default: the repo itself), the
folder about to be published. A sentence that still stands anywhere in DIR is fine, so a move needs nothing. A
removed or reworded one is written to FILE with the closest sentence that is left. Fill in each entry and run the
same command again:

    decision: kept        said in other words    where: the words that say it now, copied from the files
    decision: moved       moved and reworded     where: the same
    decision: dropped     left out on purpose    why: the reason

When DIR is the top of a git checkout, files git ignores are left out, and files not in git yet count and are named in
the result. In any other folder every file counts, so take backup copies out of it first.

FILE is only added to, and answers stay valid for as long as the same sentence is missing. Keep it out of DIR.

Checked here: the words under "where" (four or more) really stand in DIR. Taken on your word: that they mean the
same, and that a "why" is a good reason. Case, bullets, emphasis, line breaks and closing punctuation are ignored,
and so is where a link points as long as its file name and anchor stay. A sentence deleted from one of two places
is not listed. Other deleted files are listed by name, hidden ones aside; changes inside code files are not.

Exit codes: 0 nothing lost or every loss answered, 1 answers are missing, 2 used wrongly.
"""
import argparse
import hashlib
import io
import re
import subprocess
import sys
import tarfile
import tempfile
import unittest
from collections import Counter, defaultdict
from pathlib import Path

TEXT = {'.md', '.mdx', '.txt'}
ENTRY = re.compile(r'(?m)^## ([0-9a-f]{10})\b.*$')


class Wrong(Exception):
    pass


def git(repo, *args):
    run = subprocess.run(['git', '-C', str(repo), *args], capture_output=True)
    if run.returncode:
        raise Wrong(run.stderr.decode('utf-8', 'replace').strip() or 'git failed')
    return run.stdout


def old_files(repo, rev):
    """Every file of the revision: its text, or None for a file that is not text."""
    git(repo, 'rev-parse', '--verify', '--quiet', '--end-of-options', rev + '^{commit}')
    out = {}
    with tarfile.open(fileobj=io.BytesIO(git(repo, 'archive', '--format=tar', rev))) as tar:
        for member in tar:
            if member.isfile():
                text = Path(member.name).suffix.lower() in TEXT
                out[member.name] = tar.extractfile(member).read().decode('utf-8', 'replace') if text else None
    return out


def listed(folder, *which):
    """Files git lists in this folder, or None when it is not the top of a checkout."""
    try:
        top = git(folder, 'rev-parse', '--show-toplevel').decode('utf-8', 'replace').rstrip('\n')
    except Wrong:
        return None
    if Path(top).resolve() != Path(folder).resolve():
        return None
    names = git(folder, 'ls-files', '-z', '--exclude-standard', *which).decode('utf-8', 'surrogateescape')
    return sorted({Path(folder) / name for name in names.split('\0') if name})


def new_files(folder, skip):
    out = {}
    paths = listed(folder, '--cached', '--others')
    for path in sorted(Path(folder).rglob('*')) if paths is None else paths:
        name = path.relative_to(folder)
        if name.parts[0] == '.git' or 'node_modules' in name.parts or not path.is_file() or path.resolve() == skip:
            continue
        text = path.suffix.lower() in TEXT
        out[name.as_posix()] = path.read_text(encoding='utf-8', errors='replace') if text else None
    return out


def plain(text):
    """The words that count, so layout changes are not taken for losses."""
    text = re.sub(r'\]\(([^)\s]*)[^)]*\)', lambda m: '] ' + re.sub(r'^.*/(?=.)', '', m[1]) + ' ', text)
    text = re.sub(r'^[\s>#]*(?:[-*+]\s+|\d+[.)]\s+)?(?:\[[ xX]\]\s+)?', '', text)
    text = re.sub(r'[*`\[\]"“”]|(?<!\w)_|_(?!\w)', '', text).replace('’', "'")
    return re.sub(r'\s+', ' ', text).strip(' .:;,|').lower()


def sentences(text):
    """Sentences, list items, headings and table cells, in order."""
    out, held, fenced = [], [], False

    def flush():
        if held:
            out.extend(re.split(r'(?<=[.!?])["”)*`]*\s+(?=["“(*`\[]*[A-Z0-9])', ' '.join(held)))
            held.clear()
    for line in text.splitlines():
        bare = line.strip()
        if bare.startswith(('```', '~~~')):
            flush()
            fenced = not fenced
        elif fenced:
            out.append(bare)
        elif not bare or set(bare) <= set('-|: =*'):
            flush()
        elif bare.startswith('|'):
            flush()
            for cell in re.split(r'(?<!\\)\|', bare.strip('|')):
                held.append(cell.strip())
                flush()
        else:
            if re.match(r'(?:[-*+]|\d+[.)]|#+|>)\s', bare):
                flush()
            held.append(bare)
            if bare.startswith('#'):
                flush()
    flush()
    return [s.strip() for s in out if len(plain(s).split()) > 1]


def losses(old, new):
    """[(id, file, sentence, closest sentence left, its file)] for all that no longer stands anywhere."""
    standing, places, index = set(), [], defaultdict(list)
    for name, text in new.items():
        for sentence in sentences(text or ''):
            key = plain(sentence)
            if key not in standing:
                standing.add(key)
                for w in set(re.findall(r'\w+', key)):
                    index[w].append(len(places))
                places.append((sentence, name, len(set(re.findall(r'\w+', key)))))
    out, done = [], set()
    for name, text in old.items():
        if text is None:
            if name not in new and not Path(name).name.startswith('.'):
                out.append((name_id(name), name, f'the file {name}', '', ''))
            continue
        for sentence in sentences(text):
            key = plain(sentence)
            if key in standing or key in done:
                continue
            done.add(key)
            words, shared = set(re.findall(r'\w+', key)), Counter()
            for w in words:
                if len(index[w]) < 400:
                    shared.update(index[w])
            best = max(shared, key=lambda i: shared[i] / (len(words) + places[i][2] - shared[i]), default=None)
            near = places[best][:2] if best is not None else ('', '')
            out.append((name_id(key), name, sentence, *near))
    return out


def name_id(key):
    return hashlib.sha256(key.encode()).hexdigest()[:10]


def answers(text):
    out, parts = {}, ENTRY.split(text)
    for key, body in zip(parts[1::2], parts[2::2]):
        out[key] = {m[1]: m[2].strip() for m in re.finditer(r'(?m)^(decision|where|why):[ \t]*(.*)$', body)}
    return out


def judge(answer, standing):
    """None when the answer holds, else what is wrong with it."""
    decision = answer.get('decision', '').lower()
    if decision in ('kept', 'moved'):
        words = plain(answer.get('where', ''))
        if len(words.split()) < 4:
            return 'copy at least four words from the files under "where"'
        return None if words in standing else 'the words under "where" are not in the files'
    if decision == 'dropped':
        return None if len(answer.get('why', '').split()) > 2 else 'say why under "why"'
    return 'no decision yet' if not decision else 'decision must be kept, moved or dropped'


def compare(repo, rev, folder, reasons):
    reasons = Path(reasons)
    folder = Path(folder)
    if not folder.is_dir():
        raise Wrong(f'no folder {folder}')
    new = new_files(folder, reasons.resolve())
    if not any(new.values()):
        raise Wrong(f'no text files in {folder}')
    lost = losses(old_files(repo, rev), new)
    known = reasons.read_text(encoding='utf-8') if reasons.exists() else ''
    given = answers(known)
    standing = '\n'.join(plain(s) for t in new.values() if t for s in [*sentences(t), re.sub(r'\s+', ' ', t)])
    fresh, open_ones = '', []
    for key, name, sentence, near, place in lost:
        if key not in given:
            fresh += f'\n## {key} {name}\nwas: {sentence}\nclosest: {near or "none"}{f" ({place})" if place else ""}\n' \
                     'decision:\nwhere:\nwhy:\n'
        wrong = judge(given.get(key, {}), standing)
        if wrong:
            open_ones.append(f'- {key} {name}: {sentence[:140]}{"..." if len(sentence) > 140 else ""} [{wrong}]')
    if fresh:
        with open(reasons, 'a', encoding='utf-8') as handle:
            handle.write(fresh)
    return lost, open_ones


class Test(unittest.TestCase):
    OLD = {'a.md': '# Rules\n\n- Run the tests first. Ask before you delete\n  anything shared. Keep the log.\n'
                   '- See [the card](roles/card.md#top) for limits.\n\n| Case | Do |\n|---|---|\n| Late | Call the lead now |\n',
           'b.md': '# More\n\nWrite short words. Use one name per thing.\n', 'run.sh': 'true\n'}

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name).resolve()
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.reasons = self.root / 'reasons.md'
        for name, text in self.OLD.items():
            (self.repo / name).write_text(text, encoding='utf-8')
        git(self.repo, 'init', '-q')
        git(self.repo, 'add', '.')
        git(self.repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', '-c', 'commit.gpgsign=false',
            'commit', '-qm', 'base')

    def tearDown(self):
        self.dir.cleanup()

    def edit(self, name, old, new):
        path = self.repo / name
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding='utf-8')

    def run_check(self):
        return compare(self.repo, 'HEAD', self.repo, self.reasons)

    def fill(self, **answer):
        text = self.reasons.read_text(encoding='utf-8')
        for key, value in answer.items():
            text = re.sub(rf'(?m)^{key}:.*$', f'{key}: {value}', text)
        self.reasons.write_text(text, encoding='utf-8')

    def test_deleted_guard_in_a_good_edit_stops(self):
        self.edit('b.md', 'Write short words.', 'Write short words. Give each step one result.')
        self.edit('a.md', ' Ask before you delete\n  anything shared.', '')
        lost, still = self.run_check()
        self.assertEqual([l[2] for l in lost], ['Ask before you delete anything shared.'])
        self.assertEqual(len(still), 1)
        self.fill(decision='dropped')
        self.assertIn('say why', self.run_check()[1][0])
        self.fill(why='the host asks by itself')
        self.assertEqual(self.run_check()[1], [])

    def test_moved_and_reflowed_is_fine(self):
        self.edit('a.md', ' Ask before you delete\n  anything shared.', '')
        self.edit('a.md', '| Late | Call the lead now |\n', '')
        self.edit('a.md', '- See [the card](roles/card.md#top) for limits.', '1. **See** [the card](../roles/card.md#top) for limits')
        self.edit('b.md', 'Use one', '**Ask before you delete anything\nshared.** Use one')
        (self.repo / 'c.md').write_text('* Late\n* Call the lead now\n', encoding='utf-8')
        self.assertEqual(self.run_check(), ([], []))

    def test_kept_needs_words_that_are_there(self):
        self.edit('a.md', 'Ask before you delete\n  anything shared.', 'Get an OK for deleting shared things.')
        self.assertEqual(len(self.run_check()[1]), 1)
        self.fill(decision='kept', where='yes')
        self.assertIn('four words', self.run_check()[1][0])
        self.fill(where='get permission before you delete')
        self.assertIn('not in the files', self.run_check()[1][0])
        self.fill(where='Get an OK for deleting')
        self.assertEqual(self.run_check()[1], [])

    def test_one_word_changes_the_meaning(self):
        self.edit('a.md', 'Ask before', 'Never ask before')
        self.assertEqual(len(self.run_check()[1]), 1)

    def test_a_copy_git_ignores_does_not_count(self):
        (self.repo / '.gitignore').write_text('backup/\n', encoding='utf-8')
        (self.repo / 'backup').mkdir()
        (self.repo / 'backup' / 'a.md').write_text(self.OLD['a.md'], encoding='utf-8')
        self.edit('a.md', ' Ask before you delete\n  anything shared.', '')
        self.assertEqual(len(self.run_check()[1]), 1)
        (self.repo / 'new.md').write_text('Ask before you delete anything shared.\n', encoding='utf-8')
        self.assertEqual(self.run_check()[1], [])                    # a new file that is not committed yet

    def test_a_folder_without_git(self):
        out = self.root / 'installed'
        out.mkdir()
        for name, text in self.OLD.items():
            (out / name).write_text(text, encoding='utf-8')
        self.assertEqual(compare(self.repo, 'HEAD', out, self.reasons), ([], []))

    def test_deleted_files_and_bad_input(self):
        (self.repo / 'run.sh').unlink()
        self.assertIn('the file run.sh', self.run_check()[1][0])
        with self.assertRaises(Wrong):
            compare(self.repo, 'nothing', self.repo, self.reasons)


def main():
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--against', required=True, metavar='REV')
    parser.add_argument('--files', type=Path, metavar='DIR')
    parser.add_argument('--reasons', required=True, type=Path, metavar='FILE')
    parser.add_argument('--repo', type=Path, default=Path('.'), metavar='DIR')
    args = parser.parse_args()
    try:
        lost, still = compare(args.repo, args.against, args.files or args.repo, args.reasons)
        loose = [p for p in listed(args.files or args.repo, '--others') or [] if p.suffix.lower() in TEXT
                 and p.resolve() != args.reasons.resolve()]
    except (Wrong, OSError) as error:
        print(error, file=sys.stderr)
        return 2
    for line in still:
        print(line)
    if loose:
        print('Counted, but not in git yet: ' + ', '.join(p.name for p in loose))
    if still:
        print(f'FAIL: {len(still)} of {len(lost)} lost sentences have no valid reason. Fill in {args.reasons}')
    else:
        print(f'PASS: {len(lost)} sentences removed or reworded, each with a reason' if lost else 'PASS: nothing was lost')
    return 1 if still else 0


if __name__ == '__main__':
    sys.exit(main())
