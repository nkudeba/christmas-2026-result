"""python3 regen_cert.py NAME : write flows/NAME/cert.json = cert/NAME/cert.json with the deltas that subst2 printed when it rebuilt the flows
(flows/NAME/f.<seg>.txt). The path, the patches and the end rows are not changed, so the bound is the same; only the witness data (delta and flows)
are new. A rebuild can round a delta differently from the original run (one unit in 10^7 was seen), and the flows fit the new deltas only.
check_cert.py decides; this script is not trusted."""
import sys, json, os, re
name = sys.argv[1]; C = json.load(open(os.path.join('cert', name, 'cert.json')))
FINE = {'SU_18_upper': {8, 11, 13}, 'SU_18_lower': {17, 19}}
for s in C['segments']:
    i = s['seg']; fn = os.path.join('flows', name, 'f.%d.txt' % i)
    if not os.path.exists(fn): continue      # segment not rebuilt (regen.sh NAME first last): keeps its old delta and has no flows
    t = open(fn).read()
    if 'ok 1' not in t: raise SystemExit('segment %d: the rebuild found no feasible flow' % i)
    L = re.findall(r'region \S+ ncf (\d+) eta \S+ delta((?: -?\d+)+)', t); assert len(L) == len(s['patches'])
    scale = C['U'] // (10**8 if i in FINE.get(name, ()) else 10**7)
    for r, (ncf, d) in zip(s['patches'], L):
        d = [scale * int(x) for x in d.split()]; assert int(ncf) - 1 == r['m'] and len(d) == len(r['delta']); r['delta'] = d
json.dump(C, open(os.path.join('flows', name, 'cert.json'), 'w'))
print('flows/%s/cert.json written' % name)
