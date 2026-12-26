#!/bin/bash
# run_checks.sh [THREADS]: rerun every check of this folder that does not need the large certificates.
# Run from this folder on Linux (or WSL) with gcc, g++ and python3. Compiled programs go to build/ (deleted at the end).
#   1. check_cw (C++) on every certificate in certs/
#   2. the referee's independent checker (independent/) on every certificate in certs/
#   3. a damaged certificate must be rejected by both C++ checkers
#   4. the five lower bounds: lower_bound.py on the stored bridge counts
# The slow exact Python checker is separate: python3 recheck_small.py 4   (all of certs/, tens of minutes)
set -u
TH=${1:-3}
cd "$(dirname "$0")"
mkdir -p build
g++ -O2 -std=c++17 -o build/check_cw check_cw.cpp -lpthread || exit 1
g++ -O2 -std=c++17 -o build/chk independent/chk.cpp -lpthread || exit 1

faces() { case $1 in D33434) echo 33434;; D33344) echo 33344;; D33336) echo 33336;; D3464) echo 3464;; Dkagome) echo 3636;;
  D488) echo 488;; D4612) echo 46c;; D31212) echo 3cc;; square) echo 4444;; honeycomb) echo 333333;; esac; }

echo "== 1. check_cw on certs/"
for c in certs/*.cert; do n=$(basename "$c" .cert); t=${n%%-*}; arg=; case $n in *plain) arg=plain;; esac
  printf '%-28s ' "$n"; build/check_cw lattices/$t.txt $(faces $t) "$c" $TH $arg 2>&1 | grep -E 'ACCEPTED|REJECTED|MISS|NOT' | tail -1
done

echo "== 2. independent checker on certs/"
python3 independent/lat.py lattices build/L > build/lat.out || { cat build/lat.out; exit 1; }
tail -1 build/lat.out
for c in certs/*.cert; do n=$(basename "$c" .cert); t=${n%%-*}; m=full; case $n in *plain) m=plain;; esac
  printf '%-28s ' "$n"; build/chk build/L/$t.lat "$c" $m $TH 2>&1 | grep -E 'ACCEPTED|REJECTED' | tail -1
done

echo "== 3. damaged certificate"
python3 check_small.py --corrupt certs/D33434-milestone.cert build/bad.cert
printf 'check_cw:    '; build/check_cw lattices/D33434.txt 33434 build/bad.cert $TH 2>&1 | grep -E 'ACCEPTED|REJECTED' | tail -1
printf 'independent: '; build/chk build/L/D33434.lat build/bad.cert full $TH 2>&1 | grep -E 'ACCEPTED|REJECTED' | tail -1

echo "== 4. lower bounds from the stored bridge counts"
for f in lower/*.fwd; do b=${f%.fwd}; N=${b##*-N}
  printf '%-14s ' "$(basename $b)"; python3 lower_bound.py bound $N $b.fwd $b.rev 2>&1 | tail -1
done

rm -rf build
