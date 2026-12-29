#!/usr/bin/env python3
"""Check a helper's launch text or brief before the helper starts.

    launch_check.py FILE          check a brief or a saved launch text ("-" reads standard input)
    launch_check.py --hook        run as a Claude Code PreToolUse hook (settings snippet in INSTALL.md)
    launch_check.py --self-test

It joins the launch text with the files the text names (.md or .txt, one step deep, the skill's own playbooks
left out) and fails when any of these is missing:
    the worker.md line     a path ending in roles/worker.md, or worker.md beside it
    Done                   a heading or label such as "4. **Done, all three:**", also Acceptance, Targets, Pass when,
                           Success criteria. At the start of a line, small letters and a colon do too
    Proof                  a label such as "**Proof.**", also Evidence, Must fail, Checks, Return, Report,
                           or an order that names the file: "Report out/r1.md"
    who else is working    the map or roster named, a "Who else is working" line, "Nobody else" or "You are alone"
The reviewer, verifier and ethan cards say themselves what to hand back, so a launch whose read line names one of
them after worker.md needs only the worker.md line and who else is working. It also fails when a brief named by its
full path does not exist.

It sees that the parts are there, not that they are good: an empty "Done:" passes. Any file the text names can supply
a part, so an old notes file with a Done heading hides a brief without one, and a map that is named but missing
passes. Read the brief yourself.

As a hook it looks only at launches from a session that has used masterclass, so other work is left alone
(--always checks every launch). These pass unchecked: web-fetch, Explore, Plan and guide agents, forks (they
carry your history), and a text that starts with "Lookup only:" for a general helper that answers one question.
That marker is taken on your word. Messages to a running or resumed helper are not seen. If the hook itself
fails, the launch goes ahead.

Exit codes: 0 fine, 1 something is missing, 2 used wrongly. As a hook: 0 lets the launch go, 2 stops it.
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LOOKUPS = {'web-fetch', 'explore', 'plan', 'claude-code-guide', 'statusline-setup', 'fork'}
NAMED = re.compile(r'''(?<![\w/.~:-])((?:~|\.{0,2})/?[\w@%+=.-]+(?:/[\w@%+=.-]+)*\.(?:md|txt))\b''')
FOLDER = re.compile(r'(?<![\w/.~:-])((?:~|/)[\w@%+=./-]+)')
READ_LINE = re.compile(r'(?m)(?:^[ \t>#*_\-\d.)`]*|[.!?:] )Read\b[^\n]*?\bworker\.md\b')
OWN_REPORT = re.compile(READ_LINE.pattern + r'`?(?:,? (?:then |and )?\S+\.md`?)*?,? (?:then |and )?[^\s,;]*\b'
                                            r'(?:reviewer|verifier|ethan)\.md\b(?!\')')


def label(names, also=''):
    """A heading or label: bold, or any case at the start of a line, or a capital inside a line."""
    start = r'^[ \t>#*_\-\d.)|]*'
    tail = r'(?! (?:with|by|so far|already|back)\b)(?:[^\n.:*]{0,50}[:*]|\.|[ \t]*$)'
    return re.compile('(?m)' + '|'.join([
        rf'\*\*(?i:{names})\b[^\n*]{{0,120}}\*\*',
        rf'(?:{start}|\*\*|(?<=[.!?:;] ))(?:{names}|{names.upper()})\b{tail}',
        rf'{start}(?i:{names})(?i: when| means| if)?(?:[,(][^\n.:*]{{0,50}})?[ \t]*[:*]',
        rf'^#+[ \t]*(?i:{names})[ \t]*$'] + ([also] if also else [])))


PARTS = [
    ('the worker.md line', re.compile(r'\bworker\.md\b')),
    ('Done', label('Done|Definition of done|Acceptance(?: criteria)?|Success criteria|Targets?|Pass when')),
    ('Proof', label('Proof|Evidence|Must fail|Checks?|Return|Report',
                    r'(?:^[ \t>#*_\-\d.)|]*|(?<=[.!?:;,] ))(?i:report) [^\s,;]*/[\w-]+\.md\b')),
    ('who else is working', re.compile(r'who else|nobody else|no one else|\broster\b|(?<![\w-])map(?:-[\w-]+)?\.md\b|status map|'
                                       r"\byou(?:'re| are| work)(?: working)? alone\b|"
                                       r'message (?:them|each other|the others) directly', re.I)),
]


def named_files(text, base):
    """The files a text names, and the full paths that lead nowhere."""
    folders = [Path(base)]
    for name in FOLDER.findall(text):
        path = Path(name.rstrip('.,:;')).expanduser()
        folders.append(path.parent if path.suffix else path)
    found, lost = [], []
    for name in dict.fromkeys(NAMED.findall(text)):
        path = Path(name).expanduser()
        if '/playbooks/' in name or name.startswith('roles/') or path.name in ('SKILL.md', 'worker.md'):
            continue
        for place in [path] if path.is_absolute() else [folder / path for folder in folders]:
            try:
                if place.is_file():
                    found.append(place)
                    break
            except OSError:
                pass
        else:
            if path.is_absolute() and re.search(r'brief', name, re.I):
                lost.append(name)
    return found, lost


def hands_back_by_card(files):
    """True when the read line that applies names a card that says itself what to hand back. The launch text's own
    read line wins; without one, the line must open a named file."""
    if READ_LINE.search(files[0]):
        return bool(OWN_REPORT.search(files[0]))
    openings = ('\n'.join([l for l in f.splitlines() if l.strip()][:3]) for f in files[1:])
    return any(OWN_REPORT.search(o) for o in openings)


def problems(text, base='.'):
    found, lost = named_files(text, base)
    whole = [text]
    for path in dict.fromkeys(found):
        try:
            if path.stat().st_size < 400_000:
                whole.append(path.read_text(encoding='utf-8', errors='replace'))
        except OSError:
            pass
    covered = ('Done', 'Proof') if hands_back_by_card(whole) else ()
    whole = '\n'.join(whole)
    return [name for name, pattern in PARTS if name not in covered and not pattern.search(whole)] +\
         [f'the brief {p} (no such file)' for p in lost]


def used_masterclass(transcript):
    """True when the session has loaded the skill or its playbooks. A missing transcript counts as not used."""
    try:
        with open(transcript, 'rb') as handle:
            tail = b''
            while True:
                block = handle.read(1 << 20)
                if not block:
                    return False
                if re.search(rb'masterclass/(?:playbooks|SKILL\.md)|"skill"\s*:\s*"masterclass"', tail + block):
                    return True
                tail = block[-100:]
    except (OSError, TypeError):
        return False


def hook(event, always=False):
    """None lets the launch go; a text stops it."""
    given = event.get('tool_input') or {}
    text = given.get('prompt') or given.get('task') or ''
    if not isinstance(text, str) or not text.strip():
        return None
    if str(given.get('subagent_type') or '').lower().split(':')[-1] in LOOKUPS:
        return None
    if re.match(r'\s*lookup only:', text, re.I):
        return None
    if not always and 'worker.md' not in text and not used_masterclass(event.get('transcript_path')):
        return None
    missing = problems(text, event.get('cwd') or '.')
    if not missing:
        return None
    return ('Launch stopped. Missing from the launch text and the files it names: ' + '; '.join(missing) +
            '. Add them by the brief shape in masterclass/playbooks/delegation.md, then launch again. If this helper '
            'only answers one question and changes nothing, start its text with "Lookup only:".')


class Test(unittest.TestCase):
    GOOD = ('Read /skills/masterclass/playbooks/roles/worker.md, then roles/implementer.md, one read each.\n'
            '# k1: check every lamp\n**Goal.** Lamps fail in some rooms.\n**Done, both:**\n1. every lamp is tried\n'
            '**Proof.** A broken lamp is found.\nWho else is working: MAP.md in this folder.\n')
    THIN = ('# s1: lamps like the real thing. Branch lamps\nOnly desk lamps, the others later.\n'
            '1. Find pictures of every lamp.\n2. Write down every difference. When done, say so. We have no proof yet.\n')

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name).resolve()
        (self.root / 'k1.md').write_text(self.GOOD, encoding='utf-8')
        (self.root / 's1.md').write_text(self.THIN, encoding='utf-8')
        self.log = self.root / 'session.jsonl'
        self.log.write_text('{"skill": "masterclass"}\n', encoding='utf-8')

    def tearDown(self):
        self.dir.cleanup()

    def event(self, text, **more):
        return {'tool_input': dict({'prompt': text}, **more), 'transcript_path': str(self.log), 'cwd': str(self.root)}

    def test_briefs(self):
        self.assertEqual(problems(self.GOOD), [])
        self.assertEqual(len(problems(self.THIN)), 4)

    def test_each_part_is_needed(self):
        for gone, name in (('Read /skills/masterclass/playbooks/roles/worker.md, then', 'the worker.md line'),
                           ('**Done, both:**', 'Done'), ('**Proof.**', 'Proof'),
                           ('Who else is working: MAP.md', 'who else is working')):
            self.assertEqual(problems(self.GOOD.replace(gone, '')), [name])

    def test_reviewer_card_says_what_to_hand_back(self):
        text = 'Read /m/playbooks/roles/worker.md, then /m/playbooks/roles/reviewer.md. Review commit abc. Nobody else.'
        self.assertEqual(problems(text), [])
        self.assertEqual(problems(text.replace('Nobody else.', '')), ['who else is working'])

    def test_card_counts_only_in_the_read_line(self):
        read = 'Read /m/playbooks/roles/worker.md, then /m/playbooks/roles/{}.md, one read each. Nobody else.'
        for card in ('reviewer', 'verifier', 'ethan'):
            self.assertEqual(problems(read.format(card)), [])
        for text in (read.format('implementer') + ' Fix what the one with reviewer.md found.',
                     'Mend the lamps as worker.md and the card reviewer.md would like. Nobody else.'):
            self.assertEqual(problems(text), ['Done', 'Proof'])
        (self.root / 'old.md').write_text('Notes\n\na\n\nb\n\n' + read.format('reviewer'), encoding='utf-8')
        self.assertEqual(problems(read.format('implementer') + f' See {self.root}/old.md.'), ['Done', 'Proof'])
        (self.root / 'r1.md').write_text(read.format('reviewer') + '\nReview it.', encoding='utf-8')
        self.assertEqual(problems(f'Your brief is {self.root}/r1.md.'), [])

    def test_labels_and_prose(self):
        base = 'Read /m/playbooks/roles/worker.md, then roles/implementer.md. '
        for text in ('Nobody else.\n**Done, in this order; push after each. Then stop.**\n1. x\nReport out/r1.md, 25 lines.',
                     'You are alone.\ndone when:\n- it works\nproof: a picture', 'Nobody else.\n- done: it works\n- proof: a run',
                     'Nobody else.\nSuccess criteria: it works\n## proof\na run', 'Nobody else.\nsuccess criteria:\n1. x\nmust fail: y'):
            self.assertEqual(problems(base + text), [], text)
        for text in ('Nobody else.\ndone with the first half. The proof is in the pudding.', 'Nobody else. It is done: ask for proof.',
                     'Nobody else.\nDone with the audit: go on.\nReport back to me when it is over.',
                     'Nobody else.\nReport to me, not to the lead. Read the old report out/r0.md first.',
                     'Nobody else.\nwhen all is\ndone I will check the\nproof myself.'):
            self.assertEqual(problems(base + text), ['Done', 'Proof'], text)
        self.assertEqual(problems(base + 'Leave the server alone.\nDone: x\nProof: y'), ['who else is working'])

    def test_map_names(self):
        for name, missing in (('MAP-b3.md', 0), ('work/map.md', 0), ('M4-maps.md', 1), ('sitemap.md', 1)):
            self.assertEqual(len(problems(self.GOOD.replace('Who else is working: MAP.md', name))), missing, name)

    def test_brief_path_is_followed(self):
        self.assertEqual(problems(f'You are k1. Your brief is {self.root}/k1.md. Follow it.'), [])
        self.assertEqual(problems(f'Read in {self.root}: k1.md and carry it out.'), [])
        self.assertEqual(len(problems(f'You are s1. Your brief is {self.root}/s1.md.')), 4)
        self.assertIn('no such file', ' '.join(problems(self.GOOD + f'Your brief is {self.root}/briefs/x.md.')))

    def test_hook(self):
        self.assertIsNone(hook(self.event(f'Your brief is {self.root}/k1.md.')))
        self.assertIn('Launch stopped', hook(self.event(f'Your brief is {self.root}/s1.md.')))
        self.assertIsNone(hook(self.event('Fetch the page and quote it.', subagent_type='web-fetch')))
        self.assertIsNone(hook(self.event('Lookup only: which port does it use?', subagent_type='general-purpose')))
        self.log.write_text('{"text": "an ordinary session"}\n', encoding='utf-8')
        self.assertIsNone(hook(self.event('Review this diff.', subagent_type='general-purpose')))
        self.assertIsNotNone(hook(self.event('Review this diff.', subagent_type='general-purpose'), always=True))

    def test_hook_as_a_program(self):
        def run(given):
            return subprocess.run([sys.executable, __file__, '--hook'], input=given, capture_output=True, text=True)
        stopped = run(json.dumps(self.event(f'Your brief is {self.root}/s1.md.')))
        self.assertEqual((stopped.returncode, 'worker.md' in stopped.stderr), (2, True))
        self.assertEqual(run('not json').returncode, 0)


def main():
    args = sys.argv[1:]
    if args == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    if args in (['-h'], ['--help']):
        print(__doc__)
        return 0
    if '--hook' in args and set(args) <= {'--hook', '--always'}:
        try:
            stop = hook(json.load(sys.stdin), '--always' in args)
        except Exception as error:                                   # a broken check must not block work
            print(f'launch_check could not run: {error}', file=sys.stderr)
            return 0
        if stop:
            print(stop, file=sys.stderr)
            return 2
        return 0
    if len(args) != 1 or args[0].startswith('--'):
        print('give one file, "-", --hook or --self-test (see --help)', file=sys.stderr)
        return 2
    try:
        text = sys.stdin.read() if args[0] == '-' else Path(args[0]).read_text(encoding='utf-8')
    except (OSError, UnicodeDecodeError) as error:
        print(error, file=sys.stderr)
        return 2
    missing = problems(text, '.' if args[0] == '-' else Path(args[0]).resolve().parent)
    print('FAIL: missing ' + '; '.join(missing) if missing else 'PASS: worker.md line, Done, Proof and who else is working are there')
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
