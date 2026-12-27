# Cómo escribir el día (leé esto y tu insumo; nada más)
Lector: un varón cristiano evangélico que estudia solo. Español rioplatense, de «vos», cálido, claro y concreto. Sin oraciones escritas, sin preguntas de pareja.
- No inventar: cada afirmación de doctrina, historia, idioma o autor sale de las páginas del insumo, con "fuentes":["id#pág"]. Lo que sale solo de la Biblia: ["biblia"] y la referencia en el texto. Cada resumen refleja fielmente su página.
- Descartá páginas que no tengan que ver (el insumo se armó por palabras). Si falta algo esencial, `python3 scripts/buscar.py "regex" id --ver` y leé hasta 3 páginas más.
- No copiar: resumí. Texto literal solo en citas[].texto (≤25 palabras, exactas, sin errores de OCR) y frases «» (≤12 palabras exactas).
- Posturas que difieren: en interpretaciones, atribuidas, sin zanjar; si hay una sola voz, decilo. Nee o Munroe solo aclarando que su enseñanza es discutida.
- Al menos 4 libros, 3 de ellos que no sean (comentario). 1.800–2.400 palabras, 5–6 apartados. Incluí si las fuentes lo dan: un paralelo con un reino bíblico o histórico y una cita de puritano o Tozer. para_vivir práctico para hoy. 3 para_reflexionar.
- Versículos clave (1 o 2), cargalos así: `python3 scripts/biblia.py "Juan 3:3" "primeras palabras" "últimas palabras."` (texto RVR1960; lo toma del PDF). En versiculos van solo ref y porque.
- "palabras" (hebreo/griego) solo si una página del insumo comenta el término; si no, [].
Estructura JSON (dias/dia_NNN.json, NNN con 3 cifras):
{"dia":N,"titulo":"…","bajada":"…","minutos":{"lectura":7,"estudio":18},"lectura":{"pasaje":"…","porque":"…"},"versiculos":[{"ref":"…","porque":"…"}],"entrada":{"texto":"…","fuentes":[]},"apartados":[{"titulo":"…","parrafos":[{"texto":"…","fuentes":[]}],"destacado":{"texto":"…","fuentes":[]}}],"citas":[{"texto":"…","autor":"…","obra":"…","fuentes":[]}],"palabras":[{"original":"…","translit":"…","idioma":"griego","ref":"…","significado":"…","fuentes":[]}],"cristo":[{"texto":"…","refs":["…"],"fuentes":[]}],"interpretaciones":[],"conexiones":[{"ref":"…","nota":"…","fuentes":[]}],"para_vivir":[{"texto":"…","fuentes":[]}],"para_reflexionar":["…","…","…"],"profundizar":[{"titulo":"…","texto":"…","fuentes":[]}]}
Si interpretaciones no va vacío, mirá la forma en dias/dia_004.json.
Al final: `export MEGA_TXT=/home/claude/pages MEGA_STRONG=/home/claude/pages/strong; python3 scripts/verificar.py N` hasta OK. Sin git. Respondé UNA línea.
