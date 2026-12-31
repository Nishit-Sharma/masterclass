#!/usr/bin/env python3
"""Check a status map before you end a turn on a wait, or tell anyone that work is "blocked".

    wait_check.py MAP [--saw NAME=STATE ...]     exit 0: safe to wait. Exit 1: act on the rows named first.
    wait_check.py --template                     print an empty table to copy
    wait_check.py --self-test

First read the real state of every open helper, review, job and check rerun with your own tools, and write it in
the map. MAP is any Markdown file holding a table with these columns, in any order:
    Name        who or what you wait for
    State       starting, running, waiting, blocked, stopped, or finished. Once you have opened the result, write
                "finished, read" and nothing more (a status word before it and a past time after it are fine:
                "finished, PARTIAL, read at 14:05"). Any other wording counts as unread. Rows whose whole state is
                "to launch", "not started", "planned", "later", "lead", "closed" or "cancelled" are skipped.
                An empty state is an error.
    Last sign   when you last saw it make progress: 14:05, 2:05 PM or 2026-01-31 14:05 (your local time)
    Next look   when you will look again, same forms. Needed for every open row, and a timer must really wake you
                then: a helper frozen on a permission prompt never sends its "finished" message
and, when they help:
    Wake-up     what else wakes you when it finishes, such as "background task 12"
    Limit       minutes it may stay silent. Without it: 15 for a job with a Log and for anything blocked or
                stopped, 60 for the rest
    Log         its log file. Its time counts as a sign of life unless its last lines only repeat
    Report      the result file. When it is there and the row is not marked read, it counts as finished
    Started     when this round started. A Report older than that belongs to an earlier round and is ignored
--saw takes a state you have just read, counts as a sign from now, and leaves the map unchanged.

A row fails when it finished unread, has no next look, has a next look that passed or comes
later than its limit, was silent past its limit, or has a log that repeats one refusal such as "queue full".

Measured here: the clock, and the Log and Report files. Everything else is what you wrote. This cannot see a
helper, a review or a cloud run, whether a timer is really armed, or a helper that is missing from the map.

Exit codes: 0 safe to wait, 1 act first, 2 used wrongly or the map cannot be read.
"""
import argparse
import datetime
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

NEEDED = ('name', 'state', 'last sign', 'next look')
SKIP = {'to launch', 'not started', 'planned', 'later', 'lead', 'closed', 'cancelled'}
READ = re.compile(r'(?:finished|done|completed?|passed|failed|merged)(?:, *(?:pass|issues|blocked|partial|passed|failed|merged))?'
                  r', *read(?: +(?:at +)?(\d[\d: T-]*(?:[AP]M)?))?', re.I)
ENDED = re.compile(r'^\W*(?:finished|done|complete|completed|passed|failed|merged|partial|pass|issues)\b', re.I)
STUCK = re.compile(r'^\W*(?:blocked|stopped|paused|limit|out of)\b', re.I)
OPEN = re.compile(r'^\W*(?:starting|started|running|waiting|queued|working|reviewing|pending)\b', re.I)
REFUSAL = re.compile(r'queue full|rate.?limit|too many requests|overloaded|quota|over capacity|try again|unavailable|'
                     r'\b(?:429|503|529)\b|refused|limit reached', re.I)
PASSED = re.compile(r'(?<!not )\bok\b|\bpass(?:ed)?\b|\bsuccess(?:ful)?\b|[✓✔]', re.I)
TEMPLATE = '''| Name | State | Last sign | Next look | Wake-up | Limit | Log | Report |
|---|---|---|---|---|---|---|---|
|  | running | 14:05 | 14:20 |  |  |  |  |'''


class Wrong(Exception):
    pass


def clock(text, now):
    """A time from the map. A time without a date is the one nearest to now."""
    text = re.sub(r'\s*\b(?:E[SD]T|C[SD]T|M[SD]T|P[SD]T|local|about)\b\s*', ' ', text.strip(' `*'), flags=re.I).strip()
    if re.fullmatch(r'[-–—\s]*', text):
        return None
    for form in ('%Y-%m-%d %H:%M', '%Y-%m-%dT%H:%M', '%Y-%m-%d %H:%M:%S', '%Y-%m-%dT%H:%M:%S'):
        try:
            return datetime.datetime.strptime(text, form)
        except ValueError:
            pass
    for form in ('%H:%M', '%H:%M:%S', '%I:%M %p', '%I:%M%p'):
        try:
            time = datetime.datetime.strptime(text.upper(), form).time()
        except ValueError:
            continue
        day = datetime.timedelta(days=1)
        today = datetime.datetime.combine(now.date(), time)
        return min((today - day, today, today + day), key=lambda t: abs(t - now))
    raise Wrong(f'cannot read the time "{text}": write 14:05 or 2026-01-31 14:05')


def rows(text):
    """Rows of every table that has the needed columns."""
    out, heads, near = [], None, None
    for line in text.splitlines():
        if not line.lstrip().startswith('|'):
            heads = None
            continue
        cells = [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        low = [c.lower().strip('*` ') for c in cells]
        if heads is None:
            heads = low if all(n in low for n in NEEDED) else []
            if 'state' in low and not heads:
                near = [n for n in NEEDED if n not in low]
        elif heads and not all(re.fullmatch(r':?-+:?', c) for c in cells if c):
            out.append(dict(zip(heads, cells)))
    if not out:
        raise Wrong('no table with rows under Name, State, Last sign and Next look'
                    + (f' (missing: {", ".join(near)})' if near else '') + '. --template prints one')
    return out


def repeats(path):
    """The line a log keeps ending on, or None. Numbers are ignored, so a changing time does not hide it. Tests that passed are no refusal."""
    with open(path, 'rb') as handle:
        handle.seek(0, 2)
        handle.seek(max(0, handle.tell() - 20000))
        lines = [l.strip() for l in handle.read().decode('utf-8', 'replace').splitlines() if l.strip()]
    plain = [re.sub(r'\d+', '#', l) for l in lines]
    if len(plain) >= 3 and len(set(plain[-3:])) == 1:
        return lines[-1][:100]
    refused = {}
    for line in lines[-6:]:
        if REFUSAL.search(line) and not PASSED.search(line):
            refused.setdefault(re.sub(r'\w*\d\w*', '#', line), []).append(line)
    return next((same[-1][:100] for same in refused.values() if len(same) >= 3), None)


def is_read(state, now):
    """True only for the plain mark "finished, read". A time after it must have passed, or it is still a plan."""
    match = READ.fullmatch(state)
    if not match:
        return False
    try:
        return not match[1] or clock(match[1], now) <= now + datetime.timedelta(minutes=2)
    except Wrong:
        return False


def check(text, base, now, saw=None):
    """Return (what to act on, looks whose timer is only told, how many rows are waited for)."""
    saw = dict(saw or {})
    bad, told, open_rows = [], [], 0
    for row in rows(text):
        if not any(cell.strip('-–— ') for cell in row.values()):
            continue
        name = row['name'].strip('*` ')
        state, sign = row.get('state', ''), None
        if not name:
            raise Wrong('a row has no name')
        if name in saw:
            state, sign = saw.pop(name), now
        state = re.sub(r'[*`_]', '', state).strip(' .')
        if not state.strip('-–— '):
            raise Wrong(f'{name}: the state is empty. Read its real state and write it down')
        if state.lower() in SKIP or is_read(state, now):
            continue
        open_rows += 1

        def path(column):
            value = row.get(column, '').strip('` ')
            return Path(base, Path(value).expanduser()) if value.strip('-– ') else None
        report, log = path('report'), path('log')
        if ENDED.search(state):
            bad.append(f'{name}: finished and unread. Open its result, act on it, then mark it exactly "finished, read"')
            continue
        if not (OPEN.search(state) or STUCK.search(state)):
            raise Wrong(f'{name}: state "{state}" is not one this check knows (see --help)')
        started = clock(row.get('started', ''), now)
        if report and report.is_file() and not (
                started and datetime.datetime.fromtimestamp(report.stat().st_mtime) < started):
            bad.append(f'{name}: marked "{state}", but its report is there. Open it. If it belongs to an earlier round, '
                       'write when this round began in a Started column')
            continue
        limit = row.get('limit', '').strip()
        if limit.strip('-– ') and not re.match(r'\d+', limit):
            raise Wrong(f'{name}: limit "{limit}" is not a number of minutes')
        limit = int(re.match(r'\d+', limit)[0]) if limit.strip('-– ') else 15 if log or STUCK.search(state) else 60
        sign = sign or clock(row['last sign'], now)
        look = clock(row['next look'], now)
        if log and log.is_file():
            again = repeats(log)
            if again and REFUSAL.search(again) and not PASSED.search(again):
                bad.append(f'{name}: its log keeps repeating "{again}". Stop it or switch, and say so')
                continue
            if not again:
                written = datetime.datetime.fromtimestamp(log.stat().st_mtime)
                sign = max(sign, written) if sign else written
        elif log:
            bad.append(f'{name}: its log {log} is not there. Check that it started')
            continue
        wake = row.get('wake-up', '').strip('-– `')
        if not sign:
            bad.append(f'{name}: no last sign. Read its real state now')
        elif sign > now + datetime.timedelta(minutes=2):
            bad.append(f'{name}: its last sign is in the future. Correct the map')
        elif now - sign > datetime.timedelta(minutes=limit):
            silent = int((now - sign).total_seconds() // 60)
            bad.append(f'{name}: silent for {silent} minutes, limit {limit}. Read its real state now')
        elif look and look < now:
            bad.append(f'{name}: the look planned for {look:%H:%M} has passed. Look now')
        elif look and look > now + datetime.timedelta(minutes=limit):
            bad.append(f'{name}: next look at {look:%H:%M} is later than its limit of {limit} minutes. '
                       'Look sooner, or set a Limit that fits')
        elif not look:
            bad.append(f'{name}: nothing will wake you if it freezes. Set a timer for a next look within {limit} minutes'
                       + (', beside its wake-up' if wake else ''))
        else:
            told.append(f'{name} {look:%H:%M}')
    if saw:
        raise Wrong(f'not in the map: {", ".join(saw)}')
    return bad, told, open_rows


class Test(unittest.TestCase):
    NOW = datetime.datetime(2026, 1, 31, 14, 0)

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)

    def tearDown(self):
        self.dir.cleanup()

    def look(self, *lines, now=None, saw=None):
        head = ('| Name | State | Last sign | Next look | Wake-up | Limit | Log | Report |\n|' + '---|' * 8 + '\n')
        return check(head + '\n'.join(lines), self.root, now or self.NOW, saw)

    def log(self, text, when):
        path = self.root / 'job.log'
        path.write_text(text, encoding='utf-8')
        os.utime(path, (when.timestamp(),) * 2)

    def test_queue_full_is_flagged_within_15_minutes(self):
        """The provider answers all the time, so the log always looks fresh."""
        row = '| job | running | {} | {} | task 4 | | job.log | |'
        for minute in range(0, 16):
            now = self.NOW + datetime.timedelta(minutes=minute)
            self.log('started\n' + ''.join(f'14:{m:02d} seat queue full, retry {m}\n' for m in range(minute)), now)
            bad = self.look(row.format('14:00', '14:15'), now=now)[0]
            if bad:
                break
        self.assertLessEqual(minute, 15)
        self.assertIn('queue full', bad[0])
        self.log('fine\n', self.NOW)
        self.assertIn('for a next look', self.look(row.format('14:00', ''))[0][0])

    def test_silent_job(self):
        self.log('step 1\nstep 2 of the build\n', self.NOW - datetime.timedelta(minutes=16))
        self.assertIn('silent for 16', self.look('| job | running | 13:40 | 14:10 | | | job.log | |')[0][0])
        self.log('compiled a\nlinked b\n', self.NOW)
        self.assertEqual(self.look('| job | running | 13:40 | 14:10 | | | job.log | |')[0], [])

    def test_finished_unread(self):
        self.assertIn('unread', self.look('| a | finished | 13:58 | | | | | |')[0][0])
        self.assertEqual(self.look('| a | finished, read | 13:58 | | | | | |')[0], [])
        for state in ('finished, not read', 'finished, unread'):
            self.assertIn('unread', self.look(f'| a | {state} | 13:58 | | | | | |')[0][0])
        self.assertEqual(self.look('| a | waiting for the lead, read at 13:50 | 13:58 | | | | | |')[2], 1)
        (self.root / 'a.md').write_text('STATUS: PASS')
        self.assertIn('report is there', self.look('| a | running | 13:58 | 14:20 | | | | a.md |')[0][0])

    def test_nothing_wakes_the_lead(self):
        self.assertIn('nothing will wake', self.look('| a | running | 13:58 | | | | | |')[0][0])
        self.assertIn('beside its wake-up', self.look('| a | running | 13:58 | | host reports back | | | |')[0][0])
        self.assertEqual(self.look('| a | running | 13:58 | 14:20 | host reports back | | | |'), ([], ['a 14:20'], 1))
        self.assertIn('has passed', self.look('| a | running | 13:58 | 13:59 | | | | |')[0][0])
        self.assertIn('later than its limit', self.look('| a | running | 13:58 | 16:30 | | | | |')[0][0])
        self.assertEqual(self.look('| a | running | 13:58 | 16:30 | | 180 | | |')[0], [])

    def test_blocked_must_be_read_again(self):
        self.assertIn('silent', self.look('| r | blocked on credits | 13:20 | 14:10 | | | | |')[0][0])
        self.assertEqual(self.look('| r | blocked on credits | 13:55 | 14:10 | | | | |')[0], [])
        self.assertIn('unread', self.look('| r | blocked | 13:55 | 14:10 | | | | |', saw={'r': 'finished'})[0][0])

    def test_only_an_explicit_read_mark_counts(self):
        for state in ('finished, to read', 'finished, need to read', 'finished, will read later', 'finished, read it next',
                      'finished, read by tomorrow', 'finished, read at next wake', 'finished, read at 15:00',
                      'finished, read?', 'finished, half read', 'finished; I have not yet read it', 'finished read'):
            self.assertIn('unread', ' '.join(self.look(f'| a | {state} | 13:58 | 14:20 | | | | |')[0]), state)
        for state in ('finished, read', '**Finished**, read.', 'finished, PARTIAL, read', 'done, read at 13:59'):
            self.assertEqual(self.look(f'| a | {state} | 13:58 | | | | | |'), ([], [], 0), state)

    def test_rows_that_are_unclear_are_not_skipped(self):
        for state in ('', '-', 'later: open its result', 'closed? ask', 'lead must look at the result'):
            with self.assertRaises(Wrong, msg=state):
                self.look(f'| a | {state} | 13:58 | 14:20 | | | | |')
        with self.assertRaises(Wrong):
            self.look('| | finished | 13:58 | 14:20 | | | | |')
        self.assertEqual(self.look('| b | to launch | | | | | | |', '| | | | | | | | |'), ([], [], 0))

    def test_report_of_an_earlier_round(self):
        (self.root / 'r.md').write_text('STATUS: ISSUES')
        os.utime(self.root / 'r.md', ((self.NOW - datetime.timedelta(minutes=30)).timestamp(),) * 2)
        head = '| Name | State | Last sign | Next look | Started | Report |\n|---|---|---|---|---|---|\n'
        row = head + '| review 2 | running | 13:55 | 14:20 | {} | r.md |'
        self.assertEqual(check(row.format('13:45'), self.root, self.NOW)[0], [])
        for started in ('13:20', ''):
            self.assertIn('report is there', check(row.format(started), self.root, self.NOW)[0][0])

    def test_passing_tests_are_not_refusals(self):
        row = '| t | running | 13:58 | 14:10 | | | job.log | |'
        for text in ('test_quota ok\ntest_rate_limit ok\ntest_429 ok\ntest_unavailable ok\n', 'test_quota\ntest_rate_limit\ntest_429\ntest_unavailable\n',
                     'PASSED test_429\nPASSED test_503\nPASSED test_529\n'):
            self.log(text, self.NOW)
            self.assertEqual(self.look(row)[0], [], text)
        for text in ('retry in 30 s\n'.join(f'req_{n}f{n}: 429 queue full\n' for n in range(4)), 'not ok: queue full\n' * 3):
            self.log(text, self.NOW)
            self.assertIn('keeps repeating', ' '.join(self.look(row)[0]), text)

    def test_midnight_and_maps_it_cannot_read(self):
        late = datetime.datetime(2026, 1, 31, 23, 55)
        self.assertEqual(self.look('| a | running | 11:50 PM | 00:20 | | | | |', now=late)[0], [])
        for text in ('no table', '| Name | State |\n|---|---|\n| a | running |'):
            with self.assertRaises(Wrong):
                check(text, self.root, self.NOW)
        with self.assertRaises(Wrong):
            self.look('| a | sort of there | 13:58 | 14:10 | | | | |')
        with self.assertRaises(Wrong):
            self.look('| a | running | 13:58 | 14:10 | | | | |', saw={'b': 'running'})


def main():
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    if sys.argv[1:] == ['--template']:
        print(TEMPLATE)
        return 0
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('map', type=Path)
    parser.add_argument('--saw', action='append', default=[], metavar='NAME=STATE')
    args = parser.parse_args()
    try:
        if any('=' not in s for s in args.saw):
            raise Wrong('--saw takes NAME=STATE')
        saw = dict(s.split('=', 1) for s in args.saw)
        bad, told, count = check(args.map.read_text(encoding='utf-8'), args.map.resolve().parent,
                                 datetime.datetime.now(), saw)
    except (Wrong, OSError, UnicodeDecodeError) as error:
        print(error, file=sys.stderr)
        return 2
    for line in bad:
        print('- ' + line)
    if told:
        print('Timers taken on your word: ' + ', '.join(told))
    print(f'FAIL: act on {len(bad)} of {count} open rows before you wait' if bad else f'PASS: {count} open rows, safe to wait')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
