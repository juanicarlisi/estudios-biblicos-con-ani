import json,os
A=os.path.dirname(os.path.abspath(__file__))
P={
"Qué es el Reino":"El Reino está entre ustedes|Lc 17:20-37;Arrepentíos, el Reino se acercó|Mr 1:14-20;Reino de Dios y reino de los cielos|Mt 19:23-30;Ya y todavía no|Mt 12:22-32;El misterio del Reino|Mr 4:1-20;Nacer de nuevo para verlo|Jn 3:1-21;Trasladados al Reino del Hijo|Col 1:9-23;Justicia, paz y gozo en el Espíritu|Ro 14:13-23",
"Dios es Rey":"El Creador y el mandato de gobernar|Gn 1-2;La rebelión y la primera promesa|Gn 3;Abraham: de ti saldrán reyes|Gn 12:1-9;17:1-8;Un reino de sacerdotes|Ex 19:1-8;Queremos un rey como las naciones|1 S 8;David y el pacto del trono|2 S 7;Jehová reina|Sal 93; 96-99;El Ungido y las naciones|Sal 2; 110;El Príncipe de paz|Is 9:1-7; 11:1-10;Uno como Hijo de hombre|Dn 7",
"Reinos de la Biblia y de la historia":"Babel: hagámonos un nombre|Gn 11:1-9;Egipto y Faraón|Ex 5-14;Saúl: reinar sin obedecer|1 S 13-15;David: conforme al corazón de Dios|1 S 16; 2 S 11-12;Salomón: gloria y corazón dividido|1 R 3-11;El reino partido y los buenos reyes|1 R 12; 2 R 18-23;Asiria: el orgullo del conquistador|Is 10; 36-37;Babilonia: Nabucodonosor humillado|Dn 4;La estatua y la piedra|Dn 2;Persia: Dios mueve a Ciro y a Ester|Esd 1; Est 4;Grecia y Roma: el mundo al que vino el Rey|Dn 8; Lc 2:1-14;Imperios de la historia y el Reino que no pasa|Sal 46; He 12:25-29",
"El Rey que no esperaban":"Anunciado como Rey en un pesebre|Lc 1:26-33; Mt 2;El desierto: rechazar los reinos del mundo|Mt 4:1-11;Quisieron hacerlo rey por la fuerza|Jn 6:1-15;Esperaban que liberara a Israel|Lc 19:11-44;Grande es el que sirve|Mr 10:35-45; Jn 13:1-17;Sometimiento: no se haga mi voluntad|Lc 22:39-53;Mi reino no es de este mundo|Jn 18:28-19:22;La corona, la cruz y la resurrección|Fil 2:5-11;Camino a Emaús|Lc 24:13-35;¿Restaurarás el reino en este tiempo?|Hch 1:1-11",
"El carácter del Reino":"Pobres en espíritu|Mt 5:1-3;Los que lloran|Mt 5:4;Los mansos heredarán la tierra|Mt 5:5; Sal 37;Aprended de mí: manso y humilde|Mt 11:25-30;Humildad: como niños|Mt 18:1-5; 1 P 5:5-7;Hambre y sed de justicia|Mt 5:6;Misericordiosos y de limpio corazón|Mt 5:7-8;Pacificadores y perseguidos|Mt 5:9-12;El fruto del Espíritu|Gá 5:13-26;Amor, gozo y paz|1 Co 13; Jn 15:1-17;Paciencia, benignidad y bondad|Col 3:12-17;Fe, mansedumbre y dominio propio|2 Ti 2:22-26; Tit 2:11-14;Perdonar como el Rey perdona|Mt 18:21-35;Sal y luz|Mt 5:13-16;Una justicia mayor|Mt 5:17-48;Amar a los enemigos|Lc 6:27-38",
"Vivir bajo el Rey":"El tesoro y la perla|Mt 13:44-52;Semilla de mostaza y levadura|Mt 13:31-33;Trigo y cizaña|Mt 13:24-43;Los talentos|Mt 25:14-30;Buscad primeramente el Reino|Mt 6:19-34;La puerta angosta y la roca|Mt 7:13-29;El gran mandamiento y el buen samaritano|Lc 10:25-37;El costo de seguir al Rey|Lc 9:57-62; 14:25-33",
"La oración del Rey":"Padre nuestro que estás en los cielos|Mt 6:5-9;Santificado sea tu nombre|Ez 36:22-28;Venga tu reino|Lc 11:1-13;Hágase tu voluntad|Ro 12:1-2;Pan, perdón y protección|Mt 6:11-13;Tuyo es el reino, el poder y la gloria|1 Cr 29:10-20",
"Pertenecemos a Él":"Hijos y herederos|Ro 8:12-30;Linaje escogido, real sacerdocio|1 P 2:4-17;Ciudadanos del cielo|Fil 3:17-4:9;La iglesia y las llaves del Reino|Mt 16:13-28;El poder del Reino y la guerra espiritual|Ef 6:10-20;Embajadores: el evangelio a las naciones|Mt 24:14; 28:16-20",
"La consumación":"Velad: las diez vírgenes|Mt 25:1-13;Las ovejas y los cabritos|Mt 25:31-46;Entregará el Reino al Padre|1 Co 15:20-28;El Rey de reyes|Ap 19:11-16;El reinado y el juicio: las posturas|Ap 20;Cielos nuevos y tierra nueva|Ap 21-22",
}
dias=[];n=0
for i,(parte,s) in enumerate(P.items(),1):
    items=[];
    for x in s.split(';'):
        if '|' in x: items.append(x.split('|'))
        else: items[-1][1]+=';'+x
    for t,l in items:
        n+=1; dias.append(dict(dia=n,ciclo=f'C{i}',serie=f'{i}.1',n=len([d for d in dias if d['ciclo']==f'C{i}'])+1,titulo=t,lectura=l))
json.dump(dias,open(A+'/plan.json','w'),ensure_ascii=False,indent=0)
json.dump({'ciclos':[{'n':i,'titulo':p,'series':[{'id':f'{i}.1','titulo':p}]} for i,p in enumerate(P,1)]},open(A+'/ciclos.json','w'),ensure_ascii=False)
print(n,[sum(d['ciclo']==f'C{i}' for d in dias) for i in range(1,10)])
