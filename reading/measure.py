# python3 measure.py BASE DIFFS TRANSCRIPT... > sessions.csv: how much of the program each session had read when it first changed
# something, and what it changed. The transcripts are not here, so this is what made sessions.csv, and article.py starts from it.
#
# A line of the program counts as read if the answer of any tool had it, whatever the command. Lines of less than 12 characters,
# and those that are in more than one place, do not say which file was read and are left out. Each file then counts by its size.
import json, sys, re, os, collections, glob, subprocess, csv
base, diffs, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
CHANGE = re.compile(r"\.write\(|write_text|sed -i|cat\s*>+\s*\S+\.go|tee \S+\.go|git apply|gofmt -w")
files = {}
for r, _, fs in os.walk(base):
    for f in fs:
        if f.endswith('.go') and not f.endswith('_test.go'):
            p = os.path.join(r, f); files[os.path.relpath(p, base)] = open(p).read()
size = {f: len(t) for f, t in files.items()}
lines = {f: [l.strip() for l in t.split('\n')] for f, t in files.items()}
n = collections.Counter(l for ls in lines.values() for l in ls)
key = {f: {l for l in ls if len(l) >= 12 and n[l] == 1} for f, ls in lines.items()}
package = lambda f: os.path.basename(os.path.dirname(f)) or 'main'
packages = sorted({package(f) for f in files})
def doc(p): return size['main.go'] if p == 'main' else len(subprocess.run(['go', 'doc', '-all', './internal/' + p], cwd=base, capture_output=True, text=True, check=True).stdout)
interfaces = sum(map(doc, packages))
out = csv.writer(sys.stdout, lineterminator='\n')
out.writerow(['change', 'program', 'interfaces', 'files', 'shown', 'read', 'untouched', 'untouched_read', 'changed_files', 'changed_size', 'changed_packages', 'go_doc'] + ['read_' + p for p in packages])
rows = []
for path in paths:
    shown, before, docs, task = [], None, 0, ''
    for line in open(path):
        d = json.loads(line)
        if d.get('type') not in ('user', 'assistant'): continue
        c = d['message']['content']
        if isinstance(c, str): task = task or c; continue
        for b in c:
            if b['type'] == 'text' and d['type'] == 'user': task = task or b['text']
            elif b['type'] == 'tool_use':
                x = b['input'].get('command', ''); docs += len(re.findall(r'(?:^|[;&|(]\s*)go doc\b', x, re.M))
                if before is None and (b['name'] in ('Edit', 'Write') or CHANGE.search(x)): before = len(shown)
            elif b['type'] == 'tool_result':
                y = b['content']; shown.append(y if isinstance(y, str) else '\n'.join(z.get('text', '') for z in y))
    k = int(re.search(r'\ba(\d\d)\b', task).group(1)); shown = shown[:before]; seen = set()
    for o in shown:
        for l in o.split('\n'): seen.add(l.strip()); seen.add(re.sub(r'^\s*\S*?\d+[\t:|→-]\s?', '', l).strip())
    a = {f: len(x & seen) / len(x) for f, x in key.items()}
    t = open(os.path.join(diffs, '%02d.diff' % k)).read(); ch = {f for f in files if re.search(r'^\+\+\+ new/' + re.escape(f) + r'\s', t, re.M)}
    of = lambda s: round(sum(a[f] * size[f] for f in s))
    rows.append([k, sum(size.values()), interfaces, len(files), sum(map(len, shown)), of(files), sum(size[f] for f in files if f not in ch), of([f for f in files if f not in ch]),
        len(ch), sum(size[f] for f in ch), '+'.join(sorted({package(f) for f in ch})), docs] + [round(of([f for f in files if package(f) == p]) / sum(size[f] for f in files if package(f) == p), 2) for p in packages])
out.writerows(sorted(rows))
