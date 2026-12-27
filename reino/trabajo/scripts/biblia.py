#!/usr/bin/env python3
"""RVR1960 desde el PDF propio (libros-referencia4), sin internet.
biblia.py "Mateo 5:5" "Bienaventurados los mansos" "heredad"   -> recorta el texto exacto entre ambas frases y lo guarda en biblia/rvr.json
biblia.py --buscar "frase"                                      -> muestra el contexto"""
import json,os,re,sys
V=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
TXT=os.environ.get('MEGA_TXT','/home/claude/pages')
def texto():
    out=[]
    for p in json.load(open(f'{TXT}/rvr1960.json')):
        for l in p.replace('ĳ','ij').split('\n'):
            s=l.strip()
            if not s or re.match(r'^[\d.,–\- ]+$',s) or re.match(r'^\d+\. \d.*\d$',s): continue
            out.append(s)
    t='\n'.join(out); t=re.sub(r'(?<=[a-záéíóúñ])-[ \d,]*\n[\d, ]*(?=[a-záéíóúñ])','',t)
    t=re.sub(r'\b\d+\b,?',' ',t); return re.sub(r'\s+',' ',t)
if __name__=='__main__':
    T=texto(); a=sys.argv[1:]
    if a[0]=='--buscar':
        for m in list(re.finditer(re.escape(a[1]),T,re.I))[:6]: print('…',T[max(0,m.start()-200):m.end()+300],'…\n')
    else:
        ref,ini,fin=a; i=T.find(ini); j=T.find(fin,i)
        if i<0 or j<0 or j-i>900: sys.exit('no encontrado; usar --buscar')
        v=T[i:j+len(fin)]; f=f'{V}/biblia/rvr.json'; import fcntl; lk=open('/tmp/rvr.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX); d=json.load(open(f)); d[ref]=v
        json.dump(d,open(f,'w'),ensure_ascii=False,indent=0); print(ref,'=>',v)
