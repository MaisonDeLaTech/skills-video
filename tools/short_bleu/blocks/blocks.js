/* short-bleu · bibliothèque de blocs animés (tirés de 22 reels @mrcreates.ai)
   Usage dans index.html, après la création de `tl` :
     charger assets/blocks.css (balise link) et assets/blocks.js (balise script src), après gsap
     const MB = MBlocks(tl);
     MB.counter('#n', 3.2, {from:0, to:1284069, dur:1.5});
   Règles HyperFrames : tout passe par `tl` (timeline en pause), aucun hasard non déterministe,
   les valeurs affichées passent par drive()/tick() (setter) : jamais onUpdate, muet quand le moteur saute en arrière.
   `host` = sélecteur ou élément positionné (scene, rowc…) dans lequel le bloc est créé.
   Chaque fonction de création renvoie l'élément créé. Catalogue complet : .claude/skills/short-bleu/playbook/03-animations.md */
function MBlocks(tl){
  const $=s=>typeof s==='string'?document.querySelector(s):s;
  const $$=s=>typeof s==='string'?[...document.querySelectorAll(s)]:[...s];
  let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
  function mk(host,html,css='',cls=''){const d=document.createElement('div');d.className=('mb '+cls).trim();d.style.cssText=css;d.innerHTML=html;$(host).appendChild(d);return d;}
  const IN={
    pop:(e,t)=>tl.fromTo(e,{autoAlpha:0,scale:.6},{autoAlpha:1,scale:1,duration:.45,ease:'back.out(2)'},t),
    rise:(e,t)=>tl.fromTo(e,{autoAlpha:0,y:60},{autoAlpha:1,y:0,duration:.5,ease:'power3.out'},t),
    fade:(e,t)=>tl.fromTo(e,{autoAlpha:0},{autoAlpha:1,duration:.35},t),
    drop:(e,t)=>tl.fromTo(e,{autoAlpha:0,y:-260},{autoAlpha:1,y:0,duration:.7,ease:'bounce.out'},t),
    blur:(e,t)=>{tl.fromTo(e,{autoAlpha:0,y:30,filter:'blur(14px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.5,ease:'power3.out'},t);tl.set(e,{filter:'none'},t+.52)},
    card:(e,t)=>{tl.fromTo(e,{autoAlpha:0,x:-260,rotationY:-35,filter:'blur(10px)'},{autoAlpha:1,x:0,rotationY:0,filter:'blur(0px)',duration:.55,ease:'back.out(1.3)',transformPerspective:1400},t);tl.set(e,{filter:'none'},t+.56)},
    none:(e,t)=>tl.set(e,{autoAlpha:1},t)};
  const show=(e,t,k='pop')=>{(IN[k]||IN.pop)(e,t);return e};
  const hide=(e,t,d=.3)=>tl.to($(e),{autoAlpha:0,duration:d},t);
  const NB=' ';
  const ACC=()=>getComputedStyle(document.documentElement).getPropertyValue('--blue').trim()||'#2F66F0';
  function fmtN(v,o={}){const d=o.dec||0;let s;
    if(o.fmt==='k')s=(v/1000).toFixed(o.dec??1).replace('.',o.decSep||',')+'K';
    else if(o.fmt==='m')s=(v/1e6).toFixed(o.dec??1).replace('.',o.decSep||',')+'M';
    else if(o.fmt==='time'){const m=Math.floor(v/60),ss=Math.floor(v%60);s=m+':'+String(ss).padStart(2,'0')}
    else if(o.fmt==='hms'){const h=Math.floor(v/3600),m=Math.floor(v%3600/60),ss=Math.floor(v%60);s=h+':'+String(m).padStart(2,'0')+':'+String(ss).padStart(2,'0')}
    else{s=v.toFixed(d);const p=s.split('.');s=p[0].replace(/\B(?=(\d{3})+(?!\d))/g,o.sep??NB)+(p[1]?(o.decSep||',')+p[1]:'')}
    return (o.prefix||'')+s+(o.suffix||'');}
  /* tween d'un objet qui pilote un rendu : sûr en avant comme en arrière */
  function tick(t,dur,fn,ease='none'){let v=0;const o={};Object.defineProperty(o,'k',{get:()=>v,set:x=>{v=x;fn(x)},enumerable:true});
    tl.fromTo(o,{k:0},{k:1,duration:Math.max(dur,.001),ease,immediateRender:false},t);return o}
  /* drive : valeur from→to sur dur, rendue par fn(valeur). Passe par un setter (GSAP l'écrit à CHAQUE rendu, même quand le moteur
     saute en arrière en silence ; onUpdate, lui, est muet dans ce cas : tête, caméra et compteurs restaient figés). */
  function drive(t,dur,from,to,fn,ease='power2.out'){const s={v:from};fn(from);tick(t,dur,r=>{s.v=from+(to-from)*r;fn(s.v)},ease);return s}

  /* Centre d'un élément dans le repère d'un hôte, mesuré par offsets (insensible aux tweens en cours) — pour viser un bouton avec MB.cursor */
  function pos(sel,host,dx=0,dy=0){let el=$(sel);const h=$(host);let x=el.offsetWidth/2,y=el.offsetHeight/2;while(el&&el!==h){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return {x:x+dx,y:y+dy}}
  const MB={mk,show,hide,fmtN,drive,tick,pos,$,$$,

  /* ============ TEXTE ============ */
  /* Titre 2 lignes : sans noir + serif bleu souligné  (vidéos 10,12,14,16,18…) */
  title(host,t,o){const e=mk(host,`<div class="l1">${o.l1||''}</div><div class="l2">${o.l2||''}<u></u></div>`,`top:${o.top??150}px;${o.css||''}`,'mb-title');
    if(o.size)e.querySelector('.l1').style.fontSize=o.size+'px';
    tl.set(e,{autoAlpha:1},t);const l1=e.querySelector('.l1'),l2=e.querySelector('.l2'),u=e.querySelector('u');
    tl.fromTo(l1,{autoAlpha:0,y:24,filter:'blur(8px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.4,ease:'power3.out'},t);
    if(o.l2){const t2=t+(o.d2??.45);tl.fromTo(l2,{autoAlpha:0,y:24,filter:'blur(10px)'},{autoAlpha:1,y:0,filter:'blur(0px)',duration:.45,ease:'power3.out'},t2);
      tl.fromTo(u,{scaleX:0},{scaleX:o.underline===false?0:1,duration:.4,ease:'power2.out'},t2+.35)}
    if(o.out)hide(e,o.out);return e},
  /* Chapitre numéroté en haut à gauche (vidéo 16) ou pagination « MR / AI WORKFLOWS · 01/08 » (18,21,22) */
  chapter(host,t,o){const e=mk(host,`${o.n?`<b>${o.n}</b>`:''}<span>${o.label||''}</span>${o.right?`<span class="r">${o.right}</span>`:''}`,`top:${o.top??60}px;${o.css||''}`,'mb-chap');show(e,t,'fade');if(o.out)hide(e,o.out,.2);return e},
  /* Barré (mot ou carte) qui se dessine — « hours », « a course », « $0.80 », « client work » */
  strike(sel,t,o={}){const el=$(sel);el.classList.add('mb-strike');const i=document.createElement('i');if(o.color)i.style.background=o.color;if(o.h)i.style.height=o.h+'px';el.appendChild(i);
    tl.fromTo(i,{scaleX:0},{scaleX:1,duration:o.dur||.35,ease:'power2.inOut',immediateRender:false},t);if(o.dim!==false)tl.to(el,{opacity:.55,duration:.3},t+.3);return el},
  /* Surligneur fluo qui se dessine sous un mot (Black Friday, prompt surligné) */
  highlight(sel,t,o={}){const el=$(sel);el.classList.add('mb-hl');const i=document.createElement('i');if(o.color)i.style.background=o.color;el.prepend(i);
    tl.fromTo(i,{scaleX:0},{scaleX:1,duration:o.dur||.45,ease:'power2.out',immediateRender:false},t);return el},
  /* Cadre de sélection Figma avec 4 poignées autour d'un élément */
  select(sel,t,o={}){const el=$(sel);if(getComputedStyle(el).position==='static')el.style.position='relative';const p=o.pad??10;
    const b=document.createElement('div');b.className='mb-sel';b.style.cssText=`inset:-${p}px;opacity:0;visibility:hidden`;b.innerHTML='<s></s><s></s><s></s><s></s>';el.appendChild(b);
    tl.fromTo(b,{autoAlpha:0,scale:1.15},{autoAlpha:1,scale:1,duration:.3,ease:'power2.out'},t);if(o.out)hide(b,o.out,.2);return b},
  /* Frappe lettre par lettre (prompt, champ, nom) — dur = durée de la frappe, caret clignotant */
  type(sel,t,o){const el=$(sel),txt=o.text,base=o.keep?el.innerHTML:'';const c=o.caret===false?'':'<span class="mb-caret"></span>';
    drive(t,o.dur||txt.length*.045,0,txt.length,v=>{el.innerHTML=base+txt.slice(0,Math.round(v))+(v<txt.length?c:'')},'none');return el},
  /* Réponse en streaming, mot par mot */
  stream(sel,t,o){const el=$(sel),w=o.text.split(' ');drive(t,o.dur||w.length*.08,0,w.length,v=>{el.textContent=w.slice(0,Math.round(v)).join(' ')},'none');return el},
  /* Mot qui se transforme (HOURS. → MINUTES.) avec flou et changement de couleur */
  morph(sel,t,o){const el=$(sel);el.style.position='relative';el.style.display='inline-block';const old=el.innerHTML;
    el.innerHTML=`<span class="a">${old}</span><span class="b" style="position:absolute;left:50%;transform:translateX(-50%);top:0;white-space:nowrap;${o.color?'color:'+o.color:''}">${o.to}</span>`;
    const a=el.querySelector('.a'),b=el.querySelector('.b');gsap.set(b,{autoAlpha:0});
    tl.to(a,{autoAlpha:0,filter:'blur(10px)',y:-20,duration:.3},t);tl.fromTo(b,{autoAlpha:0,filter:'blur(10px)',y:20},{autoAlpha:1,filter:'blur(0px)',y:0,duration:.35,immediateRender:false},t+.15);return el},
  /* Texte circulaire qui tourne (SVG textPath) autour d'un logo — « ONE ENDPOINT · 34 PROVIDERS · » / tampon NOT REAL */
  circleText(host,t,o){const r=o.r||170,s=r*2+80,id='mbc'+Math.round(rnd()*1e6);
    const e=mk(host,`<svg width="${s}" height="${s}" viewBox="0 0 ${s} ${s}"><defs><path id="${id}" d="M ${s/2},${s/2} m -${r},0 a ${r},${r} 0 1,1 ${r*2},0 a ${r},${r} 0 1,1 -${r*2},0"/></defs><text font-family="JBM" font-size="${o.fs||26}" font-weight="700" letter-spacing="4" fill="${o.color||'#2F66F0'}"><textPath href="#${id}">${o.text}</textPath></text></svg>`,`left:${o.x}px;top:${o.y}px;width:${s}px;height:${s}px;margin:-${s/2}px 0 0 -${s/2}px`);
    show(e,t,'fade');tl.fromTo(e.querySelector('svg'),{rotation:0},{rotation:o.turns?360*o.turns:120,duration:o.dur||6,ease:'none',transformOrigin:'50% 50%'},t);if(o.out)hide(e,o.out);return e},
  /* Mot-clé géant + soulignement (CTA « Comment EDITOR ») */
  bigWord(host,t,o){const e=mk(host,`<div style="font-size:${o.fs||40}px;font-weight:650">${o.pre||''}</div><div class="w" style="font-size:${o.size||150}px;font-weight:800;color:var(--blue);letter-spacing:-3px;line-height:1">${o.word}</div><i style="display:block;height:6px;background:var(--blue);border-radius:3px;margin:6px auto 0;width:80%;transform-origin:left"></i>${o.sub?`<div style="font-size:30px;margin-top:22px;font-weight:600">${o.sub}</div>`:''}`,`left:0;right:0;top:${o.top??260}px;text-align:center`);
    show(e,t,'blur');tl.fromTo(e.querySelector('i'),{scaleX:0},{scaleX:1,duration:.4},t+.35);return e},

  /* ============ CHIFFRES ============ */
  /* Compteur dans un élément existant. fmt : int | k | m | time | hms ; prefix/suffix/dec */
  counter(sel,t,o){const el=$(sel);drive(t,o.dur||1.2,o.from||0,o.to,v=>{el.textContent=fmtN(v,o)},o.ease||'power2.out');return el},
  /* Compteur à rouleaux (machine à sous) — 7 000 000 000 */
  roller(host,t,o){const str=fmtN(o.to,o);const e=mk(host,'',`left:${o.x??0}px;top:${o.y??0}px;font-size:${o.size||120}px;color:${o.color||'var(--ink)'};${o.css||''}`,'mb-roll');
    [...str].forEach((ch,k)=>{const d=document.createElement('span');d.className='d';if(/\d/.test(ch)){const col=document.createElement('span');col.innerHTML=Array.from({length:20},(_,i)=>`<span>${i%10}</span>`).join('');d.appendChild(col);e.appendChild(d);
        tl.fromTo(col,{y:0},{y:-(10+ +ch)*(o.size||120),duration:(o.dur||1.6)+k*.06,ease:'power3.out',immediateRender:false},t)}else{d.textContent=ch;e.appendChild(d)}});
    show(e,t,'fade');return e},
  /* Anneau chrono qui décompte (« donne-moi 30 secondes ») : from→to secondes sur dur */
  ring(host,t,o){const sz=o.size||150,r=sz/2-10,c=2*Math.PI*r;const e=mk(host,`<svg class="mb-ring" width="${sz}" height="${sz}"><circle cx="${sz/2}" cy="${sz/2}" r="${r}" stroke="#E1E3E8"/><circle class="p" cx="${sz/2}" cy="${sz/2}" r="${r}" stroke="${o.color||'#2F66F0'}" stroke-linecap="round" transform="rotate(-90 ${sz/2} ${sz/2})" stroke-dasharray="${c}"/></svg><b style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:${sz*.26}px;font-weight:800;color:var(--blue)" class="mb-mono"></b>`,`left:${o.x}px;top:${o.y}px;width:${sz}px;height:${sz}px`);
    const p=e.querySelector('.p'),b=e.querySelector('b'),from=o.from??30,to=o.to??0;show(e,t,'pop');
    drive(t,o.dur||(from-to),from,to,v=>{p.style.strokeDashoffset=c*(1-v/from);b.textContent=o.fmt==='time'?fmtN(v,{fmt:'time'}):Math.ceil(v)},'none');
    return e},
  /* Barre de progression qui se remplit */
  bar(host,t,o){const e=mk(host,'<i></i>',`left:${o.x}px;top:${o.y}px;width:${o.w||600}px;${o.color?`--blue:${o.color}`:''}`,'mb-bar');show(e,t,'fade');
    tl.fromTo(e.querySelector('i'),{scaleX:0},{scaleX:o.to??1,duration:o.dur||1.2,ease:o.ease||'power1.inOut',immediateRender:false},t);return e},
  /* Graphique en barres qui poussent (+ option burn : les barres brûlent et tombent, vidéo 07) */
  chart(host,t,o){const v=o.vals||[3,4,4,5,6,6,7,8,9,10];const mx=Math.max(...v);const e=mk(host,v.map(()=>'<i></i>').join(''),`left:${o.x}px;top:${o.y}px;width:${o.w||620}px;height:${o.h||260}px`,'mb-chart'+(o.green?' green':''));
    show(e,t,'fade');e.querySelectorAll('i').forEach((b,k)=>{b.style.height=(v[k]/mx*100)+'%';tl.fromTo(b,{scaleY:0},{scaleY:1,duration:.5,ease:'back.out(1.6)',immediateRender:false},t+k*(o.stagger??.07))});
    if(o.burn){e.querySelectorAll('i').forEach((b,k)=>{tl.to(b,{scaleY:.04,background:'#E5484D',duration:.35,ease:'power2.in'},o.burn+k*.08)})}return e},
  /* Courbe qui monte et passe une ligne objectif (abonnés, vues) — pastille objectif qui passe au vert */
  curve(host,t,o){const W=o.w||640,H=o.h||260;const pts=o.pts||[[0,.9],[.2,.8],[.4,.65],[.6,.45],[.8,.25],[1,.08]];const d='M'+pts.map(p=>`${p[0]*W},${p[1]*H}`).join(' L');const gy=(o.goal??.4)*H;
    const e=mk(host,`<svg width="${W}" height="${H}" style="overflow:visible"><line x1="0" x2="${W}" y1="${gy}" y2="${gy}" stroke="#E0B341" stroke-width="3" stroke-dasharray="10 10"/><path d="${d}" fill="none" stroke="#2F66F0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle r="12" fill="#fff" stroke="#2F66F0" stroke-width="6"/></svg><span class="mb-pill" style="position:absolute;left:10px;top:${gy-60}px;font-size:22px;padding:6px 14px;background:#FDF3D6;color:#B07D00">${o.goalLabel||'10K'}</span>`,`left:${o.x}px;top:${o.y}px;width:${W}px;height:${H}px`);
    const path=e.querySelector('path'),dot=e.querySelector('circle'),L=path.getTotalLength(),pill=e.querySelector('span');path.style.strokeDasharray=L;show(e,t,'fade');
    let crossed=false;drive(t,o.dur||2,0,1,v=>{path.style.strokeDashoffset=L*(1-v);const p=path.getPointAtLength(L*v);dot.setAttribute('cx',p.x);dot.setAttribute('cy',p.y);const c=p.y<gy;if(c!==crossed){crossed=c;pill.style.background=c?'#E6F6EC':'#FDF3D6';pill.style.color=c?'#22A35A':'#B07D00';pill.textContent=(c?'✓ ':'')+(o.goalLabel||'10K')}},'power1.inOut');return e},
  /* Jauge en % qui chute ou monte (portée 92% → 4%), couleur selon seuil */
  gauge(host,t,o){const e=mk(host,`<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:600;margin-bottom:12px"><span>${o.label||''}</span><b class="v"></b></div><div class="mb-bar"><i></i></div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||440}px;padding:22px 26px;${o.css||''}`,'mb-card');
    const v=e.querySelector('.v'),i=e.querySelector('i');show(e,t,'rise');tl.set(i,{scaleX:o.from/100},t);
    drive(o.t2??t+.5,o.dur||1.5,o.from,o.to,x=>{v.textContent=Math.round(x)+' %';i.style.transform=`scaleX(${x/100})`;const bad=x<(o.warn??60);v.style.color=bad?'#E5484D':'#22A35A';i.style.background=bad?'#E5484D':'#22A35A'},'power2.in');return e},
  /* Horloge dont l'aiguille tourne vite + compteur d'heures (« 0h01 → 5h41 sur une timeline ») */
  clock(host,t,o){const sz=o.size||220;const e=mk(host,`<svg width="${sz}" height="${sz}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#fff" stroke="#1d1f24" stroke-width="2.5"/>${Array.from({length:12},(_,k)=>`<line x1="50" y1="8" x2="50" y2="13" stroke="#1d1f24" stroke-width="2" transform="rotate(${k*30} 50 50)"/>`).join('')}<line class="h" x1="50" y1="50" x2="50" y2="30" stroke="#1d1f24" stroke-width="4" stroke-linecap="round"/><line class="m" x1="50" y1="50" x2="50" y2="16" stroke="#2F66F0" stroke-width="3" stroke-linecap="round"/><circle cx="50" cy="50" r="3"/></svg>${o.label!==false?`<div class="mb-pill" style="margin-top:14px;background:#FDF3D6;color:#B07D00;font-size:24px"><span class="lb"></span></div>`:''}`,`left:${o.x}px;top:${o.y}px;width:${sz}px;text-align:center`);
    const h=e.querySelector('.h'),m=e.querySelector('.m'),lb=e.querySelector('.lb');show(e,t,'pop');
    drive(t,o.dur||2.5,o.from||60,o.to||20460,s=>{m.setAttribute('transform',`rotate(${s/3600*360*1} 50 50)`);h.setAttribute('transform',`rotate(${s/43200*360} 50 50)`);if(lb)lb.textContent='⏱ '+Math.floor(s/3600)+'h'+String(Math.floor(s%3600/60)).padStart(2,'0')+(o.suffix||' sur une timeline')},'power1.in');return e},

  /* ============ INTERFACE ============ */
  /* Pilule simple (étiquette, badge) */
  pill(host,t,o){const e=mk(host,o.html,`${o.x!=null?'left:'+o.x+'px;':''}top:${o.y}px;${o.css||''}`,'mb-pill '+(o.cls||'blue'));if(o.center){e.style.left='50%';e.style.transform='translateX(-50%)'}show(e,t,o.in||'pop');if(o.out)hide(e,o.out);return e},
  /* Étiquettes qui poppent une à une (No face / PS2 look / Made with AI, bot?) */
  tags(host,list){return list.map(g=>MB.pill(host,g.t,g))},
  /* Tampon qui s'écrase (FAKE, REAL, SAME, SIMULATED, PROFITABLE, FREE, WAIT. TEST IT.) */
  stamp(host,t,o){const e=mk(host,o.text,`left:${o.x}px;top:${o.y}px;color:${o.color||'#E5484D'};${o.size?'font-size:'+o.size+'px':''}`,'mb-stamp');
    tl.fromTo(e,{autoAlpha:0,scale:2.6,rotation:(o.rot??-8)-10},{autoAlpha:1,scale:1,rotation:o.rot??-8,duration:.32,ease:'power4.in'},t);
    tl.fromTo(e,{x:0},{x:6,duration:.05,yoyo:true,repeat:3,immediateRender:false},t+.32);if(o.out)hide(e,o.out);return e},
  /* Interrupteur gris → bleu */
  toggle(host,t,o){const e=mk(host,'<i></i>',`left:${o.x}px;top:${o.y}px;${o.scale?`transform:scale(${o.scale})`:''}`,'mb-toggle');show(e,t,'pop');
    const on=o.on??t+.5;tl.to(e,{backgroundColor:o.color||'#2F66F0',duration:.25},on);tl.to(e.querySelector('i'),{x:54,duration:.3,ease:'back.out(2)'},on);return e},
  /* Checklist qui se coche ligne à ligne. items:[texte], at:[temps] */
  checklist(host,t,o){const e=mk(host,(o.head?`<div style="font-size:24px;font-weight:700;color:var(--gray);display:flex;justify-content:space-between">${o.head}<span class="mb-mono cnt" style="color:var(--blue)"></span></div>`:'')+o.items.map(x=>`<div class="it"><span class="c">✓</span><span>${x}</span></div>`).join(''),`left:${o.x}px;top:${o.y}px;width:${o.w||700}px`,'mb-card mb-check');
    show(e,t,o.in||'card');const its=e.querySelectorAll('.it'),cnt=e.querySelector('.cnt');if(cnt)cnt.textContent='0/'+its.length;
    (o.at||[]).forEach((a,k)=>{tl.call(()=>{},[],a);tl.to(its[k],{color:'#121418',duration:.2},a);tl.to(its[k].querySelector('.c'),{backgroundColor:'#2F66F0',borderColor:'#2F66F0',duration:.15},a);tl.fromTo(its[k].querySelector('.c'),{scale:.6},{scale:1,duration:.35,ease:'back.out(3)',immediateRender:false},a);if(cnt)tl.set(cnt,{textContent:(k+1)+'/'+its.length},a);if(o.strike)MB.strike(its[k].lastElementChild,a+.1,{color:'#121418',h:3,dim:false})});return e},
  /* Carte verrouillée (contenu flou + cadenas + « la plupart sautent ça »), déverrouillage optionnel */
  lock(host,t,o){const e=mk(host,`<div style="font-size:30px;font-weight:700;margin-bottom:20px">${o.title||''}</div><div class="bl" style="filter:blur(7px)">${'<div style="height:16px;background:#E3E5EA;border-radius:8px;margin:12px 0"></div>'.repeat(3)}</div><div class="lk" style="position:absolute;left:50%;top:58%;transform:translate(-50%,-50%);font-size:70px">🔒</div>${o.warn?`<div class="mb-pill" style="position:absolute;left:50%;bottom:-34px;transform:translateX(-50%);background:#FDF3D6;color:#B07D00;font-size:22px;padding:8px 16px">⚠ ${o.warn}</div>`:''}`,`left:${o.x}px;top:${o.y}px;width:${o.w||640}px;padding:34px`,'mb-card');
    show(e,t,'rise');if(o.unlock){tl.to(e.querySelector('.lk'),{autoAlpha:0,scale:1.8,duration:.35},o.unlock);tl.to(e.querySelector('.bl'),{filter:'blur(0px)',duration:.4},o.unlock)}return e},
  /* Pop-up de choix « Revenir au montage manuel ? » [Non] [Garder ✓] avec clic (vidéo 15) */
  choice(host,t,o){const e=mk(host,`<div style="font-size:32px;font-weight:700">${o.q}</div><div style="font-size:22px;color:var(--gray);margin:10px 0 26px">${o.sub||''}</div><div style="display:flex;gap:18px"><div class="no mb-pill" style="flex:1;justify-content:center;background:#F1F2F5;color:#4A4E57;border-radius:16px">${o.no||'Non'}</div><div class="yes mb-pill blue" style="flex:1;justify-content:center;border-radius:16px">${o.yes||'Oui ✦'}</div></div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||660}px;padding:34px`,'mb-card');
    show(e,t,'pop');if(o.click){MB.ripple(e.querySelector('.yes'),o.click);tl.fromTo(e.querySelector('.yes'),{scale:1},{scale:.94,duration:.08,yoyo:true,repeat:1,immediateRender:false},o.click);MB.strike(e.querySelector('.no'),o.click+.15,{h:3})}return e},
  /* Onde de clic (rond qui s'agrandit) sur un élément */
  ripple(sel,t,o={}){const el=$(sel);if(getComputedStyle(el).position==='static')el.style.position='relative';const r=document.createElement('div');r.className='mb-ripple';r.style.left=(o.x??50)+'%';r.style.top=(o.y??50)+'%';el.appendChild(r);
    tl.fromTo(r,{scale:.3,opacity:.9},{scale:1.6,opacity:0,duration:.5,ease:'power2.out',immediateRender:false},t);return r},
  /* Curseur / tête qui se déplace et clique. keys:[{t,x,y,click}] ; img = chemin (ex: assets/head.png) sinon flèche */
  cursor(host,keys,o={}){const sz=o.size||70;const html=o.img?`<div style="width:${sz}px;height:${sz}px;border-radius:50%;background:#fff url(${o.img}) center/86% no-repeat;border:4px solid var(--blue);box-shadow:0 8px 20px rgba(0,0,0,.18)"></div>`:`<svg width="46" height="46" viewBox="0 0 24 24"><path d="M4 2l16 9-7 2-3 7z" fill="#111" stroke="#fff" stroke-width="1.5"/></svg>`+(o.label?`<span class="mb-pill blue" style="font-size:18px;padding:4px 12px;margin-left:-6px">${o.label}</span>`:'');
    const e=mk(host,html,`left:0;top:0;display:flex;align-items:flex-start;z-index:40`);const k0=keys[0];tl.set(e,{x:k0.x,y:k0.y},0);show(e,k0.t,'pop');
    keys.slice(1).forEach((k,i)=>{const prev=keys[i];tl.to(e,{x:k.x,y:k.y,duration:k.dur||Math.max(.25,Math.min(.7,k.t-prev.t-.05)),ease:'power2.inOut'},k.t-(k.dur||Math.max(.25,Math.min(.7,k.t-prev.t-.05))));
      if(k.click){const r=document.createElement('div');r.className='mb-ripple';$(host).appendChild(r);tl.set(r,{left:k.x+(o.img?sz/2:6),top:k.y+(o.img?sz/2:6)},0);tl.fromTo(r,{scale:.3,opacity:.9},{scale:1.5,opacity:0,duration:.45,immediateRender:false},k.t);tl.fromTo(e,{scale:1},{scale:.85,duration:.08,yoyo:true,repeat:1,immediateRender:false},k.t)}});
    if(o.out)hide(e,o.out);return e},
  /* Déplacement d'un élément existant avec 3 traits pointillés de vitesse (la tête qui voyage) */
  travel(sel,t,o){const el=$(sel),host=el.parentElement;const dx=o.dx||0,dy=o.dy||0,ang=Math.atan2(dy,dx)*180/Math.PI;
    const tr=document.createElement('div');tr.style.cssText='position:absolute;left:0;top:0;pointer-events:none';host.appendChild(tr);
    for(let k=0;k<3;k++){const l=document.createElement('div');l.className='mb-trail';l.style.cssText+=`;height:6px;width:${110-k*20}px;border-left:0;border-top:5px dashed var(--blue);left:${-40-k*6}px;top:${-16+k*16}px`;tr.appendChild(l)}
    const bx=el.offsetLeft+el.offsetWidth/2,by=el.offsetTop+el.offsetHeight/2;tl.set(tr,{x:bx,y:by,rotation:ang+180,transformOrigin:'0 0'},0);
    tl.to(el,{x:'+='+dx,y:'+='+dy,duration:o.dur||.5,ease:'power3.inOut'},t);tl.fromTo(tr.children,{opacity:0},{opacity:.9,duration:.12,stagger:.03,immediateRender:false},t);
    tl.to(tr,{x:bx+dx,y:by+dy,duration:o.dur||.5,ease:'power3.inOut'},t);tl.to(tr.children,{opacity:0,duration:.2},t+(o.dur||.5));return el},
  /* Glisser un élément (fichier, onglet, carte) vers une position, avec léger pivot */
  drag(sel,t,o){const el=$(sel);tl.to(el,{scale:1.06,rotation:o.rot??-4,boxShadow:'0 30px 60px rgba(0,0,0,.2)',duration:.15},t);tl.to(el,{x:o.x,y:o.y,duration:o.dur||.6,ease:'power2.inOut'},t+.1);tl.to(el,{scale:o.endScale??1,rotation:0,duration:.2},t+.1+(o.dur||.6));return el},
  /* Badge d'employé qui tombe au bout d'un cordon et se balance (« J'ai embauché Claude ») */
  badge(host,t,o){const e=mk(host,`<div style="width:30px;height:${o.cord||260}px;margin:0 auto;background:linear-gradient(90deg,#2554C9,#4D82F7,#2554C9)"></div><div class="mb-card" style="width:380px;margin:-6px auto 0;overflow:hidden;border-radius:24px"><div style="background:var(--blue);color:#fff;display:flex;justify-content:space-between;padding:14px 22px;font-family:JBM;font-size:18px;font-weight:700"><span>STAFF</span><span>ID 0001</span></div><div style="padding:26px;text-align:center"><div style="width:120px;height:120px;margin:0 auto 16px;border-radius:50%;background:#FBEFEA center/70% no-repeat url(${o.logo||'assets/claude.png'})"></div><b style="font-size:40px">${o.name||'Claude'}</b><div style="color:var(--blue);font-size:22px;font-weight:600;margin-top:6px">${o.role||'Monteur vidéo perso'}</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:22px;font-size:16px;color:var(--gray)"><span>${o.by||'Embauché par @mtech'}</span><span style="letter-spacing:-1px;color:#111;font-size:26px">||||||||||</span></div></div></div>`,`left:0;right:0;top:${o.y??-40}px;transform-origin:50% 0`);
    tl.fromTo(e,{autoAlpha:1,y:-900},{y:0,duration:.7,ease:'power3.out'},t);tl.fromTo(e,{rotation:6},{rotation:0,duration:1.6,ease:'elastic.out(1,0.3)',immediateRender:false},t+.5);return e},
  /* Dock d'icônes dont on éjecte les concurrents (Premiere, CapCut) — icons:[{html,eject}] */
  dock(host,t,o){const e=mk(host,o.icons.map(i=>`<div class="tile" style="width:130px;height:130px;font-size:56px;font-weight:800">${i.html}</div>`).join(''),`left:0;right:0;top:${o.y}px;display:flex;justify-content:center;gap:28px`);
    show(e,t,'rise');const tiles=e.children;o.icons.forEach((i,k)=>{if(i.eject){tl.to(tiles[k],{y:-700,x:(k-1)*160,rotation:k%2?40:-40,autoAlpha:0,duration:.6,ease:'power2.in'},i.eject);tl.to(tiles[k],{width:0,marginLeft:-14,duration:.3},i.eject+.4)}});return e},
  /* Fichier qui tombe dans un dossier / une zone de dépôt → « attaché ✓ » */
  fileDrop(host,t,o){const e=mk(host,`<div class="zone" style="width:620px;height:260px;border:3px dashed #9DB6F5;border-radius:24px;background:#F3F6FE;display:flex;align-items:center;justify-content:center;color:var(--blue);font-size:26px;font-weight:600">${o.zone||'Dépose ton fichier ici'}</div><div class="f mb-card" style="position:absolute;left:180px;top:-260px;width:260px;padding:22px;font-family:JBM;font-size:22px;text-align:center">📄 ${o.file||'skill.md'}</div><div class="ok mb-pill green" style="position:absolute;left:50%;top:200px;transform:translateX(-50%);opacity:0">✓ ${o.ok||'attaché'}</div>`,`left:${o.x}px;top:${o.y}px;width:620px`);
    show(e,t,'fade');const f=e.querySelector('.f');tl.fromTo(f,{autoAlpha:0,y:0},{autoAlpha:1,y:0,duration:.3},t+.2);tl.to(f,{y:340,scale:.9,duration:.6,ease:'power2.in'},(o.drop||t+.7));tl.to(e.querySelector('.zone'),{backgroundColor:'#E4ECFE',borderColor:'#2F66F0',color:'rgba(0,0,0,0)',duration:.2},(o.drop||t+.7)+.45);tl.fromTo(e.querySelector('.ok'),{autoAlpha:0,scale:.6},{autoAlpha:1,scale:1,duration:.35,ease:'back.out(2)',immediateRender:false},(o.drop||t+.7)+.7);return e},
  /* Formulaire avant → après : chaque champ passe de la référence à « ta » valeur avec ✓ (rows:[{k,from,to,t}]) */
  form(host,t,o){const e=mk(host,(o.head?`<div style="font-size:20px;font-weight:700;color:var(--gray);letter-spacing:1px;margin-bottom:18px">${o.head}</div>`:'')+o.rows.map(r=>`<div style="display:flex;align-items:center;gap:20px;margin:14px 0"><span style="width:170px;font-size:24px;color:var(--gray)">${r.k}</span><div class="fv" style="flex:1;position:relative;height:66px;border-radius:12px;background:#F3F4F7;border:2px solid transparent;display:flex;align-items:center;padding:0 20px;font-size:26px"><span class="a" style="color:#9A9EA7">${r.from||''}</span><span class="b" style="position:absolute;left:20px;opacity:0;color:var(--blue);font-weight:600">${r.to}</span><span class="ck" style="position:absolute;right:18px;opacity:0;color:var(--blue);font-weight:900">✓</span></div></div>`).join(''),`left:${o.x}px;top:${o.y}px;width:${o.w||760}px;padding:34px`,'mb-card');
    show(e,t,'card');e.querySelectorAll('.fv').forEach((f,k)=>{const r=o.rows[k],a=r.t;tl.to(f,{backgroundColor:'#EEF2FD',borderColor:'#2F66F0',duration:.2},a);tl.to(f.querySelector('.a'),{autoAlpha:0,duration:.15},a);if(o.typeIn)MB.type(f.querySelector('.b'),a,{text:r.to,dur:.5,caret:false});tl.to(f.querySelector('.b'),{autoAlpha:1,duration:.15},a);tl.to(f.querySelector('.ck'),{autoAlpha:1,duration:.2},a+.3)});return e},
  /* Téléchargement : pilule avec barre puis coche (« Claude pour ordinateur ⬇ ») */
  download(host,t,o){const e=mk(host,`<span>${o.icon||'⬇'}</span><span>${o.label}</span><span class="ck" style="color:#22A35A;opacity:0">✓</span><i style="position:absolute;left:24px;right:24px;bottom:8px;height:5px;border-radius:3px;background:var(--blue);transform-origin:left;transform:scaleX(0)"></i>`,`left:${o.x}px;top:${o.y}px;background:#fff;border:1.5px solid #E4E6EB;box-shadow:0 14px 30px rgba(25,35,80,.08);color:var(--ink);font-size:30px;padding:22px 34px;position:absolute`,'mb-pill');
    show(e,t,'pop');tl.fromTo(e.querySelector('i'),{scaleX:0},{scaleX:1,duration:o.dur||1.2,ease:'power1.inOut',immediateRender:false},t+.2);tl.to(e.querySelector('.ck'),{opacity:1,duration:.2},t+.2+(o.dur||1.2));return e},
  /* Carte de génération : % + barre + sous-tâches qui se cochent, puis résultat (Higgsfield, Story Cutz) */
  generate(host,t,o){const tasks=o.tasks||['Script','Voix','Scènes','Musique'];const e=mk(host,`<div style="display:flex;justify-content:space-between;font-size:30px;font-weight:700"><span>${o.title||'Génération…'}</span><span class="pc blue"></span></div><div class="mb-bar" style="margin:22px 0 26px"><i></i></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">${tasks.map(x=>`<div class="tk" style="display:flex;gap:12px;align-items:center;font-size:24px;color:var(--gray);background:#F5F6F8;border-radius:12px;padding:14px 18px"><span class="d" style="width:26px;height:26px;border-radius:50%;border:3px solid #C8CCD4;display:flex;align-items:center;justify-content:center;font-size:15px;color:#fff;font-weight:900"></span>${x}</div>`).join('')}</div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||700}px;padding:34px`,'mb-card'+(o.dark?' dark':''));
    show(e,t,'card');const pc=e.querySelector('.pc'),bar=e.querySelector('.mb-bar i'),tk=[...e.querySelectorAll('.tk .d')];const dur=o.dur||3;
    drive(t+.3,dur,0,100,v=>{pc.textContent=Math.round(v)+' %';bar.style.transform=`scaleX(${v/100})`;tk.forEach((d,k)=>{const on=v>=(k+1)*100/tk.length-1;d.style.background=on?'#22A35A':'';d.style.borderColor=on?'#22A35A':'#C8CCD4';d.textContent=on?'✓':''})},'power1.inOut');return e},
  /* Rond rouge qui scanne une liste d'éléments un par un (+ étiquette « checked ») */
  scan(items,t,o={}){const els=$$(items),host=els[0].offsetParent;const ring=document.createElement('div');ring.className='mb';ring.style.cssText=`width:${o.size||120}px;height:${o.size||120}px;border-radius:50%;border:6px solid ${o.color||'#E5484D'};z-index:30;margin:-${(o.size||120)/2}px 0 0 -${(o.size||120)/2}px`;host.appendChild(ring);
    const pos=el=>[el.offsetLeft+el.offsetWidth/2,el.offsetTop+el.offsetHeight/2];const st=o.step||.4;tl.set(ring,{left:pos(els[0])[0],top:pos(els[0])[1]},0);show(ring,t,'pop');
    els.forEach((el,k)=>{if(k)tl.to(ring,{left:pos(el)[0],top:pos(el)[1],duration:st*.7,ease:'power2.inOut'},t+k*st);if(o.dim)tl.to(el,{opacity:.55,duration:.2},t+k*st+st*.6)});hide(ring,t+els.length*st+.1);return ring},
  /* Notes colorées qui poppent sur des éléments (7.9 vert / 4.1 rouge) */
  scores(items,t,o){$$(items).forEach((el,k)=>{const v=o.vals[k];const c=v>=7?'#22A35A':v>=5?'#F59E0B':'#E5484D';if(getComputedStyle(el).position==='static')el.style.position='relative';const b=document.createElement('div');b.className='mb mb-pill';b.style.cssText=`right:8px;top:8px;background:${c};color:#fff;font-size:22px;padding:4px 12px;position:absolute`;b.textContent=v;el.appendChild(b);show(b,t+k*(o.step||.15),'pop')})},
  /* Arbre : nœud central relié par des courbes à N nœuds (logo → 5 outils, Claude → Gemini/Qwen/DeepSeek). packets:[{t,to,n}] */
  tree(host,t,o){const W=o.w||900,H=o.h||420,N=o.nodes.length;const cx=W/2,cy=60;const xs=o.nodes.map((_,k)=>N===1?cx:60+k*(W-120)/(N-1));
    const paths=xs.map(x=>`M${cx},${cy+40} C${cx},${H*.55} ${x},${H*.35} ${x},${H-90}`);
    const e=mk(host,`<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;overflow:visible">${paths.map(d=>`<path d="${d}" fill="none" stroke="#2F66F0" stroke-width="4" stroke-dasharray="10 9"/>`).join('')}</svg><div class="root" style="position:absolute;left:${cx-60}px;top:${cy-50}px;width:120px;height:120px">${o.root||''}</div>${o.nodes.map((n,k)=>`<div class="nd" style="position:absolute;left:${xs[k]-65}px;top:${H-110}px;width:130px;text-align:center">${n}</div>`).join('')}`,`left:${o.x??90}px;top:${o.y}px;width:${W}px;height:${H}px`);
    tl.set(e,{autoAlpha:1},t);show(e.querySelector('.root'),t,'pop');const ps=[...e.querySelectorAll('path')];
    ps.forEach((p,k)=>{const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;tl.to(p,{strokeDashoffset:0,duration:.5,ease:'power2.out'},t+.3+k*(o.step||.18));tl.set(p,{strokeDasharray:'10 9',strokeDashoffset:0},t+.85+k*(o.step||.18));show(e.querySelectorAll('.nd')[k],t+.55+k*(o.step||.18),'pop')});
    (o.packets||[]).forEach(pk=>{const p=ps[pk.to],L=p.getTotalLength();for(let j=0;j<(pk.n||3);j++){const d=document.createElement('div');d.className='mb mb-pill blue';d.style.cssText='position:absolute;font-size:18px;padding:4px 10px;margin:-16px 0 0 -30px;left:0;top:0';d.textContent=pk.label?pk.label+(j+1):'●';e.appendChild(d);const a=pk.t+j*.35;tl.set(d,{autoAlpha:1},a);tick(a,.7,v=>{const q=p.getPointAtLength(L*v);d.style.left=q.x+'px';d.style.top=q.y+'px'});tl.set(d,{autoAlpha:0},a+.72)}});return e},
  /* Foule de bonshommes qui se remplit, puis recolor (acheteurs verts / autres gris) */
  crowd(host,t,o){const n=(o.cols||10)*(o.rows||6),cs=o.colors||['#2F66F0','#F59E0B','#22A35A','#E5484D','#8B5CF6','#0EA5E9'];const e=mk(host,Array.from({length:n},()=>`<i style="background:${cs[Math.floor(rnd()*cs.length)]}"></i>`).join(''),`left:${o.x}px;top:${o.y}px;grid-template-columns:repeat(${o.cols||10},44px);row-gap:34px`,'mb-crowd');
    tl.set(e,{autoAlpha:1},t);tl.fromTo(e.children,{autoAlpha:0,y:-30},{autoAlpha:1,y:0,duration:.25,stagger:{each:(o.fill||1.2)/n,from:o.from||'start'},ease:'back.out(2)'},t);
    if(o.split){const yes=o.split.yes||Math.round(n*.36);[...e.children].forEach((c,k)=>{tl.to(c,{backgroundColor:k<yes?'#22A35A':'#C9CDD6',duration:.3},o.split.t+k*.006)})}return e},
  /* Calendrier de jours où une carte vidéo saute de case en case (« Poste chaque jour ») */
  calendar(host,t,o){const days=o.days||['LUN','MAR','MER'];const e=mk(host,days.map((d,k)=>`<div class="day" style="width:200px;height:230px;border:2.5px solid #1d1f24;border-radius:14px;background:#fff;position:relative"><div style="border-bottom:2.5px solid #1d1f24;text-align:center;font-weight:700;font-size:22px;padding:8px">${d}</div><div class="mb-serif" style="font-size:80px;color:#D5D8DF;text-align:center;margin-top:20px">${String(k+1).padStart(2,'0')}</div></div>`).join('')+`<div class="vc" style="position:absolute;left:24px;top:62px;width:150px;height:160px;border-radius:14px;background:var(--blue);display:flex;align-items:center;justify-content:center;color:#fff;font-size:60px;box-shadow:0 14px 30px rgba(47,102,240,.35)">▶</div>`,`left:0;right:0;top:${o.y}px;display:flex;justify-content:center;gap:16px`);
    show(e,t,'rise');const vc=e.querySelector('.vc');const off=(1080-days.length*200-(days.length-1)*16)/2;tl.set(vc,{x:off},0);days.forEach((_,k)=>{if(k){const a=t+k*(o.step||.5);tl.to(vc,{x:off+k*216,duration:.4,ease:'power2.inOut'},a);tl.to(vc,{y:-60,duration:.2,ease:'power2.out'},a);tl.to(vc,{y:0,duration:.2,ease:'power2.in'},a+.2)}});return e},
  /* Carrousel 3D de cartes (même vidéo en 4 styles) — cards:[html], step entre deux */
  carousel(host,t,o){const c=o.cards;const e=mk(host,c.map(h=>`<div class="cc mb-card" style="position:absolute;left:50%;top:0;width:${o.cw||420}px;height:${o.ch||560}px;margin-left:-${(o.cw||420)/2}px;overflow:hidden">${h}</div>`).join(''),`left:0;right:0;top:${o.y}px;height:${(o.ch||560)+40}px;perspective:1600px`);
    tl.set(e,{autoAlpha:1},t);const cc=[...e.querySelectorAll('.cc')];const place=(i,a,d)=>cc.forEach((x,k)=>{const p=k-i;tl.to(x,{x:p*330,rotationY:p*-28,scale:p?0.82:1,zIndex:10-Math.abs(p),autoAlpha:Math.abs(p)>1?0:1,boxShadow:p?'0 26px 60px rgba(25,35,80,.08)':'0 0 0 6px #2F66F0',duration:d,ease:'power3.inOut'},a)});
    place(0,t,.01);for(let i=1;i<c.length;i++)place(i,t+i*(o.step||1.2),.5);if(o.fan)cc.forEach((x,k)=>tl.to(x,{x:(k-(c.length-1)/2)*150,rotationY:0,rotation:(k-(c.length-1)/2)*8,scale:.6,autoAlpha:1,boxShadow:'0 26px 60px rgba(25,35,80,.08)',duration:.6,ease:'power3.inOut'},o.fan));return e},
  /* Cartes en éventail qui sortent d'un point (« and more », 3 feuilles du CTA) */
  fan(host,t,o){const c=o.cards;const e=mk(host,c.map(h=>`<div class="fc" style="position:absolute;left:50%;bottom:0;transform-origin:50% 120%">${h}</div>`).join(''),`left:0;right:0;top:${o.y}px;height:${o.h||300}px`);
    tl.set(e,{autoAlpha:1},t);[...e.children].forEach((x,k)=>{const m=k-(c.length-1)/2,a=m*(o.spread||14);tl.fromTo(x,{autoAlpha:0,xPercent:-50,x:0,rotation:0,y:60},{autoAlpha:1,xPercent:-50,x:m*(o.gap||170),rotation:a,y:Math.abs(a)*1.2,duration:.55,ease:'back.out(1.5)'},t+k*.08)});return e},
  /* Blocs 3D qui tombent et s'empilent (framework en couches) — layers:[label], hi:index bleu */
  stack(host,t,o){const L=o.layers;const e=mk(host,L.map((l,k)=>`<div class="ly" style="width:${o.w||520}px;height:86px;margin:0 auto 14px;border:3px solid #1d1f24;background:${k===o.hi?'var(--blue)':'#fff'};color:${k===o.hi?'#fff':'#1d1f24'};display:flex;align-items:center;padding:0 28px;font-weight:700;font-size:30px;box-shadow:12px 12px 0 ${k===o.hi?'#1E46AA':'#D5D8DF'};transform:skewX(-8deg)"><span style="transform:skewX(8deg)"><span class="mb-mono" style="margin-right:16px">${String(k+1).padStart(2,'0')}</span>${l}</span></div>`).join(''),`left:0;right:0;top:${o.y}px`);
    tl.set(e,{autoAlpha:1},t);[...e.children].forEach((x,k)=>tl.fromTo(x,{autoAlpha:0,y:-400,rotation:k%2?6:-6},{autoAlpha:1,y:0,rotation:0,duration:.55,ease:'bounce.out'},t+k*(o.step||.3)));return e},
  /* Carte qui se retourne (avant/après, régénération). front/back = html */
  flip(host,t,o){const e=mk(host,`<div class="in" style="position:relative;width:100%;height:100%;transform-style:preserve-3d"><div class="mb-card" style="position:absolute;inset:0;backface-visibility:hidden;display:flex;align-items:center;justify-content:center">${o.front}</div><div class="mb-card" style="position:absolute;inset:0;backface-visibility:hidden;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center">${o.back}</div></div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||260}px;height:${o.h||300}px;perspective:1200px`);
    show(e,t,o.in||'pop');tl.to(e.querySelector('.in'),{rotationY:180,duration:.6,ease:'power2.inOut'},o.at||t+1);return e},
  /* Onde audio (barres qui bougent) — déterministe */
  wave(host,t,o){const n=o.n||36,hs=Array.from({length:n},()=>.25+rnd()*.75);const e=mk(host,hs.map(()=>`<i style="display:inline-block;width:${o.bw||9}px;margin:0 3px;border-radius:5px;background:${o.color||'var(--blue)'};height:${o.h||120}px;transform-origin:center"></i>`).join(''),`left:${o.x}px;top:${o.y}px;height:${o.h||120}px;display:flex;align-items:center`);
    show(e,t,'fade');const bars=[...e.children];drive(t,o.dur||3,0,(o.dur||3)*8,v=>{bars.forEach((b,k)=>{b.style.transform=`scaleY(${(.15+.85*Math.abs(Math.sin(v*.9+k*.7))*hs[k]).toFixed(3)})`})},'none');return e},
  /* Fenêtre d'application (Claude, navigateur, site) — html du corps ; dark ; title */
  win(host,t,o){const e=mk(host,`<div class="bar"><s></s><s></s><s></s><span style="flex:1;text-align:center">${o.title||''}</span></div><div class="body">${o.html||''}</div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||820}px;${o.h?'height:'+o.h+'px;':''}`,'mb-card mb-win'+(o.dark?' dark':''));show(e,t,o.in||'card');if(o.out)hide(e,o.out);return e},
  /* Téléphone (iPhone) avec écrans qui s'enchaînent : screens:[{t,html}] */
  phone(host,t,o){const e=mk(host,`<div class="scr">${(o.screens||[]).map(s=>`<div class="sc" style="position:absolute;inset:0;opacity:0">${s.html}</div>`).join('')}</div>`,`left:${o.x}px;top:${o.y}px${o.scale?`;transform:scale(${o.scale});transform-origin:0 0`:''}`,'mb-phone');
    show(e,t,o.in||'rise');const sc=[...e.querySelectorAll('.sc')];(o.screens||[]).forEach((s,k)=>{tl.fromTo(sc[k],{autoAlpha:0,x:k?120:0},{autoAlpha:1,x:0,duration:.3,ease:'power2.out',immediateRender:false},s.t);if(k)tl.to(sc[k-1],{autoAlpha:0,x:-120,duration:.3},s.t)});return e},
  /* Terminal : lignes tapées ($ commande) puis sorties ; lines:[{t,text,kind:'cmd'|'out'|'ok'}] */
  term(host,t,o){const e=mk(host,`<div class="bar"><s></s><s></s><s></s><span style="flex:1;text-align:center">${o.title||'Terminal'}</span></div><div class="body mb-term">${o.lines.map(l=>`<div class="ln ${l.kind==='ok'?'ok':''}" style="opacity:0">${l.kind==='cmd'?'<span style="color:#8B93A7">$ </span>':''}<span class="tx"></span></div>`).join('')}</div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||820}px`,'mb-card mb-win'+(o.light?'':' dark'));
    show(e,t,'card');[...e.querySelectorAll('.ln')].forEach((ln,k)=>{const l=o.lines[k];tl.set(ln,{opacity:1},l.t);if(l.kind==='cmd')MB.type(ln.querySelector('.tx'),l.t,{text:l.text,dur:l.dur||l.text.length*.035});else{ln.querySelector('.tx').textContent=l.text;tl.fromTo(ln,{opacity:0,y:10},{opacity:1,y:0,duration:.2,immediateRender:false},l.t)}});return e},
  /* Prix barré qui devient GRATUIT (ligne de facture) */
  priceFree(host,t,o){const e=mk(host,`<span style="font-size:28px">${o.label||'Vidéo IA · 1 clip'}</span><span class="pr" style="font-size:32px;font-weight:800;margin-left:auto">${o.price||'0,80 €'}</span><span class="bt mb-pill dark" style="font-size:24px;padding:10px 22px;position:relative;min-width:180px;justify-content:center"><span class="a">${o.btn||'Payer'}</span></span>`,`left:${o.x}px;top:${o.y}px;width:${o.w||720}px;display:flex;align-items:center;gap:24px;padding:26px 30px`,'mb-card');
    show(e,t,'rise');const at=o.at||t+.8;MB.strike(e.querySelector('.pr'),at);tl.to(e.querySelector('.bt'),{backgroundColor:'#22A35A',duration:.25},at+.3);MB.morph(e.querySelector('.bt .a'),at+.3,{to:o.free||'GRATUIT'});return e},
  /* Compteur de coût qui grimpe dans une carte noire, puis bascule en bleu et retombe (vidéo 04) */
  cost(host,t,o){const e=mk(host,`<div style="font-size:22px;color:#9AA0AE;font-weight:600">${o.label||'Dépense API du jour'}</div><div class="v mb-mono" style="font-size:96px;font-weight:800;margin:10px 0"></div><span class="tg mb-pill" style="font-size:20px;padding:6px 14px;background:#3A2410;color:#F59E0B">${o.warn||'! Pas recommandé · mais ça marche'}</span>`,`left:${o.x}px;top:${o.y}px;width:${o.w||620}px;padding:34px;background:#111216;color:#fff;border-radius:26px`);
    show(e,t,'pop');const v=e.querySelector('.v');drive(t,o.dur||2.5,o.from||11,o.to||26.5,x=>v.textContent=fmtN(x,{dec:2,suffix:' €'}),'none');
    if(o.flip){tl.to(e,{backgroundColor:'#2F66F0',duration:.3},o.flip);drive(o.flip,.6,o.to||26.5,o.flipTo??0,x=>v.textContent=fmtN(x,{dec:2,suffix:' €'}),'power2.out');tl.set(e.querySelector('.tg'),{textContent:o.flipLabel||'modèles gratuits',background:'#fff',color:'#2F66F0'},o.flip)}return e},

  /* ============ CTA / FIN ============ */
  /* Champ commentaire Instagram : mot tapé → « ✓ MOT envoyé » */
  comment(host,t,o){const e=mk(host,`<span class="ig"></span><span class="tx"><span class="ph">${o.ph||'Ajoute un commentaire…'}</span></span><span class="send">➤</span>`,`left:${o.x??0}px;top:${o.y}px;${o.center!==false?'left:50%;transform:translateX(-50%)':''}`,'mb-card mb-field');
    show(e,t,'rise');const tx=e.querySelector('.tx');const at=o.at||t+.4;tl.call(()=>{},[],at);MB.type(tx,at,{text:o.word,dur:o.dur||.6});
    const sent=at+(o.dur||.6)+.25;MB.ripple(e.querySelector('.send'),sent);tl.set(tx,{innerHTML:`<span style="color:#22A35A">✓ « ${o.word} » ${o.sentLabel||'envoyé'}</span>`},sent+.15);return e},
  /* Touches de clavier du mot-clé qui s'enfoncent une à une (E D I T) */
  keys(host,t,o){const e=mk(host,[...o.word].map(c=>`<i>${c}</i>`).join(''),`left:0;right:0;top:${o.y}px;justify-content:center`,'mb-keys');show(e,t,'rise');
    [...e.children].forEach((k,i)=>{const a=t+.3+i*(o.step||.18);tl.to(k,{y:6,duration:.06},a);tl.set(k,{attr:{class:'on'}},a);tl.to(k,{y:0,duration:.1},a+.07)});return e},
  /* Notification DM reçue (« mtech t'a envoyé le guide ») */
  dm(host,t,o){const e=mk(host,`<div class="av" style="background-image:url(${o.avatar||'assets/head.png'})"></div><div style="flex:1"><b style="font-size:28px">${o.name||'@mtech'}</b><div style="font-size:24px;color:var(--gray)">${o.text||'t\'a envoyé le guide 📩'}</div></div>${o.badge!==false?'<span style="width:34px;height:34px;border-radius:50%;background:#E5484D;color:#fff;font-size:18px;font-weight:800;display:flex;align-items:center;justify-content:center">1</span>':''}`,`left:50%;top:${o.y}px;transform:translateX(-50%)`,'mb-card mb-dm');
    tl.fromTo(e,{autoAlpha:0,y:-80},{autoAlpha:1,y:0,duration:.45,ease:'back.out(1.6)'},t);return e},
  /* Carte profil : clic Follow → Following, compteur +1 (ou plus), étincelles */
  follow(host,t,o){const e=mk(host,`<div class="av" style="background-image:url(${o.avatar||'assets/head.png'})"></div><div class="nm">${o.name||'@mtech'} <span style="color:var(--blue)">✔</span></div><div style="font-size:22px;color:var(--gray);margin-top:6px">${o.sub||''}</div><div class="st"><span><b>${o.posts||15}</b>posts</span><span class="f"><b class="fv"></b>abonnés</span><span><b>${o.following||120}</b>suivis</span></div><div class="btn"><span class="lb">S'abonner</span></div>`,`left:50%;top:${o.y}px;transform:translateX(-50%)`,'mb-card mb-profile');
    show(e,t,'rise');const fv=e.querySelector('.fv');const at=o.click||t+1;fv.textContent=fmtN(o.from||1000,{sep:o.sep});MB.ripple(e.querySelector('.btn'),at);
    tl.to(e.querySelector('.btn'),{backgroundColor:'#fff',color:'#121418',boxShadow:'inset 0 0 0 3px #D5D8DF',duration:.2},at+.05);tl.set(e.querySelector('.lb'),{textContent:'✓ Abonné'},at+.05);drive(at+.05,o.dur||.8,o.from||1000,o.to||1001,v=>fv.textContent=fmtN(v,{sep:o.sep}),'power2.out');
    const p=mk(e,'+1 abonné','position:absolute;right:30px;top:20px;font-size:20px;padding:6px 14px','mb-pill blue');show(p,at+.2,'pop');return e},
  /* Feuilles de la ressource (01 SETUP / 02 PROMPTS / 03 LIENS) en éventail */
  sheets(host,t,o){return MB.fan(host,t,{y:o.y,h:o.h||300,spread:o.spread||10,cards:o.items.map(s=>`<div class="mb-sheet"><b>${s.n}</b>${s.label}</div>`)})},
  /* Liste vitrine en 2 colonnes : l'élément en cours encadré, les passés cochés (17 effets) */
  vitrine(host,t,o){const its=o.items;const half=Math.ceil(its.length/2);const col=a=>`<div style="flex:1">${a.map(x=>`<div class="vi" style="display:flex;gap:14px;font-size:24px;color:#A1A5AE;padding:6px 10px;border:2px solid transparent;border-radius:8px"><span class="mb-mono">${x[0]}</span><span>${x[1]}</span><span class="ok" style="margin-left:auto;color:#22A35A;opacity:0">✓</span></div>`).join('')}</div>`;
    const lst=its.map((x,k)=>[String(k+1).padStart(2,'0'),x]);const e=mk(host,col(lst.slice(0,half))+col(lst.slice(half)),`left:${o.x??60}px;right:${o.x??60}px;top:${o.y}px;display:flex;gap:40px`);show(e,t,'fade');
    const vi=[...e.querySelectorAll('.vi')];const ord=[...Array(its.length).keys()].map(k=>k<half?k:k);(o.at||[]).forEach((a,k)=>{const el=vi[k];tl.to(el,{borderColor:'#2F66F0',backgroundColor:'#EEF2FD',color:'#121418',duration:.1},a);if(k)tl.to(vi[k-1],{borderColor:'transparent',backgroundColor:'transparent',color:'#6B6F78',duration:.1},a),tl.to(vi[k-1].querySelector('.ok'),{opacity:1,duration:.1},a)});return e},

  /* ============ PROGRESSION ============ */
  /* Stepper horizontal à N ronds reliés (vidéos 01,03,12) — at:[temps d'activation] */
  stepper(host,t,o){const n=o.n||(o.labels||[]).length;const e=mk(host,Array.from({length:n},(_,k)=>(k?'<div class="ln"><i></i></div>':'')+`<div style="position:relative"><div class="n">${k+1}</div>${o.labels?`<div style="position:absolute;top:70px;left:50%;transform:translateX(-50%);font-size:19px;color:var(--gray);white-space:nowrap">${o.labels[k]}</div>`:''}</div>`).join(''),`left:${o.x??90}px;right:${o.x??90}px;top:${o.y}px`,'mb-stepper');
    show(e,t,'fade');const ns=[...e.querySelectorAll('.n')],ls=[...e.querySelectorAll('.ln i')];(o.at||[]).forEach((a,k)=>{if(k)tl.to(ls[k-1],{scaleX:1,duration:.3},a-.3);tl.to(ns[k],{backgroundColor:'#2F66F0',borderColor:'#2F66F0',color:'#fff',duration:.2},a);tl.fromTo(ns[k],{scale:1},{scale:1.2,duration:.15,yoyo:true,repeat:1,immediateRender:false},a)});return e},
  /* Barre en N segments façon stories (14, 10) — at:[[début,fin]] */
  segments(host,t,o){const e=mk(host,Array.from({length:o.n},()=>'<i><b></b></i>').join(''),`left:${o.x??60}px;right:${o.x??60}px;top:${o.y}px`,'mb-segs');show(e,t,'fade');
    [...e.querySelectorAll('b')].forEach((b,k)=>{const r=(o.at||[])[k];if(r)tl.fromTo(b,{scaleX:0},{scaleX:1,duration:r[1]-r[0],ease:'none',immediateRender:false},r[0])});return e},
  /* Onglets verbes 01 TROUVER · 02 PLACER · 03 VÉRIFIER (20) */
  tabs(host,t,o){const e=mk(host,o.labels.map((l,k)=>`<span>${String(k+1).padStart(2,'0')} / ${l}</span>`).join(''),`left:${o.x??60}px;right:${o.x??60}px;top:${o.y}px`,'mb-tabs');show(e,t,'fade');
    const sp=[...e.children];(o.at||[]).forEach((a,k)=>{sp.forEach((s,j)=>tl.set(s,{attr:{class:j===k?'on':''}},a))});return e},
  /* Rangée d'interrupteurs « 1/6 » qui s'allument (13) */
  toggles(host,t,o){const e=mk(host,`<span class="mb-mono" style="font-size:22px;color:var(--gray);margin-right:14px" class="c"></span>`+Array.from({length:o.n},()=>'<span class="mb-toggle" style="transform:scale(.45);margin:0 -22px"><i></i></span>').join(''),`left:0;right:0;top:${o.y}px;display:flex;justify-content:center;align-items:center`);show(e,t,'fade');
    const lab=e.firstElementChild;lab.textContent='0/'+o.n;const tg=[...e.querySelectorAll('.mb-toggle')];(o.at||[]).forEach((a,k)=>{tl.to(tg[k],{backgroundColor:'#2F66F0',duration:.2},a);tl.to(tg[k].firstElementChild,{x:54,duration:.25},a);tl.set(lab,{textContent:(k+1)+'/'+o.n},a)});return e},
  /* Pagination « 01 / 08 » qui change */
  pager(sel,o){const el=$(sel);(o.at||[]).forEach((a,k)=>tl.set(el,{textContent:String(k+1).padStart(2,'0')+' / '+String(o.n).padStart(2,'0')},a));return el},

  /* ============ TRANSITIONS / FONDS ============ */
  /* Damier bleu qui couvre puis découvre l'écran (≈0,6 s) */
  wipe(host,t,o={}){const e=mk(host,Array.from({length:66},()=>'<i></i>').join(''),'inset:0;z-index:60','mb-wipe');tl.set(e,{autoAlpha:1},t);const c=e.children;
    tl.to(c,{scale:1.02,duration:.25,stagger:{each:.004,from:o.from||'start',grid:[11,6]}},t);tl.to(c,{scale:0,duration:.25,stagger:{each:.004,from:o.from||'start',grid:[11,6]}},t+.4);tl.set(e,{autoAlpha:0},t+.95);return e},
  /* Boule noire 3D qui grossit pour passer au fond nuit */
  ball(host,t){const e=mk(host,'','inset:0;z-index:60;pointer-events:none');e.innerHTML='<div class="mb-ball"></div>';tl.set(e,{autoAlpha:1},t);tl.fromTo(e.firstChild,{scale:0},{scale:14,duration:.6,ease:'power3.in'},t);tl.to(e,{autoAlpha:0,duration:.3},t+.65);return e},
  /* Passage fond nuit à points (on:true) ou retour au blanc */
  night(host,t,o={}){let e=$(host).querySelector(':scope > .mb-night');if(!e){e=document.createElement('div');e.className='mb-night';$(host).prepend(e)}tl.to(e,{opacity:o.on===false?0:1,duration:o.dur||.4},t);tl.to($(host),{color:o.on===false?'#121418':'#ffffff',duration:o.dur||.4},t);return e},
  /* Rayon de lumière qui balaie l'écran */
  ray(host,t){const e=mk(host,'','left:0;top:0;width:100%;height:100%;z-index:49;overflow:hidden;pointer-events:none');e.innerHTML='<div class="mb-ray"></div>';tl.set(e,{autoAlpha:1},t);tl.fromTo(e.firstChild,{x:0},{x:2200,duration:.9,ease:'power2.inOut'},t);tl.set(e,{autoAlpha:0},t+.95);return e},
  /* Zoom à travers un élément vers la scène suivante (zoom-through cut) */
  zoomThrough(sel,t){const el=$(sel);tl.to(el,{scale:4,filter:'blur(18px)',autoAlpha:0,duration:.45,ease:'power3.in'},t);return el},

  /* ============ STYLES DE MONTAGE · PLANCHE + CAMÉRA (reel rakan.builds « 4 styles », 2026-11-15) ============ */
  /* Joue un rush en sprite (tools/short_bleu/make_clip_sprite.py) dans un élément. c = {src,cols,rows,n,fps,loop:'ping'}.
     Sans c (pas encore de rush) : place-holder gris « RUSH ». */
  clip(sel,t0,t1,c){const el=$(sel);if(!c||!c.src){el.classList.add('mb-noclip');return el}
    el.style.background=`url(${c.src}) 0 0/${c.cols*100}% ${c.rows*100}% no-repeat`;const n=c.n,ping=c.loop==='ping',o={f:0};
    const put=f=>{let k=Math.floor(f);if(ping){k=k%(2*n-2);if(k>=n)k=2*n-2-k}else k=k%n;el.style.backgroundPosition=(c.cols>1?(k%c.cols)/(c.cols-1)*100:0)+'% '+(c.rows>1?Math.floor(k/c.cols)/(c.rows-1)*100:0)+'%'};put(0);
    tick(t0,t1-t0,r=>put(r*(t1-t0)*(c.fps||12)));return el},
  /* Planche géante : toute la vidéo est posée dessus, la caméra (MB.rig) vole d'un cadre à l'autre. w/h en px */
  world(host,o){const e=mk(host,'',`left:0;top:0;width:${o.w}px;height:${o.h}px;transform-origin:0 0;${o.bg?'background:'+o.bg:''}`,'mb-world');tl.set(e,{autoAlpha:1},0);return e},
  /* Un cadre de la planche (une « page » 1080x1920 par défaut). Les blocs se créent ensuite DANS ce cadre (host = le cadre). */
  frame(world,o){const e=mk(world,o.html||'',`left:${o.x}px;top:${o.y}px;width:${o.w||1080}px;height:${o.h||1920}px;${o.css||''}`,'mb-frame'+(o.dark?' dark':''));tl.set(e,{autoAlpha:1},0);return e},
  /* Caméra de planche + mascotte qui voyage dessus (réf. rakan.builds, mesuré image par image le 2026-11-15).
     const cam=MB.rig(W,{head:'#me',side:'left'});   head = la tête (calque écran, ex. #me), side = son coin de départ
     cam.go(t,{to:page|élément, dur:1.1, side:'right', rot:-5, dip:.18, bend:1})  → PASSAGE de page :
        la page tourne un peu (rot, pic au milieu) et recule (dip), la caméra file en power3.inOut avec flou de mouvement,
        la tête part en retard (elle « monte » d'abord avec la page) puis file sur un fil courbe TRACÉ SUR LA PLANCHE
        jusqu'à son nouveau coin (side). Les fils restent sur la planche : on les revoit au recul final.
     cam.go(t,{to:'.vid', zoom:1.05, dur:.8, pad:40})  → ZOOM sur un détail de la page (vidéo, timeline, bouton), sans side : la tête ne bouge pas.
     cam.go(t,{to:page, dur:.8})                         → DÉZOOM vers la page entière.
     cam.go(t,{to:page, zoom:1.06, dur:3, ease:'sine.inOut', blur:false}) → poussée lente (vie dans la page).
     cam.fit(t,{pad:140, dy:0, dur:1.4})                 → recul sur toute la planche (récap).
     dur:0 = coupe sèche. Ne jamais animer W ni la tête autrement (le rig écrit leur transform). */
  rig(world,o={}){const w=$(world),head=o.head?$(o.head):null;const st={cx:540,cy:960,s:1,r:0};let side=o.side||'left';
    const AN=o.anchors||{left:[105,1485],right:[975,1485]};const hb=head?[head.offsetLeft+head.offsetWidth/2,head.offsetTop+head.offsetHeight/2]:null;
    const mat=c=>{const a=c.r*Math.PI/180,co=Math.cos(a),si=Math.sin(a);return{co,si,s:c.s,tx:540-c.s*(co*c.cx-si*c.cy),ty:960-c.s*(si*c.cx+co*c.cy)}};
    const apply=c=>{const m=mat(c);w.style.transform=`matrix(${m.co*m.s},${m.si*m.s},${-m.si*m.s},${m.co*m.s},${m.tx},${m.ty})`;return m};
    const w2s=(m,p)=>[m.tx+m.s*(m.co*p[0]-m.si*p[1]),m.ty+m.s*(m.si*p[0]+m.co*p[1])];
    const s2w=(m,q)=>{const x=(q[0]-m.tx)/m.s,y=(q[1]-m.ty)/m.s;return[m.co*x+m.si*y,-m.si*x+m.co*y]};
    const rectOf=sel=>{let el=$(sel);const W=el.offsetWidth,H=el.offsetHeight;let x=0,y=0;while(el&&el!==w){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return{x,y,w:W,h:H}};
    const NS='http://www.w3.org/2000/svg';const svg=document.createElementNS(NS,'svg');svg.setAttribute('width',w.offsetWidth);svg.setAttribute('height',w.offsetHeight);svg.style.cssText='position:absolute;left:0;top:0;overflow:visible;pointer-events:none;z-index:20';w.appendChild(svg);
    w.style.transformOrigin='0 0';apply(st);
    const R={state:st,rectOf,
      go(t,g){const r=g.to?rectOf(g.to):g.rect,pad=g.pad??0,A={...st};
        const B={cx:r.x+r.w/2+(g.dx||0),cy:r.y+r.h/2+(g.dy||0),s:Math.min(1080/(r.w+2*pad),1920/(r.h+2*pad))*(g.zoom||1),r:g.rest||0};
        const d=g.dur??1.1,ns=g.side||side,mA=mat(A),mB=mat(B);let path=null,L=0;
        if(head&&g.side){const P=s2w(mA,AN[side]),Q=s2w(mB,AN[ns]);const dx=Q[0]-P[0],dy=Q[1]-P[1],k=(g.bend??1)*.14;
          const c1=[P[0]+dx*.25-dy*k,P[1]+dy*.25+dx*k],c2=[P[0]+dx*.75-dy*k,P[1]+dy*.75+dx*k];
          path=document.createElementNS(NS,'path');path.setAttribute('d',`M${P} C${c1} ${c2} ${Q}`);path.setAttribute('fill','none');path.setAttribute('stroke',g.color||ACC());path.setAttribute('stroke-width',g.sw||5);path.setAttribute('stroke-linecap','round');svg.appendChild(path);
          L=path.getTotalLength();path.style.strokeDasharray=L;path.style.strokeDashoffset=L}
        const ec=gsap.parseEase(g.ease||'power3.inOut'),eh=gsap.parseEase('power2.inOut'),lag=g.lag??.22,rot=g.rot??0,dip=g.dip??0;
        const step=p=>{const e=ec(p),bump=Math.sin(Math.PI*p);const m=apply({cx:A.cx+(B.cx-A.cx)*e,cy:A.cy+(B.cy-A.cy)*e,s:(A.s+(B.s-A.s)*e)*(1-dip*bump),r:A.r+(B.r-A.r)*e+rot*bump});
          if(path){const h=p<lag?0:eh((p-lag)/(1-lag));path.style.strokeDashoffset=L*(1-h);const q=path.getPointAtLength(L*h),sc=w2s(m,[q.x,q.y]);head.style.transform=`translate(${sc[0]-hb[0]}px,${sc[1]-hb[1]}px)`}};
        tick(t,d,step);
        if(d>=.5&&g.blur!==false){const b=g.blur||(g.side?6:3);tl.fromTo(w,{filter:'blur(0px)'},{filter:`blur(${b}px)`,duration:d*.4,ease:'power1.in',immediateRender:false},t);tl.to(w,{filter:'blur(0px)',duration:d*.4,ease:'power1.out'},t+d*.6);tl.set(w,{filter:'none'},t+d+.01)}
        Object.assign(st,B);side=ns;return R},
      fit(t,g={}){return R.go(t,{rect:{x:0,y:0,w:w.offsetWidth,h:w.offsetHeight},pad:g.pad??140,dy:g.dy||0,dur:g.dur??1.4,rot:g.rot??0,dip:0,ease:g.ease})},
      cut(t,g){return R.go(t,{...g,dur:0})}};
    if(o.start)R.go(0,{...o.start,dur:0});return R},
  /* Viseur caméra : 4 coins en équerre + « ● CAM · CLAUDE » qui clignote + ligne mono (4 STYLES · 1 CAMÉRA · 0 LOGICIEL) */
  viewfinder(host,t,o={}){const e=mk(host,`<s class="a"></s><s class="b"></s><s class="c"></s><s class="d"></s><div class="lb mb-mono"><i></i>${o.label||'CAM · CLAUDE'}</div>${o.sub?`<div class="sb mb-mono">${o.sub}</div>`:''}`,`left:${o.x??60}px;top:${o.y??110}px;width:${o.w||960}px;height:${o.h||1080}px`,'mb-vf');
    tl.set(e,{autoAlpha:1},t);tl.fromTo(e.querySelectorAll('s'),{scale:1.3,autoAlpha:0},{scale:1,autoAlpha:1,duration:.4,ease:'power3.out',stagger:.05},t);
    show(e.querySelector('.lb'),t+.2,'fade');if(o.sub)show(e.querySelector('.sb'),o.subAt||t+.8,'blur');
    tl.fromTo(e.querySelector('.lb i'),{opacity:1},{opacity:.15,duration:.4,repeat:Math.ceil((o.blink||6)/.4),yoyo:true,ease:'steps(1)',immediateRender:false},t+.3);return e},
  /* En-tête de chapitre : tirets de progression à gauche (n, i) + crédit de la source + pilule « 01 · UI WORLD » à droite */
  chapPill(host,t,o){const n=o.n||4,i=o.i||1;const e=mk(host,`<div><div class="ds">${Array.from({length:n},(_,k)=>`<i class="${k<i?'on':''}"></i>`).join('')}</div>${o.credit?`<div class="cr">${o.credit}</div>`:''}</div><span class="mb-pill blue pl mb-mono">${o.num||String(i).padStart(2,'0')} · ${o.label||''}</span>`,`left:${o.x??50}px;right:${o.x??50}px;top:${o.y??70}px`,'mb-chp');show(e,t,'fade');
    const ds=e.querySelectorAll('.ds i');if(ds[i-1])tl.fromTo(ds[i-1],{scaleX:0},{scaleX:1,duration:.4,immediateRender:false},t+.1);tl.fromTo(e.querySelector('.pl'),{autoAlpha:0,x:40},{autoAlpha:1,x:0,duration:.4,ease:'back.out(2)'},t+.1);return e},
  /* Liste numérotée qui se construit (01 UI world / 02 Phone mock-up…) — at:[temps de chaque ligne] */
  numlist(host,t,o){const e=mk(host,o.items.map((x,k)=>`<div class="it"><span class="mb-mono n">${String(k+1).padStart(2,'0')}</span><span>${x}</span></div>`).join(''),`left:${o.x??80}px;top:${o.y}px;width:${o.w||820}px`,'mb-nl');tl.set(e,{autoAlpha:1},t);
    [...e.children].forEach((it,k)=>{const a=(o.at||[])[k]??t+k*.3;tl.fromTo(it,{autoAlpha:0,x:-40},{autoAlpha:1,x:0,duration:.4,ease:'power3.out'},a)});return e},
  /* STYLE 1 · UI World : le rush joue dans une fenêtre d'éditeur (fichiers, 3 pistes, tête de lecture, Render/Captions/Cut).
     click = temps du clic sur Render (à coupler avec MB.cursor). play = durée de lecture du rush */
  editorUI(host,t,o){const files=o.files||['Raw Footage','References','Exports','voice.mp3'];
    const e=mk(host,`<div class="bar"><s></s><s></s><s></s><span class="mb-mono">${o.title||'CLAUDE · EDITOR'}</span></div><div class="bd"><div class="vid"></div><div class="fl">${files.map((f,k)=>`<div class="${k?'':'on'}"><i></i>${f}</div>`).join('')}</div></div><div class="tk"><div class="r"><b class="a"></b><b class="a"></b><b class="a"></b></div><div class="r"><b class="k"></b><b class="k"></b></div><div class="r"><b class="g"></b></div><i class="ph"></i></div><div class="bt"><span class="rd">${o.btn||'Render'}</span><span>Captions</span><span>Cut</span><em></em></div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||900}px`,'mb-card mb-ed');
    show(e,t,o.in||'card');MB.clip(e.querySelector('.vid'),o.t0??t,o.t1??t+(o.play||6),o.clip);
    tl.fromTo(e.querySelector('.ph'),{left:'4%'},{left:'96%',duration:o.play||6,ease:'none',immediateRender:false},t);
    if(o.click){const b=e.querySelector('.rd');MB.ripple(b,o.click);tl.fromTo(b,{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1,immediateRender:false},o.click);tl.set(b,{textContent:o.done||'✓ Rendu'},o.click+.5)}return e},
  /* STYLE 2 · Phone mock-up : le rush joue dans un téléphone qui s'incline doucement (icônes ♥ 💬 ↗, sous-titre lime, barre de lecture) */
  phoneClip(host,t,o){const W=o.w||460;const e=mk(host,`<div class="scr"><div class="vid"></div><div class="ic"><i></i><i></i><i></i></div>${o.caption?`<span class="cp">${o.caption}</span>`:''}<div class="pg"><i></i></div></div>`,`left:${o.x}px;top:${o.y}px;width:${W}px;height:${Math.round(W*2.05)}px`,'mb-phn');
    show(e,t,o.in||'rise');const play=o.play||6;MB.clip(e.querySelector('.vid'),o.t0??t,o.t1??t+play,o.clip);
    tl.fromTo(e.querySelector('.pg i'),{scaleX:0},{scaleX:1,duration:play,ease:'none'},t);
    if(o.tilt!==false)tl.fromTo(e,{rotation:-3},{rotation:3,duration:play,ease:'sine.inOut',immediateRender:false},t);
    if(o.caption)show(e.querySelector('.cp'),o.capAt||t+.6,'pop');return e},
  /* STYLE 3 · Frame break : le rush dans un cadre bleu, puis à `at` la personne (sprite détouré --cutout) sort du cadre.
     clip = rush normal, cutout = même rush détouré (mêmes --start/--dur/--w/--h) */
  frameBreak(host,t,o){const W=o.w||680,H=o.h||640;const e=mk(host,`<div class="fr"><div class="vid bg"></div></div><div class="vid fg"></div><div class="lb mb-mono">${o.label||`FRAME 03 · ${W}×${H}`}</div>`,`left:${o.x}px;top:${o.y}px;width:${W}px;height:${H}px`,'mb-fb');
    show(e,t,o.in||'pop');const bg=e.querySelector('.bg'),fg=e.querySelector('.fg'),t1=o.t1??t+(o.play||6);
    MB.clip(bg,o.t0??t,t1,o.clip);MB.clip(fg,o.t0??t,t1,o.cutout);const at=o.at||t+1;
    tl.fromTo(fg,{clipPath:'inset(0% 0% 0% 0%)',scale:1},{clipPath:'inset(-70% -40% 0% -40%)',scale:o.pop||1.2,duration:.55,ease:'back.out(1.6)',immediateRender:false},at);return e},
  /* STYLE 4 · Chart grow : rush en carte haute à gauche + « +340 % » qui compte + barres qui poussent, la dernière en bleu */
  chartClip(host,t,o){const v=o.vals||[22,30,38,52,100],mx=Math.max(...v),col=o.color||ACC();const e=mk(host,`<div class="vid"></div><div class="rt"><div class="mb-mono k">${o.kicker||'VUES / SEMAINE · EXEMPLE'}</div><div class="n"></div><div class="ch">${v.map(x=>`<i style="height:${x/mx*100}%"></i>`).join('')}</div><div class="ax mb-mono">${v.map((_,k)=>`<span>S${k+1}</span>`).join('')}</div></div>`,`left:${o.x}px;top:${o.y}px;width:${o.w||900}px;height:${o.h||620}px`,'mb-cc');
    show(e,t,o.in||'rise');MB.clip(e.querySelector('.vid'),o.t0??t,o.t1??t+(o.play||6),o.clip);
    const bars=[...e.querySelectorAll('.ch i')],n=e.querySelector('.n'),at=o.at||t+.4,d=o.dur||2.4;
    drive(at,d,0,1,p=>{bars.forEach((b,k)=>{b.style.transform=`scaleY(${Math.max(0,Math.min(1,p*bars.length-k))})`});n.textContent='+'+Math.round((o.to||340)*p)+NB+'%'},'power1.inOut');
    tl.to(bars[bars.length-1],{backgroundColor:col,duration:.3},at+d-.3);return e},
  /* Plan choc plein écran sombre : phrase blanche, [mot] souligné lime qui se dessine (« [Zéro] logiciel de montage ») */
  punch(host,t,o){const e=mk(host,`<div class="tx">${o.text.replace(/\[(.+?)\]/g,'<span class="u">$1<i></i></span>')}</div>`,'left:0;top:0;width:100%;height:100%','mb-punch');
    show(e,t,'fade');show(e.querySelector('.tx'),t+.1,'blur');tl.fromTo(e.querySelectorAll('.u i'),{scaleX:0},{scaleX:1,duration:.4,ease:'power2.out'},o.at||t+.6);return e},
  /* CTA « Écris / STYLE (bloc lime) / en commentaire » + pilule profil (@ + Suivre → Abonné ✓ au clic) */
  ctaWord(host,t,o){const e=mk(host,`<div class="pre">${o.pre||'Écris'}</div><div class="wd">${o.word}</div><div class="sub">${o.sub||'en commentaire'}</div>${o.handle!==false?`<div class="hd mb-card"><span class="av" style="background-image:url(${o.avatar||'assets/head.png'})"></span><b>${o.handle||'@mtech'}</b><span class="fb">${o.btn||'Suivre'}</span></div>`:''}`,`left:0;right:0;top:${o.y??380}px`,'mb-cta');
    tl.set(e,{autoAlpha:1},t);show(e.querySelector('.pre'),t,'blur');tl.fromTo(e.querySelector('.wd'),{autoAlpha:0,scale:.5,rotation:-4},{autoAlpha:1,scale:1,rotation:0,duration:.5,ease:'back.out(2.2)'},t+.25);show(e.querySelector('.sub'),t+.6,'blur');
    const hd=e.querySelector('.hd');if(hd){show(hd,o.handleAt||t+1,'rise');if(o.click){const b=hd.querySelector('.fb');MB.ripple(b,o.click);tl.to(b,{backgroundColor:'#EDEEF2',color:'#121418',duration:.2},o.click+.05);tl.set(b,{textContent:o.done||'Abonné ✓'},o.click+.05)}}return e},
  };
  /* option universelle `out` : tout bloc créé disparaît à o.out (fondu 0,3 s) */
  Object.keys(MB).forEach(k=>{const f=MB[k];if(typeof f!=='function'||['mk','show','hide','fmtN','drive','tick','pos','$','$$','tags','sheets'].includes(k))return;
    MB[k]=function(a,b,o){const r=f.apply(MB,arguments);if(o&&typeof o==='object'&&o.out&&r&&r.nodeType===1&&!r.__out){r.__out=1;hide(r,o.out)}return r}});
  return MB;
}
if(typeof module!=='undefined')module.exports=MBlocks;
