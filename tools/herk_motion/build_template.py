# -*- coding: utf-8 -*-
"""Génère index.html + compositions/*.html pour adobe-gratuit.
Toutes les heures sont en temps master (secondes de la voix). at(t) les convertit en local.
python build.py
"""
from pathlib import Path

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
TOTAL = 59.5
VO_DUR = 56.92

# (id, start, html, js)  — la durée = start suivant - start
SCENES = []


def scene(sid, start, html, js, pose=None, pose2=None, pose_h=700):
    """pose = sticker de Zaki (assets/poses/<pose>.png) posé en bas ; pose2 = (pose, t) bascule en cours de scène."""
    SCENES.append((sid, start, html, js, pose, pose2, pose_h))


# ---------- helpers JS communs (injectés dans chaque scène) ----------
PRELUDE = """
const at = (t) => Math.max(0.04, +(t - S).toFixed(3));
const q = (s) => scope + s;
// carrier : le 1er mot arrive de loin (expo.out), les suivants décroissent
const carrier = (sel, t, dx = 360) => tl.from(q(sel), { x: dx, opacity: 0, filter: 'blur(14px)', duration: 0.33, ease: 'expo.out' }, at(t - 0.08));
const pop = (sel, t, extra = {}) => tl.from(q(sel), Object.assign({ y: 40, opacity: 0, scale: 0.85, duration: 0.33, ease: 'expo.out' }, extra), at(t - 0.08));
const fade = (sel, t, d = 0.4) => tl.from(q(sel), { opacity: 0, y: 14, duration: d, ease: 'power2.out' }, at(t - 0.05));
const slam = (sel, t, from = 2.6) => tl.from(q(sel), { scale: from, opacity: 0, filter: 'blur(24px)', duration: 0.45, ease: 'expo.out' }, at(t - 0.12));
const strike = (sel, t) => tl.from(q(sel), { scaleX: 0, duration: 0.28, ease: 'power3.out' }, at(t));
const typeOn = (sel, text, t, cps = 34) => { const el = document.querySelector(q(sel)); if (!el) return; for (let i = 0; i <= text.length; i++) tl.call((n) => { el.textContent = text.slice(0, n); }, [i], at(t) + i / cps); };
// ---- effets Editor V1 (NextPhase), voir le bloc EFFETS EDITOR V1 côté Python ----
const FR = 1 / 30;
// son explicite : sfx(t, 'hit'|'impact'|'swish'|'glitch'|'riser'|'subboom'|'click'...) ; sans effet à l'écran, lu par sfx_mix.py
const sfx = () => {};
// tout bouge : zoom lent (rate = +5,5 %/s), mise au point qui part du flou sur 9 images, coups de zoom [[t, échelle]]
const alive = (sel, t0, t1, o = {}) => { const r = o.rate ?? 0.055, d = t1 - t0, s0 = o.from ?? 1;
  tl.fromTo(q(sel), { scale: s0 }, { scale: s0 + r * d, duration: d, ease: 'none', immediateRender: false }, at(t0));
  if (o.focus !== false) tl.fromTo(q(sel), { filter: 'blur(14px)' }, { filter: 'blur(0px)', duration: 9 * FR, ease: 'power2.out', immediateRender: false }, at(t0));
  (o.punch || []).forEach(([tp, sc]) => { tl.set(q(sel), { scale: sc }, at(tp)); tl.fromTo(q(sel), { scale: sc }, { scale: sc + r * (t1 - tp), duration: t1 - tp, ease: 'none', immediateRender: false }, at(tp)); }); };
// rafale d'images calée sur les mots : times = début de chaque image (une image toutes les 0,6 à 1,5 s), end = fin de la dernière
const seq = (sel, times, end, o = {}) => times.forEach((t, i) => { const it = sel + ' .sq:nth-child(' + (i + 1) + ')', t1 = times[i + 1] ?? end;
  tl.set(q(it), { opacity: 1 }, at(t)); if (i + 1 < times.length) tl.set(q(it), { opacity: 0 }, at(t1)); alive(it, t, t1, o); });
// mosaïque 3x3 : la nouvelle image arrive case par case, chaque case = 1 image blanche puis la photo
const mosaic = (sel, t) => [...document.querySelectorAll(q(sel) + ' .mz-p')].sort((a, b) => a.dataset.k - b.dataset.k).forEach((p, k) => {
  const tf = at(t) + k * FR, w = p.querySelector('.mz-w'), im = p.querySelector('.mz-i');
  tl.set(w, { opacity: 1 }, tf); tl.set(w, { opacity: 0 }, tf + FR); tl.set(im, { opacity: 1 }, tf + FR); });
// pop collage : une carte par mot, un cadre blanc 1 image avant chaque carte, la pile pousse doucement
const popCards = (sel, times, end) => { document.querySelectorAll(q(sel) + ' .pc').forEach((c, i) => { if (times[i] == null) return;
  tl.set(c, { opacity: 1 }, at(times[i]) - FR); tl.set(c.querySelector('.pc-w'), { opacity: 1 }, at(times[i]) - FR);
  tl.set(c.querySelector('.pc-w'), { opacity: 0 }, at(times[i])); tl.set(c.querySelector('.pc-c'), { opacity: 1 }, at(times[i])); });
  tl.fromTo(q(sel), { scale: 1 }, { scale: 1.05, duration: end - times[0], ease: 'none', immediateRender: false }, at(times[0])); };
// flash négatif : 1 image en négatif + 1 image surexposée, puis retour. sel = la photo / la pile / le mur (pas '.wrap' :
// l'entrée et la sortie floues de la scène écrasent son filtre). Le placer sur un mot ou juste avant la coupe.
const negFlash = (t, sel) => { tl.set(q(sel), { filter: 'invert(1)' }, at(t)); tl.set(q(sel), { filter: 'brightness(2.4) contrast(0.8) blur(3px)' }, at(t) + FR); tl.set(q(sel), { filter: 'none' }, at(t) + 2 * FR); };
// mot géant DERRIÈRE le sticker (le sticker passe devant les lettres), arrive sur le mot dit puis respire
const mega = (sel, t, end) => { tl.fromTo(q(sel), { scale: 1.4, opacity: 0, filter: 'blur(24px)' }, { scale: 1, opacity: 1, filter: 'blur(0px)', duration: 0.35, ease: 'expo.out', immediateRender: false }, at(t) - 2 * FR);
  if (end) tl.to(q(sel), { scale: 1.06, duration: end - t - 0.3, ease: 'none' }, at(t) + 0.33); };
// décor qui change derrière le sticker : une mosaïque par image, sur les mots (times[i] pour l'image i)
const world = (sel, times, end) => { times.forEach((t, i) => mosaic(sel + '-' + i, t)); alive(sel, times[0], end, { focus: false, rate: 0.03 }); };
// carte noire : tout passe au noir, un petit mot seul (« rien », « zéro »)
const blackCard = (sel, t0, t1) => { tl.set(q(sel), { opacity: 1 }, at(t0)); tl.fromTo(q(sel + ' span'), { opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, at(t0) + 2 * FR);
  if (t1) tl.set(q(sel), { opacity: 0 }, at(t1)); };
// glitch : 3-4 images cassées (treat.py --glitch 4), 1 image chacune
const glitch = (sel, t) => document.querySelectorAll(q(sel) + ' img').forEach((im, i) => { tl.set(im, { opacity: 1 }, at(t) + i * FR); tl.set(im, { opacity: 0 }, at(t) + (i + 1) * FR); });
// stroboscope : images de même forme, step images chacune, un carré blanc qui saute de l'une à l'autre
const strobe = (sel, t0, step = 2) => { const its = document.querySelectorAll(q(sel) + ' .sb-i'), sq = document.querySelector(q(sel) + ' .sb-sq');
  const pos = [[22, 30], [64, 58], [38, 72], [70, 24], [28, 50], [60, 40], [45, 20], [30, 66]];
  its.forEach((im, i) => { const a = at(t0) + i * step * FR; tl.set(im, { opacity: 1 }, a); tl.set(im, { opacity: 0 }, a + step * FR);
    tl.set(sq, { left: pos[i % 8][0] + '%', top: pos[i % 8][1] + '%', opacity: 1 }, a); });
  tl.set(sq, { opacity: 0 }, at(t0) + its.length * step * FR); };
// terminal : la commande se tape, puis les lignes tombent (rowsAt = un temps par ligne, sinon toutes les 0,15 s)
const terminal = (sel, t, cmd, rowsAt = [], cps = 26) => { typeOn(sel + ' .tm-c', cmd, t, cps); const t0 = t + cmd.length / cps + 0.15;
  document.querySelectorAll(q(sel) + ' .tm-r').forEach((r, i) => tl.fromTo(r, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.15, immediateRender: false }, at(rowsAt[i] ?? t0 + i * 0.15)));
  tl.fromTo(q(sel + ' .tm-r.hl .tm-m'), { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: 'power2.out', immediateRender: false }, at(rowsAt[rowsAt.length - 1] ?? t0) + 0.2); };
// code qui défile puis s'arrête
const codeScroll = (sel, t0, t1, px = 600) => tl.fromTo(q(sel + ' pre'), { y: 0 }, { y: -px, duration: t1 - t0, ease: 'power2.inOut', immediateRender: false }, at(t0));
// boîte de commentaire (CTA « commente X ») : le mot s'écrit, le curseur clignote, le bouton s'allume. Jamais de faux commentaires.
const commentBox = (sel, t, word, cps = 9) => { tl.set(q(sel + ' .cb-ph'), { opacity: 0 }, at(t)); typeOn(sel + ' .cb-t', word, t, cps);
  tl.fromTo(q(sel + ' .cb-k'), { opacity: 1 }, { opacity: 0, duration: 0.4, ease: 'steps(1)', repeat: 9, yoyo: true, immediateRender: false }, at(t) - 0.6);
  tl.to(q(sel + ' .cb-b'), { backgroundColor: '#ffd84a', color: '#000', duration: 0.12 }, at(t) + word.length / cps + 0.1); };
// musique (si sfx_mix.py --musique) : music(t0, t1, 'cut') = coupée net sous la punchline, 'down' = baissée. Rien à l'écran.
const music = () => {};
// mur 3D : un plan de cartes en perspective qui glisse avec un flou de mouvement (« partout », « tout le monde »)
const wall = (sel, t0, t1) => { gsap.set(q(sel + ' .wl-plane'), { rotationX: 52, rotationZ: -22, x: 320, y: -160 });
  tl.fromTo(q(sel + ' .wl-plane'), { x: 320, y: -160, filter: 'blur(6px)' }, { x: -320, y: 160, filter: 'blur(0px)', duration: t1 - t0, ease: 'power3.out', immediateRender: false }, at(t0)); };
"""

# ---------- EFFETS EDITOR V1 (repris de NextPhase Editor V1, 2026-10-22) ----------
# Images : toujours passées par tools/herk_motion/treat.py (photo) ou clip.py (vidéo), jamais brutes.
# Les id doivent être uniques dans toute la vidéo : les préfixer par la scène (ex. "s03-ph").
import random as _rnd


def media(src, cls="", vid_dur=None, start=0, vid=None):
    """<img> ou <video>. Vidéo : vid = id unique (obligatoire, sinon figée au rendu), vid_dur = durée dans la scène (s)."""
    if src.endswith((".mp4", ".webm")):
        assert vid, "une vidéo a besoin d'un id unique (vid=...)"
        return (f'<video id="{vid}" class="clip {cls}" src="{src}" muted playsinline data-start="{start}" '
                f'data-duration="{vid_dur}" data-track-index="0"></video>')
    return f'<img class="{cls}" src="{src}">'


def photo(pid, src, shade=True, vid_dur=None):
    """Photo/vidéo plein cadre, sous le texte (mettre AVANT la <div class="col">). JS : alive('#pid', t0, t1)."""
    return f'<div class="ph{" shade" if shade else ""}" id="{pid}">{media(src, vid_dur=vid_dur, vid=pid + "-v")}</div>'


def seq_html(sid, srcs, shade=True):
    """Rafale d'images plein cadre (photos traitées). JS : seq('#sid', [t1, t2, ...], fin)."""
    items = "".join(f'<div class="sq" style="background-image:url({s})"></div>' for s in srcs)
    return f'<div class="ph seqbox{" shade" if shade else ""}" id="{sid}">{items}</div>'


def mosaic_html(mid, src, under=None, cols=3, rows=3, seed=1):
    """Mosaïque 3x3 : src arrive case par case par-dessus under (image d'avant, ou fond noir). JS : mosaic('#mid', t)."""
    order = list(range(cols * rows)); _rnd.Random(seed).shuffle(order)
    pw, ph = W / cols, H / rows
    panes = []
    for k, p in enumerate(order):
        x0, y0 = round((p % cols) * pw), round((p // cols) * ph)
        x1, y1 = round((p % cols + 1) * pw), round((p // cols + 1) * ph)
        panes.append(f'<div class="mz-p" data-k="{k}" style="left:{x0}px;top:{y0}px;width:{x1 - x0}px;height:{y1 - y0}px">'
                     f'<div class="mz-i" style="left:{-x0}px;top:{-y0}px;width:{W}px;height:{H}px;background-image:url({src})"></div>'
                     f'<div class="mz-w"></div></div>')
    base = f'<img class="mz-under" src="{under}">' if under else ""
    grid = "".join(f'<i class="mz-gx" style="left:{round(i * pw)}px"></i>' for i in range(1, cols)) + \
           "".join(f'<i class="mz-gy" style="top:{round(i * ph)}px"></i>' for i in range(1, rows))
    return f'<div class="mz" id="{mid}">{base}{"".join(panes)}{grid}</div>'


def pop_html(cid, cards):
    """Pop collage. cards = [(contenu_html, x, y, largeur, rotation)] ; x, y = centre en px.
    Contenu : media("assets/x.jpg") ou du texte / une icône. JS : popCards('#cid', [t1, t2, ...], fin)."""
    out = []
    for html, x, y, w, rot in cards:
        out.append(f'<div class="pc" style="left:{x - w // 2}px;top:{y}px;width:{w}px;transform:translateY(-50%) rotate({rot}deg)">'
                   f'<div class="pc-c">{html}</div><div class="pc-w"></div></div>')
    return f'<div class="pcs" id="{cid}">{"".join(out)}</div>'


def wall_html(wid, srcs, cols=4, tile_w=520):
    """Mur 3D de cartes (vraies captures / photos traitées), répétées pour remplir. JS : wall('#wid', t0, t1)."""
    th = round(tile_w * 0.62); rows = max(8, -(-len(srcs) * 2 // cols))
    cells = "".join(f'<i style="background-image:url({srcs[(r * cols + k + r) % len(srcs)]});left:{k * (tile_w + 30) + (r % 2) * tile_w * 0.35:.0f}px;'
                    f'top:{r * (th + 30)}px;width:{tile_w}px;height:{th}px"></i>' for r in range(rows) for k in range(cols))
    pw, ph = cols * (tile_w + 30) + tile_w, rows * (th + 30)
    return (f'<div class="wl" id="{wid}"><div class="wl-plane" style="left:{(W - pw) / 2:.0f}px;top:{(H - ph) / 2:.0f}px;'
            f'width:{pw}px;height:{ph}px">{cells}</div></div>')


# ---------- EFFETS EDITOR V1, lot 2 (2026-10-22) ----------
def mega_html(mid, text, color="#e10b1f", size=520, y=1240):
    """Mot géant derrière le sticker (y = centre du mot en px ; la tête du sticker est vers 1250-1350). JS : mega('#mid', t, fin)."""
    return f'<div class="mega" id="{mid}" style="top:{y}px;font-size:{size}px;color:{color}">{text}</div>'


def world_html(wid, srcs):
    """Décor plein cadre qui change derrière le sticker, une mosaïque par image. JS : world('#wid', [t1, t2, ...], fin)."""
    return f'<div class="ph shade world" id="{wid}">' + "".join(mosaic_html(f"{wid}-{i}", s, seed=i + 1) for i, s in enumerate(srcs)) + "</div>"


def black_html(bid, word, size=72):
    """Carte noire plein écran (passe aussi devant le sticker). JS : blackCard('#bid', t0, t1)."""
    return f'<div class="blk" id="{bid}"><span class="mono" style="font-size:{size}px">{word}</span></div>'


def glitch_html(gid, src, n=4):
    """Glitch : src = l'image passée par treat.py --glitch 4 (lit src_0..src_3). JS : glitch('#gid', t)."""
    base, ext = src.rsplit(".", 1)
    return f'<div class="glt" id="{gid}">' + "".join(f'<img src="{base}_{k}.{ext}">' for k in range(n)) + "</div>"


def strobe_html(sid, srcs, fit="cover", bg="#060607"):
    """Stroboscope : images de MÊME FORME (tous ronds, tous logos...). fit="contain" pour des logos centrés,
    bg = fond derrière (mettre "#F1F0EC" si un logo est noir). Pas dans les 0,5 1res s d'une scène. JS : strobe('#sid', t0)."""
    its = "".join(f'<div class="sb-i" style="background-image:url({s});background-color:{bg};background-size:{"62%" if fit == "contain" else "cover"}"></div>' for s in srcs)
    return f'<div class="sb" id="{sid}">{its}<i class="sb-sq"></i></div>'


def term_html(tid, rows, title="terminal", hl=None):
    """Terminal rebâti avec de VRAIES données. rows = lignes de sortie ; hl = index de la ligne surlignée en jaune.
    JS : terminal('#tid', t, "commande", [t_ligne1, ...])."""
    from html import escape
    r = "".join(f'<div class="tm-r{" hl" if i == hl else ""}"><i class="tm-m"></i><span>{escape(x)}</span></div>' for i, x in enumerate(rows))
    return (f'<div class="glass tm" id="{tid}"><div class="bar"><i></i><i></i><i></i><span class="mono bar-t">{title}</span></div>'
            f'<div class="tm-l mono"><span class="tm-p">$</span> <span class="tm-c"></span></div>{r}</div>')


def code_html(cid, code, title="code"):
    """Fenêtre de code qui défile (vrai code). JS : codeScroll('#cid', t0, t1, px)."""
    from html import escape
    return (f'<div class="glass tm cd" id="{cid}"><div class="bar"><i></i><i></i><i></i><span class="mono bar-t">{title}</span></div>'
            f'<div class="cd-v"><pre class="mono">{escape(code)}</pre></div></div>')


def comment_html(cid, placeholder="Ajouter un commentaire…"):
    """Boîte de commentaire pour le CTA. JS : commentBox('#cid', t, "SKILL")."""
    return (f'<div class="cb" id="{cid}"><div class="cb-a"></div><div class="cb-f"><span class="cb-ph">{placeholder}</span>'
            f'<span class="cb-t mono"></span><i class="cb-k"></i></div><div class="cb-b mono">Publier</div></div>')


# =====================================================================
# 1 — HOOK APPS
def app_row(i, logo, name, size):
    return (f'<div class="app" id="r{i}"><div class="app-in"><img class="ico i110" src="assets/logos/{logo}">'
            f'<span class="chrome {size}">{name}</span></div><i class="ul red" id="u{i}"></i></div>')

scene("s01-hook", 0.0, f"""
<div class="col">
  <div class="mono eyebrow" id="ey"></div>
  <div class="stack">
    {app_row(1, 'photoshop.svg', 'PHOTOSHOP', 't110')}
    {app_row(2, 'after-effects.svg', 'AFTER EFFECTS', 't88')}
    {app_row(3, 'premiere.svg', 'PREMIERE', 't110')}
  </div>
  <div class="mono t56 dim" id="cie">&amp; COMPAGNIE</div>
</div>
""", """
typeOn('#ey', 'VOICI COMMENT UTILISER', 0.0, 40);
tl.from(q('#ey'), { opacity: 0, duration: 0.2 }, 0);
carrier('#r1', 0.94); strike('#u1', 1.3);
carrier('#r2', 1.90, 120); strike('#u2', 2.3);
carrier('#r3', 2.80, 60); strike('#u3', 3.1);
fade('#cie', 3.26);
""", pose="pointe_camera")

# 2 — 0 CENTIME
scene("s02-zero", 3.70, """
<div class="col">
  <div class="mono t60 dim" id="sp">SANS PAYER UN SEUL</div>
  <div class="yellow-num t560" id="z">0</div>
  <div class="mono t64 rowc" id="ct">CENTIME À <img class="ico i64" src="assets/logos/adobe.svg"><span class="red-t">ADOBE</span></div>
</div>
""", """
fade('#sp', 3.72);
slam('#z', 4.40, 3.2);
pop('#ct', 4.90);
tl.to(q('#z'), { scale: 1.06, duration: 1.2, ease: 'sine.inOut' }, at(4.8));
""", pose="doigt_leve")

# 3 — 78 € / MOIS
def tline(logo, name, dots):
    return f'<div class="mono t36 faint line"><img class="ico i44" src="assets/logos/{logo}"><span>{name} {dots} ✓</span></div>'

scene("s03-mois", 6.14, f"""
<div class="col">
  <div class="mono t56 dim" id="nm">NORMALEMENT</div>
  <div class="glass ticket" id="tk">
    <div class="mono t40 row-h rowc"><img class="ico i48" src="assets/logos/adobe.svg">PACK ADOBE · TOUT INCLUS</div>
    <div class="dash"></div>
    {tline('photoshop.svg', 'PHOTOSHOP', '.........')}
    {tline('after-effects.svg', 'AFTER EFFECTS', '.....')}
    {tline('premiere.svg', 'PREMIERE', '..........')}
    <div class="mono t36 faint line"><img class="ico i44" src="assets/logos/illustrator.svg"><img class="ico i44" src="assets/logos/lightroom.svg"><img class="ico i44" src="assets/logos/indesign.svg"><img class="ico i44" src="assets/logos/acrobat.svg"><span>+ LE RESTE ✓</span></div>
    <div class="dash"></div>
    <div class="price"><span class="mono red-t t160" id="pr">0 €</span><span class="mono t60 dim" id="pm">/ MOIS</span></div>
  </div>
</div>
""", """
fade('#nm', 6.14);
tl.from(q('#tk'), { y: 160, opacity: 0, duration: 0.6, ease: 'power3.out' }, at(6.70));
tl.from(q('.line'), { opacity: 0, x: -30, duration: 0.25, stagger: 0.12, ease: 'power2.out' }, at(7.0));
const el = document.querySelector(q('#pr')); const o = { v: 0 };
tl.to(o, { v: 78, duration: 0.55, ease: 'power2.out', onUpdate: () => { el.textContent = Math.round(o.v) + ' €'; } }, at(7.74));
tl.from(q('#pr'), { scale: 0.7, duration: 0.55, ease: 'back.out(1.6)' }, at(7.74));
pop('#pm', 9.04);
""", pose="sceptique")

# 4 — 1000 € / AN (callback ticket)
scene("s04-an", 9.60, """
<div class="col">
  <div class="mono t56 dim" id="pq">PRESQUE</div>
  <div class="glass ticket ticket-sm" id="tk">
    <div class="mono t40 row-h rowc"><img class="ico i48" src="assets/logos/adobe.svg">PACK ADOBE · 12 MOIS</div>
    <div class="dash"></div>
    <div class="price"><span class="mono red-t t140" id="pr">1 000 €</span></div>
    <div class="mono t72 dim center" id="pa">/ AN</div>
  </div>
</div>
""", """
fade('#pq', 9.60);
tl.from(q('#tk'), { scale: 0.85, opacity: 0, duration: 0.35, ease: 'power3.out' }, at(9.62));
slam('#pr', 9.90, 1.8);
tl.to(q('#tk'), { x: 10, duration: 0.05, repeat: 5, yoyo: true, ease: 'none' }, at(10.2));
pop('#pa', 10.58);
""", pose="peur_sueur")

# 5 — MAIS POUR 0 € (sans avatar : plein écran)
scene("s05-zero-euro", 11.14, """
<div class="flash" id="fl"></div>
<div class="col">
  <div class="mono t64 dim" id="mp">MAIS POUR</div>
  <div class="yellow-num t560" id="z">0 €</div>
</div>
""", """
tl.fromTo(q('#fl'), { opacity: 1 }, { opacity: 0, duration: 0.35, ease: 'power2.out' }, 0);
fade('#mp', 11.14, 0.25);
slam('#z', 11.46, 2.2);
""")

# 6 — OS + OPEN SOURCE
def pill(i, logo, name, extra=""):
    return f'<div class="glass pill" id="p{i}"><img class="ico i80 {extra}" src="assets/logos/{logo}"><span class="chrome t88">{name}</span></div>'

scene("s06-os", 12.26, f"""
<div class="col">
  <div class="mono t56 dim" id="lm">LA MÊME CHOSE SUR</div>
  <div class="pills">
    {pill(1, 'windows.svg', 'WINDOWS')}
    {pill(2, 'apple.svg', 'MAC', 'inv')}
    {pill(3, 'linux.svg', 'LINUX')}
  </div>
  <div class="stamp" id="os">OPEN SOURCE</div>
</div>
""", """
fade('#lm', 12.62);
carrier('#p1', 13.54, 300); carrier('#p2', 14.28, -300); carrier('#p3', 14.70, 300);
tl.from(q('#os'), { scale: 2.8, rotation: -20, opacity: 0, duration: 0.3, ease: 'power4.in' }, at(15.40));
tl.to(q('.pills'), { y: 8, duration: 0.08, repeat: 1, yoyo: true, ease: 'none' }, at(15.70));
""", pose="ordinateur")

# 7 — PAS UN OU DEUX... DOUZE (pose qui change sur « 12 »)
scene("s07-douze", 16.38, """
<div class="col">
  <div class="mono t56 dim" id="er">EN RÉALITÉ, PAS</div>
  <div class="duo" id="duo">
    <div class="small-n" id="n1">1<i class="x red" id="x1"></i></div>
    <div class="mono t60 faint">OU</div>
    <div class="small-n" id="n2">2<i class="x red" id="x2"></i></div>
  </div>
  <div class="chrome t460 glow" id="d12">12</div>
  <div class="mono t64" id="lg">LOGICIELS</div>
</div>
""", """
fade('#er', 16.38);
pop('#n1', 17.56); pop('#n2', 18.04);
strike('#x1', 18.30); strike('#x2', 18.42);
tl.to(q('#duo'), { opacity: 0.25, scale: 0.8, duration: 0.3, ease: 'power2.out' }, at(19.2));
slam('#d12', 19.42, 3);
pop('#lg', 19.70);
""", pose="compte_deux", pose2=("tete_explose", 19.30))

# 8 — GRILLE 12 : les 12 apps libres en icônes façon produit
def fapps(n=12, cls="fapp"):
    return "".join(f'<div class="{cls}"><span>{i:02d}</span></div>' for i in range(1, n + 1))

scene("s08-grille", 20.06, f"""
<div class="col">
  <div class="mono t52 center" id="ch">CHACUN REMPLACE<br>UN OUTIL D'ADOBE</div>
  <div class="grid12" id="g">{fapps()}</div>
</div>
""", """
fade('#ch', 20.06);
tl.from(q('.fapp'), { scale: 0.4, opacity: 0, y: 60, duration: 0.35, ease: 'back.out(1.5)', stagger: { each: 0.06, from: 'start' } }, at(20.30));
tl.to(q('.fapp'), { boxShadow: '0 0 40px rgba(255,216,74,0.45)', duration: 0.2, stagger: 0.04 }, at(21.30));
""")

# 9 — SWAP TRIO : icône libre (jaune) vs logo Adobe barré
def swap(i, code, free, logo, adobe):
    return f"""
  <div class="swap" id="w{i}">
    <div class="rowc"><div class="fapp f120"><span>{code}</span></div><span class="yellow-t t100">{free}</span></div>
    <div class="mono t36 faint">REMPLACE</div>
    <div class="rowc adobe-row" id="ar{i}"><img class="ico i72" src="assets/logos/{logo}"><span class="adobe t64">{adobe}<i class="x red" id="sx{i}"></i></span></div>
  </div>"""

scene("s09-swap", 22.02, f"""
<div class="col gap60">
{swap(1, 'Pc', 'PHOTOCRAFT', 'photoshop.svg', 'PHOTOSHOP')}
{swap(2, 'Ec', 'EFFECTCRAFT', 'after-effects.svg', 'AFTER EFFECTS')}
{swap(3, 'Fc', 'FILMCRAFT', 'premiere.svg', 'PREMIERE')}
</div>
""", """
carrier('#w1', 22.02); strike('#sx1', 23.10); tl.to(q('#ar1 img'), { filter: 'grayscale(1) brightness(0.6)', duration: 0.3 }, at(23.10));
carrier('#w2', 23.84, -360); strike('#sx2', 25.25); tl.to(q('#ar2 img'), { filter: 'grayscale(1) brightness(0.6)', duration: 0.3 }, at(25.25));
carrier('#w3', 25.90); strike('#sx3', 26.80); tl.to(q('#ar3 img'), { filter: 'grayscale(1) brightness(0.6)', duration: 0.3 }, at(26.80));
""")

# 10 — LISTE 4 avec les icônes produits
def chk(i, logo, name):
    return (f'<div class="chk" id="c{i}"><span class="box" id="b{i}">✓</span>'
            f'<img class="ico i96" src="assets/logos/{logo}"><span class="chrome t84">{name}</span></div>')

scene("s10-liste", 27.16, f"""
<div class="col">
  <div class="mono t56 dim" id="pp">ET C'EST PAREIL POUR</div>
  <div class="list">
    {chk(1, 'illustrator.svg', 'ILLUSTRATOR')}{chk(2, 'lightroom.svg', 'LIGHTROOM')}{chk(3, 'indesign.svg', 'INDESIGN')}{chk(4, 'acrobat.svg', 'ACROBAT')}
  </div>
</div>
""", """
fade('#pp', 27.16);
[[1, 28.20], [2, 29.14], [3, 29.74], [4, 30.50]].forEach(([i, t]) => {
  carrier('#c' + i, t, 200);
  tl.from(q('#b' + i), { scale: 0, rotation: -90, duration: 0.3, ease: 'back.out(2)' }, at(t + 0.18));
});
""", pose="parle_explique")

# 11 — MCP (réseau centré dans la zone au-dessus de l'avatar)
import math
CY = 690
dots = "".join(
    f'<circle class="nd" cx="{540 + 320 * math.cos(i * 0.5236):.1f}" cy="{CY + 320 * math.sin(i * 0.5236):.1f}" r="16"/>'
    f'<line class="ln" x1="540" y1="{CY}" x2="{540 + 320 * math.cos(i * 0.5236):.1f}" y2="{CY + 320 * math.sin(i * 0.5236):.1f}"/>'
    for i in range(12))
scene("s11-mcp", 31.20, f"""
<svg class="net" viewBox="0 0 1080 1920" id="net">{dots}</svg>
<div class="col">
  <div class="mono t60" id="pf">ET LE PLUS FOU</div>
  <div class="mono t44 dim center" id="cl">CHAQUE LOGICIEL<br>VIENT AVEC UN</div>
  <div class="chrome t340 glow-teal" id="mcp">MCP</div>
</div>
""", """
fade('#pf', 31.20);
fade('#cl', 32.16);
tl.from(q('.ln'), { strokeDashoffset: 400, duration: 0.5, ease: 'power2.out', stagger: 0.03 }, at(33.55));
tl.from(q('.nd'), { scale: 0, transformOrigin: '50% 50%', duration: 0.3, ease: 'back.out(2)', stagger: 0.03 }, at(33.70));
slam('#mcp', 33.66, 3);
""", pose="idee")

# 12 — ÉCOUTE BIEN ÇA (breath, avatar en grand)
scene("s12-ecoute", 34.36, """
<div class="col"><div class="mono t72 center" id="eb">ÉCOUTE BIEN ÇA.</div></div>
""", """
tl.from(q('#eb'), { opacity: 0, scale: 1.25, filter: 'blur(10px)', duration: 0.6, ease: 'power2.out' }, 0.04);
""", pose="compte_un", pose_h=1100)

# 13 — PROMPT CLAUDE
scene("s13-prompt", 35.22, """
<div class="col">
  <div class="mono t44 teal-t rowc" id="who">TOI → <img class="ico i64" src="assets/logos/claude.png">CLAUDE</div>
  <div class="glass bubble" id="bb">
    <div class="chrome t96" id="fm">Fais-moi</div>
    <div class="chips">
      <span class="chip" id="k1">UNE MINIATURE</span>
      <span class="chip" id="k2">UN MOTION</span>
      <span class="chip" id="k3">UN MONTAGE</span>
    </div>
  </div>
</div>
""", """
fade('#who', 35.22);
tl.from(q('#bb'), { y: 120, opacity: 0, scale: 0.9, duration: 0.45, ease: 'power3.out' }, at(35.30));
carrier('#fm', 36.10, 160);
pop('#k1', 36.40); pop('#k2', 37.14); pop('#k3', 37.72);
""", pose="montre_telephone")

# 14 — PILOTE (sans avatar : la fenêtre prend la place)
scene("s14-pilote", 38.34, """
<div class="col">
  <div class="mono t48 center" id="cap">IL APPUIE SUR LES BOUTONS<br><span class="teal-t">À TA PLACE</span></div>
  <div class="glass win" id="win">
    <div class="bar"><i></i><i></i><i></i><span class="mono rowc bar-t"><img class="ico i40" src="assets/logos/claude.png">CLAUDE PILOTE</span></div>
    <div class="btn" id="bt1">IMPORTER</div>
    <div class="btn" id="bt2">ANIMER</div>
    <div class="btn" id="bt3">EXPORTER</div>
    <svg class="cursor" id="cur" viewBox="0 0 40 52"><path d="M2 2 L2 44 L13 33 L21 50 L28 47 L20 30 L36 30 Z"/></svg>
  </div>
  <div class="az"><span class="mono t72">A</span><div class="track"><div class="fill" id="fill"></div></div><span class="mono t72">Z</span></div>
</div>
""", """
fade('#cap', 38.34);
tl.from(q('#win'), { y: 140, opacity: 0, duration: 0.5, ease: 'power3.out' }, at(38.40));
tl.from(q('.btn'), { opacity: 0, x: -40, duration: 0.25, stagger: 0.08, ease: 'power2.out' }, at(38.55));
tl.from(q('.az'), { opacity: 0, y: 30, duration: 0.3, ease: 'power2.out' }, at(38.70));
// curseur : se déplace vers chaque bouton puis clique
const cl = (bt, y, t) => {
  tl.to(q('#cur'), { x: 520, y: y, duration: 0.4, ease: 'power2.inOut' }, at(t - 0.42));
  tl.to(q('#cur'), { scale: 0.8, duration: 0.08, yoyo: true, repeat: 1, ease: 'power1.inOut' }, at(t));
  tl.to(q(bt), { backgroundColor: 'rgba(51,212,200,0.35)', borderColor: '#33d4c8', duration: 0.12 }, at(t));
};
cl('#bt1', 205, 38.94); cl('#bt2', 365, 40.54); cl('#bt3', 525, 41.12);
tl.from(q('#fill'), { scaleX: 0, duration: 0.75, ease: 'power2.inOut' }, at(41.90));
""")

# 15 — CALQUES (sans avatar)
def layers():
    names = ["TEXTE", "TITRE", "IMAGE", "EFFETS", "FOND"]
    return "".join(f'<div class="glass layer" id="l{i}" style="--i:{i}"><span class="mono">{n}</span></div>' for i, n in enumerate(names))

scene("s15-calques", 43.14, f"""
<div class="col">
  <div class="chrome t110" id="vp">UN VRAI PROJET</div>
  <div class="mono t56 dim" id="cpc">CALQUE PAR CALQUE</div>
  <div class="stage3d"><div class="stack3d" id="st">{layers()}</div></div>
  <div class="mono t60 center" id="rt">RETOUCHABLE<br><span class="yellow-t">QUAND TU VEUX</span></div>
</div>
""", """
carrier('#vp', 43.64);
fade('#cpc', 44.70);
tl.from(q('.layer'), { y: -300, opacity: 0, duration: 0.4, ease: 'power3.out', stagger: -0.11 }, at(44.70));
tl.to(q('#l0'), { y: -90, borderColor: '#ffd84a', boxShadow: '0 0 60px rgba(255,216,74,0.45)', duration: 0.5, ease: 'back.out(1.4)' }, at(45.94));
pop('#rt', 46.36);
tl.to(q('#l0'), { y: -60, duration: 0.25, ease: 'power2.inOut', yoyo: true, repeat: 1 }, at(47.70));
tl.to(q('#l0'), { y: -90, duration: 0.25, ease: 'power2.inOut', yoyo: true, repeat: 1 }, at(48.58));
tl.to(q('#st'), { rotationZ: '+=6', duration: 3.5, ease: 'sine.inOut' }, at(46.3));
""")

# 16 — BREF (callback des 12 icônes)
scene("s16-bref", 49.90, f"""
<div class="col">
  <div class="mono t64 dim" id="br">BREF</div>
  <div class="grid12 mini" id="g">{fapps(12, 'fapp mini-f')}</div>
  <div class="chrome t100 center" id="se">LA SUITE ENTIÈRE</div>
  <div class="mono t56 teal-t rowc" id="pc">PILOTÉE PAR <img class="ico i64" src="assets/logos/claude.png">CLAUDE</div>
  <div class="yellow-num t220" id="z">0 €</div>
</div>
""", """
fade('#br', 49.90);
tl.from(q('.fapp'), { scale: 0.4, opacity: 0, duration: 0.3, ease: 'back.out(1.5)', stagger: 0.04 }, at(50.40));
carrier('#se', 50.60);
tl.to(q('.fapp'), { borderColor: '#33d4c8', duration: 0.25, stagger: 0.02 }, at(52.10));
pop('#pc', 52.04);
slam('#z', 53.76, 2.4);
""", pose="content_yeux_fermes")

# 17 — CTA (dernière : pas d'exit)
scene("s17-cta", 54.68, """
<div class="col">
  <div class="mono t72" id="cm">COMMENTE</div>
  <div class="chrome t300 glow-yellow" id="sk">SKILL</div>
  <div class="mono t48 dim center" id="lp">ET JE T'ENVOIE LES LIENS<br>EN PRIVÉ</div>
</div>
""", """
pop('#cm', 54.68);
slam('#sk', 55.20, 3);
fade('#lp', 55.74);
tl.to(q('#sk'), { scale: 1.06, duration: 1.8, ease: 'sine.inOut', yoyo: true, repeat: 1 }, at(56.6));
""", pose="abonne_toi", pose_h=760)

# =====================================================================
CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000;color:#fff;font-family:"Inter",sans-serif}
.scene-layer{position:absolute;inset:0}
.wrap{position:absolute;inset:0}
.col{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;padding:0 70px}
.gap60{gap:70px}
.center{text-align:center}
.mono{font-family:"JetBrains Mono",monospace;font-weight:500;letter-spacing:.08em}
.chrome,.chrome-b{font-weight:800;letter-spacing:-.03em;line-height:.95;background:linear-gradient(180deg,#fff 0%,#999 60%,#ccc 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 22px rgba(255,255,255,.35))}
.glow{filter:drop-shadow(0 0 40px rgba(255,255,255,.55))}
.glow-teal{filter:drop-shadow(0 0 50px rgba(51,212,200,.8))}
.glow-yellow{filter:drop-shadow(0 0 50px rgba(255,216,74,.75))}
.yellow-num{font-weight:900;color:#ffd84a;letter-spacing:-.04em;line-height:.9;filter:drop-shadow(0 0 50px rgba(255,216,74,.55))}
.yellow-t{color:#ffd84a;font-weight:800;letter-spacing:-.03em;line-height:1}
.red-t{color:#e10b1f;filter:drop-shadow(0 0 24px rgba(225,11,31,.55))}
.teal-t{color:#33d4c8}
.dim{color:#9aa0a6}.faint{color:#5d6268}
.t36{font-size:36px}.t40{font-size:40px}.t44{font-size:44px}.t48{font-size:48px}.t52{font-size:52px}.t56{font-size:56px}.t60{font-size:60px}.t64{font-size:64px}.t72{font-size:72px}.t80{font-size:80px}
.t96{font-size:96px}.t100{font-size:100px}.t110{font-size:110px}.t120{font-size:120px}.t140{font-size:140px}.t200{font-size:200px}.t220{font-size:220px}
.t300{font-size:300px}.t380{font-size:380px}.t440{font-size:440px}.t160{font-size:160px}.t560{font-size:560px}.t640{font-size:640px}.t720{font-size:720px}
.eyebrow{font-size:46px;color:#9aa0a6;min-height:60px}
.stack{display:flex;flex-direction:column;align-items:center;gap:36px}
.app{position:relative;display:flex;flex-direction:column;align-items:center}
.ul{display:block;height:8px;width:100%;margin-top:14px;transform-origin:0 50%;border-radius:4px}
.red{background:#e10b1f;box-shadow:0 0 20px rgba(225,11,31,.7)}
.glass{background:linear-gradient(135deg,rgba(255,255,255,.075),rgba(255,255,255,.025) 40%,rgba(255,255,255,.01) 60%,rgba(255,255,255,.055));border:1px solid rgba(255,255,255,.16);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),0 30px 80px rgba(0,0,0,.6);border-radius:36px}
.ticket{width:900px;padding:56px 60px;display:flex;flex-direction:column;gap:22px}
.ticket-sm{gap:30px}
.row-h{color:#cfd3d7}
.dash{border-top:3px dashed rgba(255,255,255,.18);margin:8px 0}
.price{display:flex;align-items:baseline;justify-content:center;gap:20px;font-variant-numeric:tabular-nums;white-space:nowrap}
.flash{position:absolute;inset:0;background:#fff;z-index:5}
.pills{display:flex;flex-direction:column;gap:30px;align-items:center}
.pill{padding:34px 70px;border-radius:999px;min-width:640px;text-align:center}
.stamp{font-family:"JetBrains Mono",monospace;font-weight:700;color:#ffd84a;border:8px solid #ffd84a;padding:18px 40px;border-radius:20px;transform:rotate(-6deg);letter-spacing:.02em;font-size:88px;filter:drop-shadow(0 0 30px rgba(255,216,74,.5))}
.duo{display:flex;align-items:center;gap:60px}
.small-n{position:relative;font-weight:800;font-size:240px;color:#6b7076;line-height:1}
.x{position:absolute;left:-10%;top:50%;width:120%;height:14px;transform-origin:0 50%;transform:rotate(-12deg);border-radius:7px}
.adobe .x{left:-4%;width:108%;height:10px;transform:rotate(-4deg)}
.grid12{display:grid;grid-template-columns:repeat(3,260px);gap:30px}
.tile{height:200px;display:flex;flex-direction:column;justify-content:space-between;padding:26px;border-radius:28px}
.tile span{font-size:40px;color:#cfd3d7}
.tile b{display:block;width:30px;height:30px;border-radius:50%;background:#3a3f45}
.grid12.mini{grid-template-columns:repeat(4,170px);gap:20px}
.grid12.mini .tile{height:110px;padding:16px;border-radius:20px}
.grid12.mini .tile span{font-size:28px}.grid12.mini .tile b{width:18px;height:18px;background:#ffd84a}
.swap{display:flex;flex-direction:column;align-items:center;gap:14px}
.adobe{position:relative;font-weight:800;color:#8a8f95;letter-spacing:-.02em}
.list{display:flex;flex-direction:column;gap:46px;align-items:flex-start}
.chk{display:flex;align-items:center;gap:40px}
.box{display:flex;align-items:center;justify-content:center;width:110px;height:110px;border-radius:26px;background:#ffd84a;color:#000;font-size:76px;font-weight:900;flex:none}
.net{position:absolute;inset:0;width:1080px;height:1920px}
.net .ln{stroke:#33d4c8;stroke-width:3;opacity:.45;stroke-dasharray:400}
.net .nd{fill:#33d4c8;filter:drop-shadow(0 0 12px #33d4c8)}
.bubble{width:920px;padding:60px;display:flex;flex-direction:column;gap:46px;border-radius:44px 44px 44px 10px}
.chips{display:flex;flex-direction:column;gap:26px;align-items:flex-start}
.chip{font-family:"JetBrains Mono",monospace;font-weight:500;font-size:56px;color:#33d4c8;border:3px solid #33d4c8;border-radius:999px;padding:16px 40px;background:rgba(51,212,200,.08)}
.win{position:relative;width:900px;height:700px;padding:30px 60px}
.bar{display:flex;gap:16px;margin-bottom:50px}.bar i{width:24px;height:24px;border-radius:50%;background:#3a3f45}
.btn{font-family:"JetBrains Mono",monospace;font-size:52px;font-weight:500;padding:30px 44px;margin-bottom:40px;border:2px solid rgba(255,255,255,.18);border-radius:24px;background:rgba(255,255,255,.04);width:640px}
.cursor{position:absolute;left:0;top:0;width:80px;height:104px;transform:translate(760px,600px);fill:#33d4c8;stroke:#000;stroke-width:2;filter:drop-shadow(0 0 18px rgba(51,212,200,.9));z-index:3}
.az{display:flex;align-items:center;gap:30px;width:900px}
.track{flex:1;height:22px;border-radius:11px;background:rgba(255,255,255,.1);overflow:hidden}
.fill{height:100%;width:100%;background:#33d4c8;transform-origin:0 50%;box-shadow:0 0 20px #33d4c8}
.stage3d{width:900px;height:620px;margin-top:120px;perspective:1600px;display:flex;align-items:center;justify-content:center}
.stack3d{position:relative;width:560px;height:360px;transform-style:preserve-3d;transform:rotateX(58deg) rotateZ(-32deg)}
.layer{position:absolute;inset:0;transform:translateZ(calc((4 - var(--i)) * 70px));display:flex;align-items:flex-start;justify-content:flex-start;padding:28px;border-radius:30px;background:linear-gradient(135deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border:2px solid rgba(255,255,255,.28)}
.layer span{font-size:44px;color:#e7e9eb}

.col.with-av{bottom:var(--avh,660px)}
.av{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center;align-items:flex-end;pointer-events:none;z-index:2}
.av img{position:absolute;bottom:0;width:auto;transform-origin:50% 100%;filter:drop-shadow(0 18px 40px rgba(0,0,0,.7))}
.ico{object-fit:contain;flex:none;display:block}
.inv{filter:invert(1)}
.i40{width:40px;height:40px}.i44{width:44px;height:44px}.i48{width:48px;height:48px}.i64{width:64px;height:64px}.i72{width:72px;height:72px}.i80{width:80px;height:80px}.i96{width:96px;height:96px}.i110{width:110px;height:110px}
.t84{font-size:84px}.t88{font-size:88px}.t340{font-size:340px}.t460{font-size:460px}
.rowc{display:flex;align-items:center;gap:20px}
.app-in{display:flex;align-items:center;gap:26px}
.line{display:flex;align-items:center;gap:16px}
.pill{display:flex;align-items:center;justify-content:center;gap:34px}
.fapp{width:240px;height:240px;border-radius:54px;display:flex;align-items:center;justify-content:center;background:linear-gradient(145deg,#1c1806,#0c0a03);border:3px solid #ffd84a;box-shadow:inset 0 1px 0 rgba(255,255,255,.18)}
.fapp span{font-weight:800;font-size:96px;color:#ffd84a;letter-spacing:-.03em}
.fapp.f120{width:120px;height:120px;border-radius:28px}.fapp.f120 span{font-size:58px}
.grid12 .fapp{width:260px;height:200px;border-radius:44px}
.grid12.mini .fapp{width:170px;height:110px;border-radius:26px;border-width:2px}.grid12.mini .fapp span{font-size:52px}
.adobe-row{gap:18px}
.bar{align-items:center}.bar-t{margin-left:auto;font-size:30px;color:#cfd3d7;gap:12px}
/* ---- effets Editor V1 ---- */
.ph{position:absolute;inset:0;overflow:hidden;transform-origin:50% 50%}
.ph img,.ph video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ph.shade::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,.12) 38%,rgba(0,0,0,.12) 60%,rgba(0,0,0,.7));z-index:3}
.seqbox .sq{position:absolute;inset:0;opacity:0;transform-origin:50% 50%;background-size:cover;background-position:50% 50%}
.mz{position:absolute;inset:0;overflow:hidden}
.mz-under{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.mz-p{position:absolute;overflow:hidden}
.mz-i{position:absolute;background-size:cover;background-position:50% 50%;opacity:0}
.mz-w{position:absolute;inset:0;background:#fff;opacity:0}
.mz-gx,.mz-gy{position:absolute;background:rgba(255,255,255,.22);z-index:2}
.mz-gx{top:0;bottom:0;width:2px}.mz-gy{left:0;right:0;height:2px}
.pcs{position:absolute;inset:0;transform-origin:50% 45%}
.pc{position:absolute;opacity:0}
.pc-c{opacity:0;border-radius:22px;overflow:hidden;box-shadow:0 22px 60px rgba(0,0,0,.65)}
.pc-c img,.pc-c video{display:block;width:100%}
.pc-w{position:absolute;inset:0;background:#fff;border-radius:22px;opacity:0}
.wl{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 40%;overflow:hidden}
.wl-plane{position:absolute;transform-style:preserve-3d}
.wl::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,.72),rgba(0,0,0,.2) 75%);z-index:2}
.wl-plane i{position:absolute;background-size:cover;background-position:50% 0%;border-radius:16px;box-shadow:0 20px 60px rgba(0,0,0,.6)}
/* ---- effets Editor V1, lot 2 ---- */
@font-face{font-family:"Bodoni Moda";src:url("assets/fonts/BodoniModa-700.woff2") format("woff2");font-weight:700;font-style:normal}
@font-face{font-family:"Playfair Display";src:url("assets/fonts/PlayfairDisplay-Italic-Var-latin.woff2") format("woff2");font-weight:400 900;font-style:italic}
.k-key{font-family:"Inter",sans-serif;font-weight:800;color:#fff;letter-spacing:-.03em;line-height:.95}
.k-title{font-family:"Playfair Display",serif;font-style:italic;font-weight:700;line-height:1;background:linear-gradient(180deg,#FBFDFF 0%,#DCE6EF 38%,#8EA6BC 52%,#4F6479 62%,#C9D6E2 80%,#F5F8FB 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 22px rgba(255,255,255,.3));padding:0 .08em}
.k-shock{font-family:"Bodoni Moda",serif;font-weight:700;text-transform:uppercase;color:#F2030A;letter-spacing:-.01em;line-height:.9;filter:drop-shadow(0 0 30px rgba(242,3,10,.45))}
.mega{position:absolute;left:-200px;right:-200px;text-align:center;transform:translateY(-50%);font-family:"Inter",sans-serif;font-weight:900;letter-spacing:-.05em;line-height:.8;z-index:1;opacity:0;white-space:nowrap}
.world{z-index:0}
.wrap>.col{z-index:3}  /* le texte passe devant le mot géant et le décor */
.blk{position:absolute;inset:0;background:#060607;z-index:6;opacity:0;display:flex;align-items:center;justify-content:center}
.blk span{color:#fff;opacity:0;letter-spacing:.06em}
.glt{position:absolute;inset:0;z-index:7;pointer-events:none}
.glt img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0}
.sb{position:absolute;inset:0;z-index:5;pointer-events:none}
.sb-i{position:absolute;inset:0;background-position:50% 50%;background-repeat:no-repeat;opacity:0}
.sb-sq{position:absolute;width:44px;height:44px;background:#fff;mix-blend-mode:difference;opacity:0;transform:translate(-50%,-50%)}
.tm{width:920px;padding:30px 44px 44px;border-radius:30px;font-size:40px}
.tm .bar{margin-bottom:34px}
.tm-l{color:#e7e9eb;margin-bottom:26px;min-height:52px}.tm-p{color:#33d4c8}
.tm-r{position:relative;font-family:"JetBrains Mono",monospace;font-size:36px;color:#cfd3d7;padding:8px 12px;margin:0 -12px}
.tm-r span{position:relative}
.tm-m{position:absolute;inset:0;background:#ffd84a;transform-origin:0 50%;transform:scaleX(0);border-radius:6px}
.tm-r.hl span{color:#000;font-weight:700}
.cd-v{height:640px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent,#000 12%,#000 85%,transparent);mask-image:linear-gradient(180deg,transparent,#000 12%,#000 85%,transparent)}
.cd pre{font-size:30px;line-height:1.5;color:#cfd3d7;white-space:pre}
.cb{display:flex;align-items:center;gap:24px;width:940px;padding:28px 30px;border-radius:28px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.cb-a{width:84px;height:84px;border-radius:50%;background:#d9dce0;flex:none}
.cb-f{position:relative;flex:1;display:flex;align-items:center;min-height:70px;border-bottom:3px solid #141414;font-size:40px}
.cb-ph{position:absolute;left:0;color:#8a8f95;font-family:"Inter",sans-serif}
.cb-t{color:#141414;font-weight:700;font-size:52px}
.cb-k{display:inline-block;width:4px;height:56px;background:#141414;margin-left:6px}
.cb-b{padding:20px 30px;border-radius:999px;background:#e6e8eb;color:#8a8f95;font-size:34px;font-weight:700;flex:none}
"""

AMBIENT = """<template id="ambient-bg-template">
  <div data-composition-id="ambient-bg" data-start="0" data-width="1080" data-height="1920" data-duration="{TOTAL}">
    <div class="amb">
      <div class="amb-floor" id="floor"></div>
      <svg class="amb-cross" viewBox="0 0 1080 1920">{CROSS}</svg>
      <div class="amb-streak" id="streak"></div>
      <div class="amb-vig" id="vig"></div>
      <div class="amb-grain"></div>
    </div>
    <style>
      [data-composition-id="ambient-bg"]{position:absolute;inset:0;pointer-events:none}
      [data-composition-id="ambient-bg"] .amb{position:absolute;inset:0;overflow:hidden;background:#000}
      [data-composition-id="ambient-bg"] .amb-floor{position:absolute;left:-60%;width:220%;top:52%;height:110%;transform:perspective(900px) rotateX(62deg);transform-origin:50% 0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 2px,transparent 2px 90px),repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 2px,transparent 2px 90px);-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%);mask-image:linear-gradient(180deg,transparent,#000 30%)}
      [data-composition-id="ambient-bg"] .amb-cross{position:absolute;inset:0;width:1080px;height:1920px}
      [data-composition-id="ambient-bg"] .amb-cross path{stroke:rgba(255,255,255,.18);stroke-width:2}
      [data-composition-id="ambient-bg"] .amb-streak{position:absolute;top:50%;left:0;width:60%;height:14px;background:linear-gradient(90deg,transparent,#fff,transparent);filter:blur(8px);opacity:0;z-index:4}
      [data-composition-id="ambient-bg"] .amb-vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 35%,#000 95%);z-index:3}
      [data-composition-id="ambient-bg"] .amb-grain{position:absolute;inset:0;opacity:.09;z-index:5;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
    </style>
    <script>
      (function () {
        const tl = gsap.timeline({ paused: true });
        const s = '[data-composition-id="ambient-bg"] ';
        tl.fromTo(s + '#floor', { backgroundPosition: '0px 0px' }, { backgroundPosition: '0px 900px', duration: {TOTAL}, ease: 'none' }, 0);
        tl.to(s + '#vig', { opacity: 0.85, duration: 4, ease: 'sine.inOut', yoyo: true, repeat: {VIGREP} }, 0);
        {STREAKS}
        tl.to({}, { duration: {TOTAL} }, 0);
        window.__timelines = window.__timelines || {};
        window.__timelines['ambient-bg'] = tl;
      })();
    </script>
  </div>
</template>
"""


def crosshairs():
    out = []
    for i in range(16):
        x = 90 + (i * 271) % 900
        y = 120 + (i * 433) % 1680
        out.append(f'<path d="M{x-14} {y}H{x+14}M{x} {y-14}V{y+14}"/>')
    return "".join(out)


def main():
    comp = HERE / "compositions"
    comp.mkdir(exist_ok=True)
    for f in comp.glob("s*.html"):
        f.unlink()
    starts = [s[1] for s in SCENES] + [TOTAL]
    roots = []
    streaks = []
    for idx, (sid, start, html, js, pose, pose2, pose_h) in enumerate(SCENES):
        dur = round(starts[idx + 1] - start, 3)
        last = idx == len(SCENES) - 1
        exit_js = "" if last else (
            f"tl.to(q('.wrap'), {{ y: -150, filter: 'blur(30px)', opacity: 0, duration: 0.3, ease: 'power2.in' }}, {round(dur - 0.3, 3)});")
        av_html, av_js = "", ""
        if pose:
            html = html.replace('<div class="col', f'<div style="--avh:{min(pose_h, 760) - 40}px" class="col with-av', 1)
            av_html = f'<div class="av"><img id="av1" src="assets/poses/{pose}.png" style="height:{pose_h}px">'
            av_js = ("tl.from(q('#av1'), { y: 260, scale: 0.9, opacity: 0, duration: 0.5, ease: 'back.out(1.4)' }, 0.06);\n"
                     f"tl.to(q('#av1'), {{ scale: 1.025, duration: {round(dur / 2 - 0.3, 2)}, ease: 'sine.inOut', yoyo: true, repeat: 1 }}, 0.6);\n")
            if pose2:
                p2, t2 = pose2
                av_html += f'<img id="av2" src="assets/poses/{p2}.png" style="height:{pose_h}px;opacity:0">'
                av_js += (f"tl.to(q('#av1'), {{ opacity: 0, duration: 0.12 }}, {round(t2 - start, 3)});\n"
                          f"tl.fromTo(q('#av2'), {{ opacity: 0, scale: 0.8, y: 60 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: 'back.out(2)', immediateRender: false }}, {round(t2 - start, 3)});\n")
            av_html += '</div>'
            html = html + av_html
        entry_js = "" if idx == 0 else "tl.from(q('.wrap'), { y: 150, filter: 'blur(30px)', opacity: 0, duration: 0.5, ease: 'power2.out' }, 0);"
        body = f"""<template id="{sid}-template">
  <div data-composition-id="{sid}" data-start="0" data-width="{W}" data-height="{H}" data-duration="{dur}">
    <div class="wrap">{html}</div>
    <script>
      (function () {{
        const S = {start};
        const scope = '[data-composition-id="{sid}"] ';
        const tl = gsap.timeline({{ paused: true }});
        {PRELUDE}
        {entry_js}
        {js}
        {av_js}
        {exit_js}
        tl.to({{}}, {{ duration: {dur} }}, 0);
        window.__timelines = window.__timelines || {{}};
        window.__timelines['{sid}'] = tl;
      }})();
    </script>
  </div>
</template>
"""
        (comp / f"{sid}.html").write_text(body, encoding="utf-8")
        roots.append(f'<div id="el-{sid}" class="scene-layer" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{start}" data-duration="{dur}" data-track-index="1" data-width="{W}" data-height="{H}"></div>')
        if idx > 0:
            streaks.append(f"tl.fromTo(s + '#streak', {{ xPercent: -120, opacity: 1 }}, {{ xPercent: 230, opacity: 0, duration: 0.4, ease: 'power3.in', immediateRender: false }}, {round(start - 0.25, 3)});")

    amb = (AMBIENT.replace("{TOTAL}", str(TOTAL)).replace("{CROSS}", crosshairs())
           .replace("{VIGREP}", str(int(TOTAL // 4) - 1)).replace("{STREAKS}", "\n        ".join(streaks)))
    (comp / "ambient-bg.html").write_text(amb, encoding="utf-8")

    index = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<title>Adobe gratuit</title>
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="adobe-gratuit" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
  <div id="el-ambient" class="scene-layer" data-composition-id="ambient-bg" data-composition-src="compositions/ambient-bg.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-width="{W}" data-height="{H}"></div>
  {chr(10).join('  ' + r for r in roots)}
  <audio id="el-vo" data-start="0" data-duration="{VO_DUR}" data-track-index="2" data-volume="1" src="assets/vo.mp3"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  tl.to({{}}, {{ duration: {TOTAL} }}, 0);
  window.__timelines['adobe-gratuit'] = tl;
</script>
</body>
</html>
"""
    (HERE / "index.html").write_text(index, encoding="utf-8")
    print(f"OK {len(SCENES)} scènes, {TOTAL}s")


if __name__ == "__main__":
    main()
