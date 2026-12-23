# python3 depends.py BASE DIFFS > depends.txt: which package of the program imports which, before the changes and after each one.
# BASE is experiment/changes/base/a of strict-go-experiments, and DIFFS its experiment/changes/calibration. Both are public. Tests count too.
import sys, os, re, glob, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
base, diffs = map(os.path.abspath, sys.argv[1:3])
LIST = '{{$p := .ImportPath}}{{range .Imports}}{{$p}} {{.}}{{"\\n"}}{{end}}{{range .TestImports}}{{$p}} {{.}}{{"\\n"}}{{end}}{{range .XTestImports}}{{$p}} {{.}}{{"\\n"}}{{end}}'
def go(d, f): return subprocess.run(['go', 'list', '-f', f, './...'], cwd=d, capture_output=True, text=True, check=True).stdout.splitlines()
def edges(d):
    packages = set(go(d, '{{.ImportPath}}'))
    name = lambda p: os.path.basename(p) if '/' in p else 'main'
    return len(packages), sorted({name(a) + '>' + name(b) for a, b in (l.split() for l in go(d, LIST) if l) if b in packages and a != b})
def changed(diff):
    with tempfile.TemporaryDirectory() as t:
        d = os.path.join(t, 'a'); shutil.copytree(base, d)
        subprocess.run(['git', 'init', '-q', d], check=True)
        subprocess.run(['git', 'apply', '-p1', '--include=*.go', diff], cwd=d, check=True)
        # git apply can skip a file and say nothing, so each .go that the diff names has to be another one now.
        for f in re.findall(r'^\+\+\+ new/(\S+\.go)', open(diff).read(), re.M):
            old, new = os.path.join(base, f), os.path.join(d, f)
            assert os.path.exists(new) and not (os.path.exists(old) and open(old).read() == open(new).read()), (diff, f)
        return edges(d)
every = sorted(glob.glob(os.path.join(diffs, '*.diff')))
with ThreadPoolExecutor(4) as pool: after = list(pool.map(changed, every))
for k, (n, e) in [('base', edges(base))] + [(os.path.basename(p)[:2], r) for p, r in zip(every, after)]: print(k, n, *e)
