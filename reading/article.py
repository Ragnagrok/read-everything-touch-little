# The numbers of the article about what the agents read, from sessions.csv, exports.txt and depends.txt.
import csv, os, collections
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, 'sessions.csv')))); n = len(R)
v = lambda x: [int(r[x]) for r in R]
share = sorted(int(r['read']) / int(r['program']) for r in R)
print(f"sessions {n}, that ran go doc: {sum(d > 0 for d in v('go_doc'))}")
print(f"program {v('program')[0]} characters in {v('files')[0]} files; what its packages export, with its comments, {v('interfaces')[0]} ({v('interfaces')[0] / v('program')[0]:.0%})")
print(f"read before the first change: {sum(share) / n:.0%} on average, from {share[0]:.0%} to {share[-1]:.0%}; all of it, {sum(s > .99 for s in share)}")
print(f"read of the files that they then left as they were: {sum(int(r['untouched_read']) / int(r['untouched']) for r in R) / n:.0%}")
print(f"files changed: {sum(v('changed_files')) / n:.1f} on average, from {min(v('changed_files'))} to {max(v('changed_files'))}")
print('packages changed:', dict(collections.Counter(r['changed_packages'] for r in R)))
s = [float(r['read_server']) for r in R if 'server' not in r['changed_packages']]
print(f"of the {len(s)} that did not change server, {sum(x < .05 for x in s)} did not read it and {sum(x > .99 for x in s)} read all of it")
ideal = [int(r['interfaces']) + int(r['changed_size']) for r in R]
saved = sum(v('read')) / n - sum(ideal) / n
print(f"code read {sum(v('read')) / n:.0f}; every interface and the files changed would be {sum(ideal) / n:.0f}; the difference is {saved / (sum(v('shown')) / n):.0%} of the {sum(v('shown')) / n:.0f} that their tools showed them")
print('of the', open(os.path.join(here, 'exports.txt')).readline().split()[-1], 'exported names,', end=' ')
e = [l.split() for l in open(os.path.join(here, 'exports.txt'))][1:]
print(f"the sessions add {sum(int(x[2]) for x in e)} in all, from {min(int(x[2]) for x in e)} to {max(int(x[2]) for x in e)}, and take away {sum(int(x[4]) for x in e)}")
d = [l.split() for l in open(os.path.join(here, 'depends.txt'))]; k = int(d[0][1])
print(f"packages {k}, so {k * (k - 1)} dependencies are possible; the program has {len(d[0]) - 2}, and after the change it has the same ones in {sum(x[1:] == d[0][1:] for x in d[1:])} of {len(d) - 1}")
