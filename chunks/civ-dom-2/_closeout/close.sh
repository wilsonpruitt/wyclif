#!/bin/zsh
# Coordinator: close a translated wave and open the next (run from repo root).
# close.sh W PREV_LEDGER_PREFIX "card line" "ids of W" "ids of W+1"
set -e
P=.venv/bin/python; D=chunks/civ-dom-2
for c in ${=4}; do grep -q 'status: translated' $D/wyc-civ-dom-2-$c.md || { echo "NOT TRANSLATED $c"; exit 1; }; grep -q '\[ENGLISH\]' $D/wyc-civ-dom-2-$c.md && { echo "GAP $c"; exit 1; }; done
$P $D/coord.py $1 $2 "$3"
$P $D/_connectives/extract.py $1 ${=4}
$P - $1 <<'PY'
import sys
p='chunks/civ-dom-2/WAVES.md'; s=open(p).read(); a=f'- [ ] W{sys.argv[1]}:'; assert a in s; open(p,'w').write(s.replace(a,a.replace('[ ]','[x]')))
PY
F=(); for c in ${=4}; do F+=($D/wyc-civ-dom-2-$c.md); done
$P scripts/w3/lint.py $F | tail -3
[[ -n "$5" ]] && $P $D/wave.py ${=5} | head -2
