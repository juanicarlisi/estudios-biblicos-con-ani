#!/usr/bin/env python3
"""Índice de pasajes sobre el Reino → textos/indice.json (correr desde reino/trabajo)."""
import glob,collections,os,json,sys,re,urllib.parse
sys.path.insert(0,'scripts'); import rvr
names=['Mateo','Marcos','Lucas','Juan','Hechos','Romanos','1 Corintios','2 Corintios','Gálatas','Efesios','Filipenses','Colosenses','1 Tesalonicenses','2 Tesalonicenses','1 Timoteo','2 Timoteo','Tito','Filemón','Hebreos','Santiago','1 Pedro','2 Pedro','1 Juan','2 Juan','3 Juan','Judas','Apocalipsis']
nt=collections.defaultdict(list)
for f in sorted(glob.glob('/home/claude/pages/strong/gnt/*.txt')):
    n=int(os.path.basename(f)[:2])-61
    for l in open(f,encoding='utf-8'):
        p=l.split()
        if p[-1]=='βασιλεία':
            r=(int(p[0][2:4]),int(p[0][4:6]))
            if r not in nt[n]: nt[n].append(r)
otros={'Mateo':'4:8 12:25 12:26 24:7','Marcos':'3:24 6:23 13:8','Lucas':'4:5 11:17 11:18 19:12 19:15 21:10','Hebreos':'11:33','Apocalipsis':'16:10 17:12 17:17 17:18'}
def a(libro,ref):
    u='https://www.biblegateway.com/passage/?search='+urllib.parse.quote(f'{libro} {ref}')+'&version=RVR1960'
    return f'<a href="{u}" target="_blank" rel="noopener">{ref}</a>'
def junta(refs):
    por=collections.OrderedDict()
    for c,v in refs: por.setdefault(c,[]).append(v)
    out=[]
    for c,vs in por.items():
        i=0
        while i<len(vs):
            j=i
            while j+1<len(vs) and vs[j+1]==vs[j]+1: j+=1
            out.append(f'{c}:{vs[i]}' + (f'-{vs[j]}' if j>i else '')); i=j+1
    return out
h='<p>Primero, el Nuevo Testamento: <strong>todos</strong> los versículos donde el texto griego (SBLGNT) usa <em>basileía</em>, «reino». En algunos la Reina-Valera puede traducirlo de otro modo. Después, una selección del Antiguo Testamento, que no es completa. Cada referencia abre el texto en BibleGateway (RVR1960).</p><h2>Nuevo Testamento</h2>'
aparte=[]; total=0
for n in sorted(nt):
    ex={tuple(map(int,x.split(':'))) for x in otros.get(names[n],'').split()}
    si=[r for r in nt[n] if r not in ex]; no=[r for r in nt[n] if r in ex]; total+=len(si)
    if si: h+=f'<h3>{names[n]} ({len(si)})</h3><p>'+' · '.join(a(names[n],r) for r in junta(si))+'</p>'
    if no: aparte.append(f'<strong>{names[n]}</strong> '+' · '.join(a(names[n],r) for r in junta(no)))
h+='<h3>Donde «reino» habla de otros reinos</h3><p>'+'<br>'.join(aparte)+'</p>'
AT=[('Dios es Rey',[('Éxodo','15:18'),('Deuteronomio','33:5'),('1 Samuel','8:7'),('1 Samuel','12:12'),('1 Crónicas','29:10-12'),('Salmos','10:16'),('Salmos','22:28'),('Salmos','24:7-10'),('Salmos','29:10'),('Salmos','47:1-9'),('Salmos','93:1'),('Salmos','95:3'),('Salmos','96:10'),('Salmos','97:1'),('Salmos','99:1'),('Salmos','103:19'),('Salmos','145:11-13'),('Isaías','6:5'),('Isaías','33:22'),('Isaías','43:15'),('Isaías','52:7'),('Jeremías','10:7'),('Daniel','4:3'),('Daniel','4:34-35'),('Daniel','6:26'),('Abdías','1:21'),('Zacarías','14:9'),('Malaquías','1:14')]),
('El pueblo del Rey',[('Génesis','1:26-28'),('Génesis','17:6'),('Génesis','49:10'),('Éxodo','19:5-6'),('Números','24:17'),('2 Crónicas','13:8'),('1 Crónicas','28:5'),('Salmos','145:1')]),
('El Rey prometido',[('2 Samuel','7:12-16'),('Salmos','2:6-12'),('Salmos','45:6'),('Salmos','72:1-19'),('Salmos','89:3-4'),('Salmos','110:1-4'),('Salmos','132:11'),('Isaías','9:6-7'),('Isaías','11:1-10'),('Isaías','32:1'),('Jeremías','23:5-6'),('Ezequiel','34:23-24'),('Ezequiel','37:24'),('Miqueas','5:2'),('Zacarías','9:9')]),
('El Reino que viene',[('Isaías','2:2-4'),('Isaías','24:23'),('Isaías','65:17-25'),('Daniel','2:44'),('Daniel','7:13-14'),('Daniel','7:18'),('Daniel','7:27'),('Miqueas','4:1-7'),('Sofonías','3:15')])]
CODE={n:o for n,o in [('Éxodo','Exod'),('Deuteronomio','Deut'),('1 Samuel','1Sam'),('2 Samuel','2Sam'),('1 Crónicas','1Chr'),('2 Crónicas','2Chr'),('Salmos','Ps'),('Isaías','Isa'),('Jeremías','Jer'),('Daniel','Dan'),('Abdías','Obad'),('Zacarías','Zech'),('Malaquías','Mal'),('Génesis','Gen'),('Números','Num'),('Ezequiel','Ezek'),('Miqueas','Mic'),('Sofonías','Zeph')]}
for t,refs in AT:
    for l,r in refs:
        c,v=r.split(':'); vs=rvr.capitulo(l,CODE[l],int(c))
        for x in v.split('-'): assert int(x) in vs, (l,r)
h+='<h2>Antiguo Testamento (selección)</h2>'+''.join(f'<h3>{t}</h3><p>'+' · '.join(f'{l} '+a(l,r) for l,r in refs)+'</p>' for t,refs in AT)
json.dump({'ojo':'Herramientas','titulo':'Índice de pasajes sobre el Reino','html':h},open('textos/indice.json','w'),ensure_ascii=False)
print('NT del Reino:',total,' AT:',sum(len(r) for _,r in AT))
