"""python3 regen_cmds.py NAME [first last] : print the subst2 commands that rebuild the flow files of cert/NAME/cert.json from cert/NAME/path.txt.
Each segment is rebuilt by its own process; segments that were computed with the finer delta unit 1e-8 get UNIT=1e8 (see RESULTS.md, section 5)."""
import sys, json, os
name = sys.argv[1]; C = json.load(open(os.path.join('cert', name, 'cert.json'))); segs = C['segments']
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0; hi = int(sys.argv[3]) if len(sys.argv) > 3 else len(segs)
FINE = {'SU_18_upper': {8, 11, 13}, 'SU_18_lower': {17, 19}}     # the other segments of these two use the default unit; cert.json holds their deltas times 10
for s in segs:
    i = s['seg']
    if not lo <= i < hi: continue
    pats = [r['name'] for r in s['patches']]; m = s['patches'][0]['m']
    unit = 'UNIT=1e8 ' if i in FINE.get(name, ()) else ''
    print('%s./subst2 %s cert cert/%s/path.txt %d-%d %d flows/%s/s%d/f_%s 1e-3 2>&1 | grep -v states' % (unit, ','.join(pats), name, i, i, m, name, i, pats[0]))
