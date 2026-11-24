#!/bin/zsh
p=$1; leaf=$(printf "n%04d" $((p+39)))
out=~/wyclif/text/civ-dom-1/foot_tess/$(printf "p%03d" $p)
[ -s $out.tsv ] || tesseract ~/wyclif/text/civ-dom-1/raw/leaves/$leaf.jpg $out -l lat+eng --psm 3 tsv >/dev/null 2>&1
