#!/bin/bash
# cerrar.sh "mensaje": verifica todo, reconstruye, guarda en el repo y deja la página lista para el artefacto
cd /home/claude/estudios-biblicos-con-ani/reino || exit 1
export MEGA_TXT=/home/claude/pages MEGA_STRONG=/home/claude/pages/strong
(cd trabajo && for f in dias/dia_*.json; do n=${f#dias/dia_}; n=${n%.json}; echo $((10#$n)); done | xargs python3 scripts/verificar.py) > /tmp/ver.txt 2>&1
echo "OK: $(grep -c ': OK' /tmp/ver.txt)  total días: $(ls trabajo/dias/*.json | wc -l)"; grep -v ': OK' /tmp/ver.txt | head -20
python3 app/construir.py | tail -1 && python3 app/construir.py /home/claude/reino-artefacto.html --artefacto | tail -1
{ printf '<!DOCTYPE html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'; cat /home/claude/reino-artefacto.html; } > /home/claude/pub/index.html
ls -l /home/claude/pub/index.html | awk '{print "bytes",$5}'
mkdir -p trabajo/herramientas && cp /home/claude/reino-herr/*.{py,md,sh} trabajo/herramientas/
find . -name __pycache__ -exec rm -rf {} +; cd ..; git add reino && git commit -qm "$1" && git push -q origin reino-de-dios 2>&1 | grep -v remote; git log --oneline -1
