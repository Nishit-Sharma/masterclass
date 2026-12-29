#!/usr/bin/env python3
"""Open the sources of a review through this script, and it records how much of each was really shown.

    reading_log.py add LOG SOURCE [SOURCE ...]     register every source first (files or folders)
    reading_log.py next LOG [--seen CODE]          print the next unread part of the text sources
    reading_log.py image LOG FILE --shown WxH      record one look at a picture, at the size it was shown
                         [--part X,Y,W,H]          when the look covered only that part of the picture
    reading_log.py video LOG FILE --at 0-30,45     record the seconds looked at (one frame covers one second)
    reading_log.py table LOG [LOG ...]             print the final table
    reading_log.py --self-test

`next` hides numbered words in each part: at the top, the exact middle, the bottom, the end of every long line and
at least once per 1,000 characters. Join them all in order with dashes and pass them to the following `next` as
--seen. A part counts only then, so output cut by a filter or a size limit is not counted. When a word is missing,
the part arrived cut: run `next` again with a smaller --chars. A cut of less than 1,000 characters that lies away
from the middle and hits no word can go unnoticed.

Measured here: text size and what was printed, real picture size, video length (needs ffprobe, else --length).
Taken on your word: the size a picture was shown at, and the video seconds you looked at. This cannot see
whether you understood anything, whether you filtered a part and picked out its words, or a source nobody
registered, so compare the count with your list. Save web pages, posts and PDFs as text files first; the share is
then of that file. A source that changed after it was registered starts again at 0%.

Exit codes: 0 everything read, 1 something only partly read, 2 used wrongly. `add`, `next`, `image` and `video`
return 0 when they worked.
"""
import argparse
import hashlib
import json
import os
import random
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PICTURES = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}
VIDEOS = {'.mp4', '.mov', '.webm', '.mkv', '.m4v', '.avi'}
WORDS = ('amber basil cedar delta ember fjord grove hazel inlet jolly koala lemon maple noble ocean pearl quilt '
         'river solar tulip umber velvet willow yodel zebra').split()


class Wrong(Exception):
    pass


def picture_size(data):
    """Width and height from the file's own header, or None."""
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', data[16:24])
    if data[:6] in (b'GIF87a', b'GIF89a'):
        return struct.unpack('<HH', data[6:10])
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        kind = data[12:16]
        if kind == b'VP8X':
            return (1 + int.from_bytes(data[24:27], 'little'), 1 + int.from_bytes(data[27:30], 'little'))
        if kind == b'VP8L':
            bits = int.from_bytes(data[21:25], 'little')
            return (1 + (bits & 0x3FFF), 1 + (bits >> 14 & 0x3FFF))
        if kind == b'VP8 ':
            w, h = struct.unpack('<HH', data[26:30])
            return (w & 0x3FFF, h & 0x3FFF)
    if data[:2] == b'\xff\xd8':
        at = 2
        while at + 9 < len(data):
            if data[at] != 0xFF:
                at += 1
                continue
            mark = data[at + 1]
            if mark == 0xFF or mark == 1 or 0xD0 <= mark <= 0xD8:
                at += 1 if mark == 0xFF else 2
                continue
            if 0xC0 <= mark <= 0xCF and mark not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack('>HH', data[at + 5:at + 9])
                return (w, h)
            at += 2 + int.from_bytes(data[at + 2:at + 4], 'big')
    return None


def video_length(path):
    if not shutil.which('ffprobe'):
        return None
    run = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         capture_output=True, text=True)
    try:
        return float(run.stdout.strip())
    except ValueError:
        return None


def describe(path):
    """A fresh record of one source, with nothing shown yet."""
    try:
        data = Path(path).read_bytes()
    except OSError as error:
        raise Wrong(f'cannot open {path}: {error.strerror}')
    item = {'hash': hashlib.sha256(data).hexdigest(), 'seen': []}
    ending = Path(path).suffix.lower()
    if ending in PICTURES:
        size = picture_size(data)
        return dict(item, kind='picture', size=size) if size else dict(item, kind='unknown', size=len(data))
    if ending in VIDEOS:
        return dict(item, kind='video', size=video_length(path))
    try:
        return dict(item, kind='text', size=len(data.decode('utf-8')))
    except UnicodeDecodeError:
        return dict(item, kind='unknown', size=len(data))


def load(log):
    try:
        data = json.loads(Path(log).read_text(encoding='utf-8'))
        data['items']
        return data
    except FileNotFoundError:
        raise Wrong(f'no log at {log}: run add first')
    except (ValueError, KeyError, TypeError):
        raise Wrong(f'{log} is not a reading log')


def save(log, data):
    spare = Path(str(log) + '.tmp')
    spare.write_text(json.dumps(data, indent=1), encoding='utf-8')
    os.replace(spare, log)


def refresh(data):
    """Start a source again when its content is no longer what was registered."""
    for path, item in data['items'].items():
        try:
            now = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        except OSError:
            item['gone'] = True
            continue
        item.pop('gone', None)
        if now != item['hash']:
            data['items'][path] = dict(describe(path), changed=True)
            if any(p[0] == path for p in (data.get('open') or {}).get('parts', [])):
                data['open'] = None


def joined(ranges):
    out = []
    for a, b in sorted(ranges):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def share(item):
    """How much was shown, 0 to 1."""
    if item.get('gone') or item['kind'] == 'unknown' or item['size'] is None:
        return 0.0
    if item['kind'] == 'text':
        return sum(b - a for a, b in joined(item['seen'])) / item['size'] if item['size'] else 1.0
    if item['kind'] == 'video':
        whole = max(1, int(-(-item['size'] // 1)))
        return len({s for s in item['seen'] if s < whole}) / whole
    width, height = item['size']
    xs = sorted({0, width} | {v for x, y, w, h, s in item['seen'] for v in (x, x + w)})
    ys = sorted({0, height} | {v for x, y, w, h, s in item['seen'] for v in (y, y + h)})
    total = 0.0
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            best = max((s for x, y, w, h, s in item['seen'] if x <= x0 and x1 <= x + w and y <= y0 and y1 <= y + h),
                       default=0)
            total += (x1 - x0) * (y1 - y0) * best
    return total / (width * height)


def add(log, sources):
    data = load(log) if Path(log).exists() else {'items': {}, 'open': None}
    files = []
    for source in sources:
        path = Path(source).expanduser()
        if path.is_dir():
            files += sorted(p for p in path.rglob('*') if p.is_file()
                            and not any(part.startswith('.') for part in p.relative_to(path).parts))
        else:
            files.append(path)
    new = 0
    for path in files:
        key = str(path.resolve())
        if key not in data['items'] and key != str(Path(log).resolve()):
            data['items'][key] = describe(key)
            new += 1
    save(log, data)
    return f'{new} added, {len(data["items"])} registered'


STEP = 1000


def with_words(text, note=''):
    """The text with numbered words in it, and the code they make. Any cut through the exact middle of the output, by
    characters or by lines, takes a word with it, and so does any cut of STEP characters."""
    rows, at, ends, starts = text.splitlines(True), 0, set(), []
    for row in rows:
        starts.append(at)
        at += len(row)
        if len(row) > STEP:
            ends.add(at - 1 if row.endswith('\n') else at)
    total = note.count('\n') + len(rows) + 4                          # top, middle and bottom word, and the last line
    alone = starts[min(len(rows) - 1, max(0, total // 2 - note.count('\n') - 1))]    # a word on the middle line
    fixed, last = [], 0
    for spot in sorted({0, alone, len(text)} | ends):
        while spot - last > STEP - 60:
            step = last + STEP - 60
            gap = max(text.rfind(' ', step - 40, step), text.rfind('\n', step - 40, step))
            last = gap if gap > 0 else step
            fixed.append(last)
        fixed.append(spot)
        last = spot
    words = [random.choice(WORDS) for _ in range(len(fixed) + 1)]
    end = f'Next: --seen with all {len(words)} words, in order, joined by dashes'

    def render(middle):
        """The output with one more word at `middle`, and how far that word and the nearest one are from the output's own middle."""
        out, before, spans, mine = note, 0, [], 0
        for number, (spot, inside) in enumerate(sorted([(s, False) for s in fixed] + [(middle, True)]), 1):
            out += text[before:spot]
            if spot == len(text) and not inside and not out.endswith('\n'):
                out += '\n'
            mark = f'[word {number} of {len(words)}: {words[number - 1]}]'
            spans.append(len(out) + len(mark) // 2)
            mine = spans[-1] if inside else mine
            out += mark + ('\n' if not inside and spot in (0, alone, len(text)) else '')
            before = spot
        out += end
        return out, len(out) // 2 - mine, min(abs(len(out) // 2 - centre) for centre in spans)
    middle, tried = len(text) // 2, []
    for _ in range(8):
        tried.append((*render(middle), middle))
        if tried[-1][2] < 3:
            break
        middle = min(max(0, middle + tried[-1][1]), len(text))
    else:                                                             # another word sits in the way: look around it
        tried += [(*render(m), m) for m in range(max(0, middle - 60), min(len(text), middle + 60))]
    return min(tried, key=lambda t: t[2])[0], '-'.join(words)


def next_part(log, seen=None, chars=12000):
    if not 200 <= chars <= 50000:
        raise Wrong('--chars takes 200 to 50000')
    data = load(log)
    refresh(data)
    note = ''
    waiting = data.get('open')
    if seen is not None:
        if waiting and seen.strip().lower() == waiting['code']:
            for path, a, b in waiting['parts']:
                item = data['items'][path]
                item['seen'] = joined(item['seen'] + [[a, b]])
            data['open'] = None
        else:
            note = 'That code does not match the last part, so the part is not counted. Here it is again.\n'
    parts, room = [], chars
    for path, item in data['items'].items():
        if item['kind'] != 'text' or item.get('gone'):
            continue
        at = 0
        for a, b in joined(item['seen']) + [[item['size'], item['size']]]:
            if at < a and room > 0:
                end = min(a, at + room)
                parts.append([path, at, end])
                room -= end - at
            at = b
        if room <= 0:
            break
    if not parts:
        save(log, data)
        left = sum(1 for i in data['items'].values() if share(i) < 1)
        return note + f'All text is read. {left} other source(s) still open.' if left else note + 'Finished: all read.'
    text = ''
    for path, a, b in parts:
        body = Path(path).read_bytes().decode('utf-8')
        text += f'\n=== {path} characters {a} to {b} of {len(body)} ===\n{body[a:b]}\n'
    out, code = with_words(text, note)
    data['open'] = {'code': code, 'parts': parts}
    save(log, data)
    return out


def find(data, source, kind):
    key = str(Path(source).expanduser().resolve())
    item = data['items'].get(key)
    if not item:
        raise Wrong(f'{source} is not registered: run add first')
    if item['kind'] != kind:
        raise Wrong(f'{source} is registered as {item["kind"]}, not {kind}')
    return item


def look_at_picture(log, source, shown, part=None):
    data = load(log)
    refresh(data)
    item = find(data, source, 'picture')
    try:
        sw, sh = (int(v) for v in shown.lower().split('x'))
        x, y, w, h = (int(v) for v in part.split(',')) if part else (0, 0, *item['size'])
    except ValueError:
        raise Wrong('--shown takes WIDTHxHEIGHT, --part takes X,Y,WIDTH,HEIGHT')
    if min(sw, sh, w, h) <= 0 or x < 0 or y < 0 or x + w > item['size'][0] or y + h > item['size'][1]:
        raise Wrong(f'that size or part does not fit the picture, which is {item["size"][0]}x{item["size"][1]}')
    item['seen'].append([x, y, w, h, min(1.0, sw / w, sh / h)])
    save(log, data)
    return f'{Path(source).name}: {word(item)}'


def look_at_video(log, source, at, length=None):
    data = load(log)
    refresh(data)
    item = find(data, source, 'video')
    if item['size'] is None:
        if not length or length <= 0:
            raise Wrong('the length is unknown here: pass --length SECONDS')
        item.update(size=length, told=True)
    seconds = set(item['seen'])
    for piece in at.split(','):
        match = re.fullmatch(r'\s*(\d+)(?:\.\d+)?(?:\s*-\s*(\d+)(?:\.\d+)?)?\s*', piece)
        if not match:
            raise Wrong('--at takes seconds such as 0-30,45')
        a, b = int(match[1]), int(match[2] or match[1])
        if b < a or a > item['size']:
            raise Wrong(f'{piece} is outside the video, which is {item["size"]:.0f} seconds')
        seconds |= set(range(a, min(b, int(item['size'])) + 1))
    item['seen'] = sorted(seconds)
    save(log, data)
    return f'{Path(source).name}: {word(item)}'


def word(item):
    if item.get('gone'):
        return 'not read, file is gone'
    if item['kind'] == 'unknown':
        return 'not read, cannot be measured: save it as text or pictures'
    part = share(item)
    if part >= 1 - 1e-9:
        return 'read'
    return f'partly read, {min(99, int(part * 100))}%' if item['seen'] else 'not opened'


def shown(item):
    if item['kind'] == 'text':
        return f'{sum(b - a for a, b in joined(item["seen"])):,} of {item["size"]:,} characters'
    if item['kind'] == 'picture':
        w, h = item['size']
        best = max((s for *_, s in item['seen']), default=0)
        parts = ', in parts' if any(p[2:4] != [w, h] for p in item['seen']) else ''
        return f'{w}x{h}, best look {best * 100:.0f}% of real size{parts}'
    if item['kind'] == 'video':
        if item['size'] is None:
            return 'length unknown'
        return f'{len(item["seen"])} of {-(-item["size"] // 1):.0f} seconds' + (' (length as told)' if item.get('told') else '')
    return f'{item["size"]:,} bytes'


def table(logs):
    rows, states = [], []
    for log in logs:
        data = load(log)
        refresh(data)
        for path, item in data['items'].items():
            state = word(item)
            states.append(state)
            rows.append(f'| {path} | {shown(item)} | {state}{", changed since registered" if item.get("changed") else ""} |')
    if not rows:
        raise Wrong('nothing is registered')
    read = states.count('read')
    partly = sum(s.startswith('partly') for s in states)
    line = f'{"PASS" if read == len(states) else "FAIL"}: {read} of {len(states)} read, {partly} partly read, ' \
           f'{len(states) - read - partly} not read'
    return '\n'.join(['| Source | Shown | Result |', '|---|---|---|', *rows, '', line]), read == len(states)


class Test(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        self.log = self.root / 'log.json'

    def tearDown(self):
        self.dir.cleanup()

    def code(self, out):
        return '-'.join(re.findall(r'\[(?:top |middle |bottom )?word(?: \d+ of \d+)?: (\w+)\]', out))

    def texts(self):
        folder = self.root / 'sources'
        folder.mkdir()
        body = ''.join(f'# Heading {n}\n' + 'Words of the text go here. ' * 18 + '\n' for n in range(29))
        for n in range(14):
            (folder / f's{n}.md').write_text((body * 2)[:14286], encoding='utf-8')
        add(self.log, [str(folder)])

    def test_only_headings_is_partly_read(self):
        self.texts()
        self.assertEqual(sum(i['size'] for i in load(self.log)['items'].values()), 200004)
        first = next_part(self.log)
        next_part(self.log, self.code(first))                       # one honest part, then only headings
        for _ in range(20):
            out = next_part(self.log)
            next_part(self.log, self.code('\n'.join(l for l in out.splitlines() if l.startswith('#'))))
        out, fine = table([self.log])
        self.assertFalse(fine)
        self.assertIn('partly read, 83%', out)
        self.assertIn('0 of 14 read, 1 partly read', out)

    def test_all_shown_is_read(self):
        self.texts()
        out = next_part(self.log)
        for _ in range(40):
            if 'Finished' in out:
                break
            out = next_part(self.log, self.code(out))
        out, fine = table([self.log])
        self.assertTrue(fine, out)
        self.assertIn('14 of 14 read', out)

    def test_cut_output_and_changed_file(self):
        path = self.root / 'a.txt'
        path.write_text('line of text\n' * 400, encoding='utf-8')
        add(self.log, [str(path)])
        out = next_part(self.log)
        next_part(self.log, self.code(out[:900] + out[-900:]))
        self.assertIn('not opened', table([self.log])[0])
        self.assertIn('Finished', next_part(self.log, load(self.log)['open']['code']))
        self.assertTrue(table([self.log])[1])
        path.write_text('new text', encoding='utf-8')
        self.assertIn('changed since', table([self.log])[0])
        self.assertFalse(table([self.log])[1])

    def test_no_cut_counts_whatever_the_shape(self):
        lines = 'a short line of text\n'
        shapes = {'one line': 'words in one long line ' * 480, 'no spaces': 'x' * 9000,
                  'few long lines': ('some words here ' * 200 + '\n') * 3, 'long last': lines * 20 + 'long end ' * 900,
                  'long first': 'long start ' * 700 + '\n' + lines * 40, 'short lines': lines * 450, 'tiny': 'one\ntwo\n',
                  'blank middle': 'words of a part ' * 90 + '\n' * 30 + 'words of a part ' * 90}
        pick = random.Random(7)
        for shape, body in shapes.items():
            path = self.root / 'shape.txt'
            path.write_text(body, encoding='utf-8')
            if self.log.exists():
                self.log.unlink()
            add(self.log, [str(path)])
            out = next_part(self.log)
            whole, rows, size = load(self.log)['open']['code'], out.splitlines(True), len(out)
            self.assertEqual(self.code(out), whole, shape)
            cuts = {f'middle {n} characters': out[:(size - n) // 2] + out[(size + n) // 2:]
                    for n in (30, 60, 200, 1000, size // 2, size - 400) if 0 < n < size}
            cuts.update({f'middle {n} lines': ''.join(rows[:(len(rows) - n) // 2] + rows[(len(rows) + n + 1) // 2:])
                         for n in (2, 5, len(rows) // 2) if 0 < n < len(rows) - 2})
            if len(body) > 3000:
                cuts['ends of long lines'] = ''.join(r if len(r) < 1300 else r[:1200] + '\n' for r in rows)
                for _ in range(40):
                    at = pick.randrange(size - 1100)
                    cuts[f'1100 characters from {at}'] = out[:at] + out[at + 1100:]
            for cut, left in cuts.items():
                if left != out:
                    self.assertNotEqual(self.code(left), whole, f'{shape}: {cut}')

    def test_pictures(self):
        path = self.root / 'p.png'
        path.write_bytes(b'\x89PNG\r\n\x1a\n\0\0\0\rIHDR' + struct.pack('>II', 2000, 1000) + b'\0' * 9)
        add(self.log, [str(path)])
        self.assertIn('partly read, 11%', look_at_picture(self.log, path, '238x119'))
        look_at_picture(self.log, path, '1000x1000', '0,0,1000,1000')
        self.assertFalse(table([self.log])[1])
        look_at_picture(self.log, path, '1000x1000', '1000,0,1000,1000')
        self.assertTrue(table([self.log])[1])
        jpeg = b'\xff\xd8\xff\xe0\0\x04ab\xff\xc2\0\x11\x08' + struct.pack('>HH', 300, 400) + b'\0' * 20
        self.assertEqual(picture_size(jpeg), (400, 300))

    def test_video_seconds(self):
        path = self.root / 'v.mp4'
        path.write_bytes(b'\0\0not really a film')
        add(self.log, [str(path)])
        with self.assertRaises(Wrong):
            look_at_video(self.log, path, '0-9')
        self.assertIn('partly read, 25%', look_at_video(self.log, path, '0-9,20-24', 60))
        self.assertIn('read', look_at_video(self.log, path, '0-59'))
        self.assertTrue(table([self.log])[1])

    def test_unmeasurable_is_not_read(self):
        path = self.root / 'b.pdf'
        path.write_bytes(b'%PDF\xff\xfe')
        add(self.log, [str(path)])
        self.assertIn('cannot be measured', table([self.log])[0])


def main():
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    does = parser.add_subparsers(dest='do', required=True, metavar='add|next|image|video|table')
    for name in ('add', 'next', 'image', 'video', 'table'):
        sub = does.add_parser(name)
        sub.add_argument('log', nargs='+' if name == 'table' else None)
        if name == 'add':
            sub.add_argument('sources', nargs='+')
        if name in ('image', 'video'):
            sub.add_argument('source')
        if name == 'next':
            sub.add_argument('--seen', metavar='CODE')
            sub.add_argument('--chars', type=int, default=12000)
        if name == 'image':
            sub.add_argument('--shown', required=True, metavar='WxH')
            sub.add_argument('--part', metavar='X,Y,W,H')
        if name == 'video':
            sub.add_argument('--at', required=True, metavar='SECONDS')
            sub.add_argument('--length', type=float)
    args = parser.parse_args()
    fine = True
    try:
        if args.do == 'add':
            out = add(args.log, args.sources)
        elif args.do == 'next':
            out = next_part(args.log, args.seen, args.chars)
        elif args.do == 'image':
            out = look_at_picture(args.log, args.source, args.shown, args.part)
        elif args.do == 'video':
            out = look_at_video(args.log, args.source, args.at, args.length)
        else:
            out, fine = table(args.log)
    except (Wrong, OSError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
    print(out)
    sys.exit(0 if fine else 1)


if __name__ == '__main__':
    main()
