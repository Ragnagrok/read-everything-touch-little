# python3 exports.py BASE DIFFS: the exported names that each session adds to the packages of the program, and those that it takes away.
import subprocess, sys, os, glob, shutil, tempfile, re
base, diffs = map(os.path.abspath, sys.argv[1:3])
def names(d):
    s = set()
    for p in sorted(glob.glob(os.path.join(d, 'internal', '*'))):
        for f in glob.glob(os.path.join(p, '*.go')):
            if f.endswith('_test.go'): continue
            for l in open(f):
                m = re.match(r'func (?:\(\w* ?\*?(\w+)\) )?([A-Z]\w*)', l) or re.match(r'type ()([A-Z]\w*)', l)
                if m: s.add((os.path.basename(p), m.group(1) or '', m.group(2)))
    return s
old = names(base); print('names exported before', len(old))
for f in sorted(glob.glob(os.path.join(diffs, '*.diff'))):
    with tempfile.TemporaryDirectory() as t:
        d = os.path.join(t, 'p'); shutil.copytree(base, d)
        text = re.sub(r'^(---|\+\+\+) (?:base/a|new)/', r'\1 p/', open(f).read(), flags=re.M)
        subprocess.run(['git', 'apply', '-p1', '-'], cwd=d, input=text, text=True, check=True, env={**os.environ, 'GIT_CEILING_DIRECTORIES': t})
        new = names(d); print(os.path.basename(f)[:2], 'added', len(new - old), 'removed', len(old - new), ' '.join('.'.join(x for x in n if x) for n in sorted(new - old)))
