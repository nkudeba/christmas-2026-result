#!/bin/sh
# sh regen.sh NAME [first last] : rebuild the flow files of cert/NAME from cert/NAME/path.txt with subst2.c (floating point, untrusted),
# segments first..last-1 (default: all). Needs gcc and Python 3. Run from this folder. Then check them with the exact checker
# (Python 3 with numpy):  python -I check_cert.py flows/NAME [first last]
# The deltas printed by the rebuild replace those of cert.json in flows/NAME/cert.json (regen_cert.py; same path, same bound).
# The flows go to flows/NAME (about 56-172 MB per certificate, see CHECKS.md); delete that folder afterwards.
set -e
cd "$(dirname "$0")"
N=$1; A=${2:-0}; B=${3:-999}
[ -x ./subst2 ] || gcc -O2 -o subst2 subst2.c -lm
PY=${PYTHON:-python3}
$PY regen_cmds.py "$N" "$A" "$B" > "flows_$N.cmds"
for s in $(sed -n 's/.*flows\/[^/]*\/s\([0-9]*\)\/.*/\1/p' "flows_$N.cmds"); do mkdir -p "flows/$N/s$s"; done
# one process per segment, at most 8 at a time
tr '\n' '\0' < "flows_$N.cmds" | xargs -0 -P 8 -I CMD sh -c 'CMD' | grep -E '^seg' || true
for d in flows/$N/s*; do mv "$d"/f.*.bin "$d"/f.*.txt "flows/$N/"; done
rm -rf flows/$N/s* "flows_$N.cmds"
$PY regen_cert.py "$N"
echo "flows rebuilt in flows/$N; now run: python -I check_cert.py flows/$N $( [ "$B" = 999 ] || echo "$A $B")"
