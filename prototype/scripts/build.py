import json, base64, sys
import os
R=os.path.dirname(os.path.abspath(__file__))+'/../'
W=R; F=R+'../node_modules/@fontsource/'
t=open(W+'src/template.html').read()
fonts=''
for fam,pkg,ws in [('Montserrat','montserrat',[400,500,600,700,800])]:
    for w in ws:
        b=base64.b64encode(open(f'{F}{pkg}/files/{fam.lower()}-latin-{w}-normal.woff2','rb').read()).decode()
        fonts+=f'@font-face{{font-family:"{fam}";font-weight:{w};font-style:normal;font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}\n'
words="Nos meilleurs clients nous viennent de nos clients.".split()
quote=' '.join(f'<span class="w" style="--i:{i*8}">{w}</span>'.replace('--i:'+str(i*8),'--i:'+str(i)) for i,w in enumerate(words))
quote=quote.replace('calc(var(--i) * 9%)','')
steps=[("Créer ou reprendre","Création et reprise","Prévisionnel, choix du statut, formalités, financement, puis un accompagnement pendant la première année."),
("Tenir vos comptes","Comptabilité et fiscalité","Vos comptes à jour, dans les délais, sans vous déranger inutilement."),
("Embaucher et payer","Social, paie et RH","Bulletins, DSN, contrats et procédures, sur une trentaine de conventions collectives."),
("Piloter","Pilotage et conseil","Tableaux de bord, coût de revient, marge : vos chiffres éclairent vos décisions."),
("Sécuriser","Juridique","Approbation des comptes, modification des statuts, transfert de siège : vos obligations tenues."),
("Certifier","Commissariat aux comptes","Une mission légale menée avec indépendance et rigueur.")]
S=''.join(f'<article class="step" style="--i:{i}"><div class="n" aria-hidden="true">{i+1:02d}</div><h3>{a}</h3><p>{c}</p><span class="tag">{b}</span></article>' for i,(a,b,c) in enumerate(steps))
ico={'Proximité':'<path d="M12 21s-7-6.2-7-11a7 7 0 1 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
'Rigueur':'<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>',
'Réactivité':'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M9 2h6"/>',
'Écoute':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'}
vals=[("Proximité","Un interlocuteur dédié, nommé, joignable. Deux bureaux, et un expert-comptable qui reste disponible."),
("Rigueur","Des délais tenus, des comptes fiables, une veille fiscale et sociale permanente."),
("Réactivité","Nous répondons vite et clairement, et nous vous alertons quand votre trésorerie, votre chiffre d'affaires ou vos impayés bougent."),
("Écoute","Le premier rendez-vous part de votre projet. Nous parlons simplement, sans jargon, et chaque chiffre est relié à une décision.")]
V=''.join(f'<article class="vcard" style="--i:{i}"><div class="ico"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#3398b3" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ico[n]}</svg></div><div><h3>{n}</h3><p>{d}</p></div></article>' for i,(n,d) in enumerate(vals))
sil='<svg width="40%" viewBox="0 0 24 24" fill="none" stroke="#1f6b80" stroke-width="1.5"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>'
FA=''.join(f'<div class="face" style="--i:{i}">{sil}</div>' for i in range(20))
m=json.load(open(W+'data/bretagne.json'))
mp=f'<svg class="map reveal" viewBox="-10 -10 {m["W"]+20} {m["H"]+20}" role="img" aria-labelledby="map-t"><title id="map-t">Carte de la Bretagne : les bureaux APC de Saint-Grégoire et de Dol-de-Bretagne, en Ille-et-Vilaine.</title>'
for c,d in m['paths']:
    mp+=f'<path class="dep{" dep35" if c=="35" else ""}" d="{d}"/>'
for c,(x,y) in m['labels'].items():
    mp+=f'<text class="lbl" x="{x:.0f}" y="{y:.0f}" text-anchor="middle">{m["names"][c]}</text>'
rx,ry=m['pts']['rennes']; sx,sy=m['pts']['stmalo']
mp+=f'<circle class="city" cx="{rx:.1f}" cy="{ry:.1f}" r="3.5"/><text class="lbl" x="{rx-10:.0f}" y="{ry+20:.0f}" text-anchor="end">Rennes</text>'
mp+=f'<circle class="city" cx="{sx:.1f}" cy="{sy:.1f}" r="3.5"/><text class="lbl" x="{sx-10:.0f}" y="{sy-8:.0f}" text-anchor="end">Saint-Malo</text>'
for cls,key,name,anchor in [('p1','sg','Saint-Grégoire','bureau-saint-gregoire'),('p2','dol','Dol-de-Bretagne','bureau-dol-de-bretagne')]:
    x,y=m['pts'][key]
    mp+=f'<circle class="halo" cx="{x:.1f}" cy="{y:.1f}" r="34"/>'
    mp+=f'<a href="#{anchor}" class="pin {cls}" aria-label="Bureau de {name}"><path d="M{x:.1f},{y:.1f} c-9,-12 -14,-19 -14,-26 a14,14 0 1 1 28,0 c0,7 -5,14 -14,26z"/><circle cx="{x:.1f}" cy="{y-26:.1f}" r="5" fill="#fff"/><text x="{x+20:.0f}" y="{y-18:.0f}">{name}</text></a>'
x1,y1=m['pts']['sg']; x2,y2=m['pts']['dol']
mp=mp.replace('<circle class="halo"',f'<path class="route" pathLength="1" d="M{x1:.1f},{y1-26:.1f} Q{x1-60:.1f},{(y1+y2)/2:.1f} {x2:.1f},{y2-26:.1f}" fill="none" stroke="#1f6b80" stroke-width="2" stroke-dasharray="1" stroke-linecap="round"/><circle class="halo"',1)
mp+='</svg>'
import html as _h
idx=0; h1=''
for wi,word in enumerate(['APC','Expertise','Comptable']):
    letters=''.join(f'<span class="l" style="--i:{idx+k}">{c}</span>' for k,c in enumerate(word)); idx+=len(word)
    h1+=(f'<span aria-hidden="true" style="white-space:nowrap{";color:var(--apc-blue)" if wi==0 else ""}">{letters}</span>')+(' ' if wi<2 else '')
chk='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1f6b80" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>'
t=t.replace('{{FONTS}}',fonts).replace('{{QUOTE}}',quote).replace('{{STEPS}}',S).replace('{{VALUES}}',V).replace('{{FACES}}',FA).replace('{{MAP}}',mp).replace('{{CHECK}}',chk).replace('{{H1}}',h1)
t=t.replace('contain calc(var(--i) * 9%) contain calc(var(--i) * 9% + 12%)','contain calc(var(--i) * 8%) contain calc(var(--i) * 8% + 12%)')
open(sys.argv[1] if len(sys.argv)>1 else W+'index.html','w').write(t)
print(len(t))
