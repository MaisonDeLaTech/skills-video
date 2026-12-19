# Génère la galerie de test des blocs short-bleu (une scène de 3,5 s par bloc)
# Usage : python tools/short_bleu/blocks/build_gallery.py   → herk-edit-kit/video-projects/short-bleu-blocs
import os, shutil, json
KIT = os.path.expanduser("~/herk-edit-kit/video-projects")
SRC = KIT + "/monteur-ia"; DST = KIT + "/short-bleu-blocs"
BL = os.path.dirname(os.path.abspath(__file__))
os.makedirs(DST + "/assets", exist_ok=True)
for f in ["gsap.min.js", "head.png", "claude.png"]:
    shutil.copy(SRC + "/assets/" + f, DST + "/assets/" + f)
if not os.path.exists(DST + "/assets/fonts"):
    shutil.copytree(SRC + "/assets/fonts", DST + "/assets/fonts")
for f in ["blocks.js", "blocks.css"]:
    shutil.copy(BL + "/" + f, DST + "/assets/" + f)
shutil.copy(SRC + "/hyperframes.json", DST + "/hyperframes.json")
# rushs de test (sprites make_clip_sprite.py) : skills-video/.tmp/short_bleu_rush/*.webp, sinon place-holder « RUSH »
RUSH = os.path.join(BL, "..", "..", "..", ".tmp", "short_bleu_rush")
HAS = os.path.isdir(RUSH)
if HAS:
    for f in os.listdir(RUSH):
        shutil.copy(os.path.join(RUSH, f), DST + "/assets/" + f)
json.dump({"id": "short-bleu-blocs", "name": "short-bleu-blocs", "width": 1080, "height": 1920, "fps": 30},
          open(DST + "/meta.json", "w"), indent=2)

D = [  # (nom, code JS ; T = début de scène, H = sélecteur de l'hôte)
("title + chapter", "MB.chapter(H,T,{n:1,label:'Ton espace de travail',right:'01 / 08'});MB.title(H,T+.3,{l1:'Un dossier.',l2:'Trois maisons.',top:300});"),
("strike / highlight / select", "MB.title(H,T,{l1:'Enfermé derrière',l2:'une formation.',top:300});MB.strike(H+' .l2',T+1.2,{color:'#2F66F0'});MB.pill(H,T+.2,{html:'<span id=hlw>Black Friday</span>',cls:'soft',y:900,center:true});MB.highlight('#hlw',T+1.4);MB.select(H+' .l1',T+2);"),
("type / stream / morph", "MB.win(H,T,{x:130,y:520,title:'Claude',html:'<div id=tq style=\"font-size:34px;min-height:50px\"></div><div id=ts style=\"font-size:28px;color:#6B6F78;margin-top:24px;min-height:120px\"></div>'});MB.type('#tq',T+.4,{text:'Quelle est la façon la plus simple ?',dur:1});MB.stream('#ts',T+1.5,{text:'La plus réaliste est de lancer un compte sans visage, avec un look rétro.',dur:1.2});MB.pill(H,T,{html:'<span id=mw style=\"font-size:80px;font-weight:900\">HEURES.</span>',cls:'soft',y:1300,center:true});MB.morph('#mw',T+1.6,{to:'MINUTES.',color:'#2F66F0'});"),
("circleText / bigWord", "MB.circleText(H,T,{x:540,y:700,r:220,text:'UN ENDPOINT · 34 FOURNISSEURS · OPEN SOURCE · GRATUIT · ',dur:3.4,turns:.5});MB.bigWord(H,T+.6,{pre:'Commente',word:'EDITOR',sub:'Reçois les 3 prompts.',top:1150});"),
("counter / roller", "MB.pill(H,T,{html:'<b id=cn1 style=\"font-size:44px\"></b><span>abonnés</span>',cls:'soft',y:500,center:true});MB.counter('#cn1',T+.2,{from:15793,to:16401,dur:1.5});MB.roller(H,T+.5,{to:7000000000,size:96,x:130,y:900,color:'#2F66F0'});"),
("ring / bar / chart", "MB.ring(H,T,{x:465,y:330,from:30,to:27,dur:3});MB.bar(H,T+.3,{x:140,y:620,w:800,dur:2});MB.chart(H,T+.3,{x:230,y:800,vals:[3,4,4,5,6,6,7,8,9,10],burn:T+2.2});"),
("curve / gauge / clock", "MB.curve(H,T,{x:220,y:300,goalLabel:'10K',dur:2});MB.gauge(H,T,{x:300,y:760,label:'Portée nouveaux',from:92,to:4,t2:T+.6,dur:1.6});MB.clock(H,T+.2,{x:430,y:1080,dur:2.4});"),
("pill / tags / stamp", "MB.tags(H,[{t:T,html:'🎭 Sans visage',y:500,x:150,cls:'soft'},{t:T+.3,html:'🎮 Look PS2',y:600,x:420,cls:'soft'},{t:T+.6,html:'✦ Fait avec l\\'IA',y:700,x:250,cls:'soft'}]);MB.stamp(H,T+1.2,{text:'FAKE',x:340,y:1000});MB.stamp(H,T+1.9,{text:'REAL',x:520,y:1250,color:'#22A35A',rot:6});"),
("toggle / checklist", "MB.toggle(H,T,{x:480,y:360,on:T+.6});MB.checklist(H,T+.2,{x:190,y:600,head:'Ma checklist',items:['Statut du compte','Faux abonnés','Partage Facebook'],at:[T+1,T+1.6,T+2.2]});"),
("lock / choice", "MB.lock(H,T,{x:220,y:380,title:'La partie que tout le monde saute',warn:'la plupart sautent ça',unlock:T+2.3});MB.choice(H,T+.6,{x:210,y:1000,q:'Revenir au montage manuel ?',sub:'Timelines, keyframes, exports de 4 h.',no:'Revenir',yes:'Garder Claude ✦',click:T+1.8});"),
("cursor / ripple", "MB.pill(H,T,{html:'Créer la tâche',y:900,x:600});MB.cursor(H,[{t:T,x:200,y:500},{t:T+1.2,x:680,y:905,click:true},{t:T+2.2,x:300,y:1300}],{img:'assets/head.png'});"),
("drag / badge", "const c=MB.pill(H,T,{html:'📄 notes.md',cls:'soft',y:500,x:150});MB.drag(c,T+.5,{x:400,y:0});MB.badge(H,T+.3,{name:'Claude',role:'Monteur vidéo perso',by:'Embauché par @mtech',y:820});"),
("dock / fileDrop", "MB.dock(H,T,{y:380,icons:[{html:'Pr',eject:T+.8},{html:'✂',eject:T+1.3},{html:'<img src=assets/claude.png style=width:70px>'}]});MB.fileDrop(H,T+.4,{x:230,y:900,file:'skill.md',drop:T+1.5});"),
("form / download", "MB.form(H,T,{x:160,y:380,head:'CONTENU / REBUILD',rows:[{k:'Sujet',from:'Sujet de référence',to:'Ton sujet',t:T+.8},{k:'Accroche',from:'Accroche originale',to:'Ta propre accroche',t:T+1.3},{k:'Voix',from:'Voix de référence',to:'Ta voix',t:T+1.8}]});MB.download(H,T+.4,{x:280,y:1100,label:'Claude pour ordinateur',dur:1.4});"),
("generate / scan / scores", "MB.generate(H,T,{x:190,y:300,title:'Génération du reel…',dur:2.3});const g=MB.mk(H,[1,2,3,4,5,6].map(i=>'<div class=\"tile gi\" style=\"display:inline-flex;margin:10px;width:180px;height:180px;font-size:40px;position:relative\">'+i+'</div>').join(''),'left:200px;top:1000px;width:700px');MB.show(g,T+.2,'fade');MB.scan(H+' .gi',T+.5,{step:.3});MB.scores(H+' .gi',T+2.4,{vals:[7.9,4.1,8.6,5.2,6.8,3.6],step:.08});"),
("tree + packets", "MB.tree(H,T,{y:520,root:'<img src=assets/claude.png style=width:120px>',nodes:['Gemini','Qwen','DeepSeek','Perplexity','Chrome'].map(n=>'<div class=\"mb-pill soft\" style=\"font-size:22px;padding:10px 16px\">'+n+'</div>'),packets:[{t:T+1.6,to:0,n:3,label:'req '}]});"),
("crowd / calendar", "MB.crowd(H,T,{x:200,y:330,cols:12,rows:5,fill:1,split:{t:T+1.6,yes:22}});MB.calendar(H,T+.4,{y:1200,step:.6});"),
("carousel / fan", "MB.carousel(H,T,{y:360,cw:380,ch:500,step:.7,cards:['Original','Futuriste','Collage','Motion','Ciné'].map((n,i)=>'<div style=\"height:100%;display:flex;align-items:flex-end;justify-content:center;padding:30px;background:'+['#fff','#0D1B4C','#FFE7D6','#2F66F0','#3A2A1E'][i]+';color:'+(i==0||i==2?'#111':'#fff')+';font-size:34px;font-weight:700\">'+n+'</div>'),fan:T+2.9});"),
("stack / flip / wave", "MB.stack(H,T,{y:300,layers:['Base de style','Playbook mouvement','Contrôle qualité'],hi:1});MB.flip(H,T+.8,{x:150,y:1000,front:'<b style=font-size:60px>✋</b>',back:'<b style=font-size:60px;color:#22A35A>✓</b>',at:T+1.8});MB.wave(H,T+.5,{x:500,y:1080,n:26,dur:2.8});"),
("term / phone", "MB.term(H,T,{x:130,y:280,w:820,lines:[{t:T+.3,kind:'cmd',text:'npx freellmapi'},{t:T+1.3,kind:'ok',text:'✓ en route sur localhost:3001'}]});MB.phone(H,T+.4,{x:330,y:820,scale:.95,screens:[{t:T+.5,html:'<div style=\"padding:60px 30px;font-size:34px;font-weight:700\">Connecteurs</div>'},{t:T+1.8,html:'<div style=\"padding:60px 30px;font-size:34px;font-weight:700;color:#22A35A\">✓ Connecté</div>'}]});"),
("priceFree / cost", "MB.priceFree(H,T,{x:180,y:380,at:T+1});MB.cost(H,T+.3,{x:230,y:800,from:11,to:26.5,dur:1.6,flip:T+2.1});"),
("comment / keys / dm", "MB.comment(H,T,{y:350,word:'EDITOR',at:T+.4,dur:.7});MB.keys(H,T+.3,{y:760,word:'EDIT'});MB.dm(H,T+1.8,{y:1150,name:'@mtech',text:'t\\'a envoyé le guide 📩'});"),
("follow / sheets", "MB.follow(H,T,{y:420,name:'@mtech',sub:'Agence IA · Maison de la tech',from:16400,to:16401,click:T+1.2});MB.sheets(H,T+.6,{y:1150,items:[{n:'01',label:'SETUP'},{n:'02',label:'PROMPTS'},{n:'03',label:'LIENS'}]});"),
("vitrine", "MB.vitrine(H,T,{y:300,items:['Orbite','Mur canapé','Monde UI','Cadre cassé','Zoom numérique','Mockup téléphone','Checklist','Mur de unes','Zoom traversant','Graphique','Recul','Fond vert'],at:[T+.3,T+.8,T+1.3,T+1.8,T+2.3]});"),
("stepper / segments / tabs / toggles", "MB.stepper(H,T,{y:350,labels:['Split','Feed','Trial','Stories'],at:[T+.3,T+1,T+1.7,T+2.4]});MB.segments(H,T,{y:620,n:5,at:[[T,T+.7],[T+.7,T+1.4],[T+1.4,T+2.1]]});MB.tabs(H,T,{y:800,labels:['TROUVER','PLACER','VÉRIFIER'],at:[T+.2,T+1.2,T+2.2]});MB.toggles(H,T,{y:1050,n:6,at:[T+.4,T+.8,T+1.2,T+1.6,T+2,T+2.4]});"),
("viewfinder / chapPill / numlist", "MB.viewfinder(H,T,{sub:'4 STYLES · 1 CAMÉRA · 0 LOGICIEL',h:900});MB.title(H,T+.3,{l1:'4 styles de montage',l2:'tous faits par Claude',top:330,underline:false});MB.chapPill(H,T+1.6,{n:4,i:2,label:'PHONE MOCK-UP',credit:'Source : rush de test',y:1080});MB.numlist(H,T+1.8,{y:1220,items:['UI world','Phone mock-up','Frame break'],at:[T+1.9,T+2.2,T+2.5]});"),
("editorUI + cursor (style 1)", "MB.chapPill(H,T,{n:4,i:1,label:'UI WORLD',credit:'Source : rush de test'});const ed=MB.editorUI(H,T,{x:90,y:330,clip:R45,click:T+2.2,play:3.4});const p=MB.pos(ed.querySelector('.rd'),H,-6,-6);MB.cursor(H,[{t:T+.6,x:800,y:1400},{t:T+2.2,x:p.x,y:p.y,click:true}]);"),
("phoneClip / frameBreak (styles 2-3)", "MB.phoneClip(H,T,{x:50,y:320,w:360,clip:R45,caption:'téléphone',play:3.4});MB.frameBreak(H,T+.2,{x:470,y:520,w:560,h:600,clip:RSQ,cutout:RSQC,at:T+1.4,play:3.2});"),
("chartClip / punch (style 4)", "MB.chartClip(H,T,{x:90,y:330,clip:R45,to:340,play:3.4});MB.punch(H,T+2.3,{text:'[Zéro] logiciel de montage'});"),
("ctaWord", "MB.ctaWord(H,T+.3,{word:'STYLE',handle:'@mtech',click:T+2.4,y:420});"),
("world + rig (passages, zooms, mascotte)", "const W=MB.world(H,{w:3*1080+2*160,h:2*1920+160});const F=[0,1,2,3,4,5].map(k=>MB.frame(W,{x:(k%3)*1240,y:Math.floor(k/3)*2080,dark:k==5,html:'<div style=\\\"position:absolute;left:0;right:0;top:500px;text-align:center;font-size:200px;font-weight:900;color:'+(k==5?'#fff':'#121418')+'\\\">0'+(k+1)+'</div>'}));const hd=MB.mk(H,'<div style=\\\"width:100%;height:100%;border-radius:50%;background:#fff center/80% no-repeat url(assets/head.png);border:3px solid #1B1D22\\\"></div>','left:40px;top:1420px;width:130px;height:130px;z-index:30');MB.show(hd,T,'none');const cam=MB.rig(W,{head:hd,side:'left',start:{to:F[0]}});cam.go(T+.3,{to:F[3],side:'left',rot:-5,dip:.15,dur:1});cam.go(T+1.5,{to:F[4],side:'right',rot:5,dip:.15,dur:1});cam.fit(T+2.6,{dur:.8});"),
("wipe / ball / night / ray", "MB.title(H,T,{l1:'Transitions',l2:'damier, boule, nuit.',top:600});MB.wipe(H,T+.4);MB.night(H,T+1.4);MB.ball(H,T+1.2);MB.ray(H,T+2.2);"),
]
DUR = 3.5; total = DUR * len(D)
scenes = "".join(f'<div id="d{i}" class="scene clip" data-start="{i*DUR}" data-duration="{DUR}" data-track-index="1"><div class="glab">{i+1:02d} · {n}</div></div>\n' for i, (n, _) in enumerate(D))
RJS = '{src:"assets/%s.webp",cols:%d,rows:5,n:29,fps:12}'
RUSHJS = "const R45=%s,RSQ=%s,RSQC=%s;\n" % ((RJS % ("rush45", 7), RJS % ("rushsq", 6), RJS % ("rushsq_cut", 6)) if HAS else ("null",) * 3)
code = RUSHJS + "\n".join(f"{{const T={i*DUR},H='#d{i}';{c}}}" for i, (_, c) in enumerate(D))
CSS = """@font-face{font-family:"Inter";src:url("assets/fonts/Inter-Var.woff2") format("woff2");font-weight:100 900}
@font-face{font-family:"JBM";src:url("assets/fonts/JetBrainsMono.woff2") format("woff2");font-weight:100 800}
@font-face{font-family:"ISerif";src:url("assets/fonts/InstrumentSerif.woff2") format("woff2");font-weight:400}
:root{--blue:#2F66F0;--ink:#121418;--gray:#8C9099;--line:#E6E7EC;--soft:#EEF2FD}
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Inter,sans-serif;color:var(--ink)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff}
.grid{position:absolute;inset:-60px;background-image:linear-gradient(#DADADD 2px,transparent 2px),linear-gradient(90deg,#DADADD 2px,transparent 2px);background-size:72px 72px}
.scene{position:absolute;inset:0}
.tile{width:130px;height:130px;border-radius:30px;background:#fff;border:1.5px solid #E4E6EB;box-shadow:0 14px 30px rgba(25,35,80,.08);display:flex;align-items:center;justify-content:center}
.glab{position:absolute;left:40px;bottom:60px;font-family:JBM;font-size:30px;font-weight:700;color:#fff;background:#111;padding:10px 20px;border-radius:10px;z-index:99}"""
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Blocs short-bleu</title>
<script src="assets/gsap.min.js"></script>
<style>
{CSS}
</style><link rel="stylesheet" href="assets/blocks.css"></head><body>
<div id="root" data-composition-id="short-bleu-blocs" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
<div id="bgl" class="clip" data-start="0" data-duration="{total}" data-track-index="0"><div class="grid"></div></div>
{scenes}</div>
<script src="assets/blocks.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});const MB=MBlocks(tl);
{code}
tl.set({{}},{{}},{total});
window.__timelines=window.__timelines||{{}};window.__timelines['short-bleu-blocs']=tl;
</script></body></html>'''
open(DST + "/index.html", "w", encoding="utf-8").write(html)
print(len(D), "blocs,", total, "s ->", DST)
