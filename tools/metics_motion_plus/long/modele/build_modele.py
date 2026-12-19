# -*- coding: utf-8 -*-
"""Montage v2 (retours studio r2, 2026-12-17) : vrais logos, images, plans de 6 s max calés sur les mots,
effets sonores. La v1 reste dans build_v1.py.   python build.py"""
import json, re, shutil, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
AIS = HERE.parents[2] / "AIS-OS"
KIT = AIS / "tools/metics_motion_plus"
D = 379.48
AV = [("A1", 0.0, 5.5), ("A2", 34.45, 39.6), ("A3", 169.15, 175.6), ("A4", 268.0, 272.4), ("A5", 292.75, 297.7), ("A6", 366.1, 372.0), ("A7", 374.7, D)]
J, CUES, SC, BG, _n = [], [], [], [], [0]


def cue(t, name, vol=.25):
    CUES.append((t, name, vol))


def js(line):
    J.append(line)


f = json.dumps


class Shot:
    def __init__(self, start, end, bg="w", trans="zoom", drift=1.05):
        assert end - start <= 6.2, (start, end)
        self.a, self.b = start, end
        self.p = f"s{_n[0]}"
        _n[0] += 1
        self.h = []
        BG.append((start, bg))
        src = {"zoom": {"scale": 1.18, "opacity": 0}, "left": {"x": 420, "opacity": 0}, "up": {"y": 300, "opacity": 0},
               "out": {"scale": .82, "opacity": 0}}[trans]
        js(f"M.fromTo('#{self.p} .in',{f(src)},{{x:0,y:0,scale:1,opacity:1,duration:.32,ease:'power3.out'}},{start});")
        js(f"M.fromTo('#{self.p} .cam',{{scale:1}},{{scale:{drift},duration:{end - start:.2f},ease:'none'}},{start});")
        if (_n[0] - 1) % 4 == 0:
            cue(start - .08, "whoosh", .16)

    def __enter__(self):
        return self

    def __exit__(self, *e):
        SC.append(f'<div id="{self.p}" class="scene clip" data-start="{self.a}" data-duration="{self.b - self.a:.3f}" data-track-index="1">'
                  f'<div class="in"><div class="cam">{"".join(self.h)}</div></div></div>')

    def add(self, html):
        self.h.append(html)

    def id(self, k):
        return f"{self.p}-{k}"

    def sel(self, k):
        return f"#{self.p}-{k}"

    def el(self, k, x, y, w, h, inner="", cls="card", style=""):
        self.add(f'<div id="{self.id(k)}" class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>')

    def text(self, k, y, s, size=80, color="var(--ink)", x=0, w=1920):
        self.add(f'<div id="{self.id(k)}" class="t" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-weight:900">{s}</div>')

    def pop(self, k, t, snd="pop", vol=.22):
        js(f"M.fromTo('{self.sel(k)}',{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:'back.out(1.9)'}},{t});")
        if snd:
            cue(t, snd, vol)

    def up(self, k, t, snd=None, dy=90, vol=.2):
        js(f"M.fromTo('{self.sel(k)}',{{y:{dy},opacity:0}},{{y:0,opacity:1,duration:.42,ease:'power3.out'}},{t});")
        if snd:
            cue(t, snd, vol)

    def side(self, k, t, dx=-500, snd=None):
        js(f"M.fromTo('{self.sel(k)}',{{x:{dx},opacity:0}},{{x:0,opacity:1,duration:.45,ease:'back.out(1.3)'}},{t});")
        if snd:
            cue(t, snd, .2)

    def to(self, k, t, dur=.35, ease="power2.inOut", **v):
        sel = k if k[0] in "#." else self.sel(k)
        js(f"M.to('{sel}',{{{','.join(f'{a}:{f(b)}' for a, b in v.items())},duration:{dur},ease:'{ease}'}},{t});")

    def draw(self, k, t, dur=.5):
        js(f"M.fromTo('{self.sel(k)}',{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{dur},ease:'power2.inOut'}},{t});")

    def grow(self, k, t, dur=.5):
        js(f"M.fromTo('{self.sel(k)}',{{scaleX:0}},{{scaleX:1,duration:{dur},ease:'power2.inOut'}},{t});")

    def pulse(self, k, t, n=2, s=1.12):
        js(f"M.to('{self.sel(k)}',{{scale:{s},duration:.22,yoyo:true,repeat:{2 * n - 1},ease:'sine.inOut'}},{t});")

    def typed(self, k, text, t, dur):
        spans = "".join(f'<span class="c {self.id(k)}">{c}</span>' for c in text)
        js(f"M.fromTo('.{self.id(k)}',{{display:'none'}},{{display:'inline',duration:.001,stagger:{dur / max(1, len(text)):.4f}}},{t});")
        cue(t, "typing", .14)
        return f"<span>{spans}</span>"


def logo(name, size=130):
    return f'<img src="assets/logos/{name}.svg" style="width:{size}px;height:{size}px;object-fit:contain">'


def tile(s, k, x, y, name, label="", size=260, ls=38):
    s.el(k, x, y, size, size, logo(name, int(size * .55)) + (f'<b style="font-size:{ls}px">{label}</b>' if label else ""), "card col")


def img(s, k, x, y, w, h, name):
    s.el(k, x, y, w, h, f'<img id="{s.id(k)}i" src="assets/img/{name}.jpg" style="width:100%;height:100%;object-fit:cover">', "card", "overflow:hidden;border-radius:40px;border:10px solid #fff")
    js(f"M.fromTo('#{s.id(k)}i',{{scale:1.04,x:-18}},{{scale:1.18,x:18,duration:{s.b - s.a:.2f},ease:'none'}},{s.a});")


def cursor(s, k, x0, y0, x1, y1, t):
    s.add(f'<svg id="{s.id(k)}" class="cur" style="left:0;top:0" width="60" height="72" viewBox="0 0 20 24"><path d="M2 1v19l5-4.5 3.2 7 3.3-1.5-3.2-6.8H17z" fill="#111" stroke="#fff" stroke-width="1.6"/></svg>')
    js(f"M.fromTo('{s.sel(k)}',{{x:{x0},y:{y0},opacity:0}},{{x:{x1},y:{y1},opacity:1,duration:.55,ease:'power2.inOut'}},{t});")
    js(f"M.to('{s.sel(k)}',{{scale:.78,duration:.09,yoyo:true,repeat:1}},{t + .57});")
    cue(t + .57, "click", .3)


MIC = '<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'


def bigbar(a, b, text, t0, dur, bg="w"):
    with Shot(a, b, bg, "zoom", 1.02) as s:
        s.el("hi", 660, 215, 600, 130, logo("openai-icon", 100) + '<b style="font:900 56px Inter;margin-left:24px">ChatGPT</b>', "row")
        s.pop("hi", a + .05, None)
        s.el("bar", 130, 440, 1660, 190, f'<i>+</i><div class="tx">{s.typed("q", text, t0, dur)}<em></em></div>{MIC}<div class="send" id="{s.id("go")}">↑</div>', "card bar")
        s.up("bar", a + .05)
        js(f"M.fromTo('{s.sel('bar')}',{{scale:1.28,x:190}},{{scale:1,x:0,duration:{dur + .25:.2f},ease:'power1.inOut'}},{t0});")
        send = min(t0 + dur + .15, b - .35)
        cursor(s, "cu", 1500, 900, 1710, 545, send - .57)
        s.pulse("go", send, 1, .8)


def chat(a, b, q, answer, at, hl=None, tags=()):
    with Shot(a, b, "w", "zoom", 1.06) as s:
        side = f'<div class="sb">{logo("openai-icon", 52)}<span class="on">+ Nouveau chat</span><span>Mail à Julien</span><span>Idées de posts</span><span>Recette du soir</span></div>'
        words = answer.split(" ")
        dur = min(2.2, max(.7, len(answer) * .022))
        spans = " ".join(f'<span class="w {s.id("a")}">{w}</span>' for w in words)
        if hl:
            assert hl in answer, (hl, answer)
            part = " ".join(f'<span class="w {s.id("a")}">{w}</span>' for w in hl.split(" "))
            spans = spans.replace(part, f'<mark id="{s.id("m")}">{part}</mark>')
        js(f"M.fromTo('.{s.id('a')}',{{opacity:0}},{{opacity:1,duration:.12,stagger:{dur / len(words):.4f}}},{at});")
        s.el("win", 210, 90, 1500, 900, side + f'<div class="main"><div class="top">ChatGPT ▾</div><div class="me" id="{s.id("me")}">{q}</div>'
             f'<div class="bot"><div class="av0">{logo("openai-icon", 44)}</div><div class="ans">{spans}</div></div>'
             f'<div class="inp">+ &nbsp; Pose ta question<div class="send">↑</div></div></div>', "card win")
        s.up("win", a, dy=60)
        s.up("me", a + .15, "pop")
        if hl:
            js(f"M.fromTo('{s.sel('m')}',{{backgroundSize:'0% 100%'}},{{backgroundSize:'100% 100%',duration:.5}},{min(at + 1.0, b - .6)});")
        for k, (label, t, x, y, color) in enumerate(tags):
            s.el(f"tg{k}", x, y, 330, 110, label, "tag", f"background:{color}")
            s.pop(f"tg{k}", t, "ding" if k else "pop")


def pill(a, b, num, title, abo=False):
    with Shot(a, b, "blue", "out", 1.08) as s:
        s.el("p", 260, 410, 1400, 260, f'<i>{num}</i>{title}', "glass")
        s.pop("p", a + .05, "chime", .2)
        if abo:
            s.el("abo", 1440, 920, 400, 100, "▶ Abonne-toi", "abo")
            s.pop("abo", a + .9, "pop")


def bigcards(a, b, items, trans="up", title=None, tt=None):
    with Shot(a, b, "w", trans) as s:
        n = len(items)
        w = 400 if n <= 3 else 360
        x0 = (1920 - n * w - (n - 1) * 60) // 2
        for k, (lg, label, t) in enumerate(items):
            tile(s, f"c{k}", x0 + k * (w + 60), 340, lg, label, w, 44)
            s.pop(f"c{k}", t)
        if title:
            s.text("h", 150, title, 84)
            s.up("h", tt or a + .1)


def photo(a, b, name, chips, bg="w", zoom_from=None):
    with Shot(a, b, bg, "zoom", 1.03) as s:
        img(s, "im", 120, 70, 1680, 940, name)
        for k, (txt, t, x, y) in enumerate(chips):
            s.el(f"k{k}", x, y, max(360, len(txt) * 27 + 110), 120, txt, "chip")
            s.pop(f"k{k}", t)


def cards(a, b, items, title=None, tt=None, bg="w", trans="left", color="var(--ink)", ty=110):
    """Cartes à pictogramme : (emoji, texte, temps)."""
    with Shot(a, b, bg, trans) as s:
        n = len(items)
        w = {1: 700, 2: 700, 3: 540, 4: 400}[n]
        gap = {1: 0, 2: 120, 3: 60, 4: 60}[n]
        x0 = (1920 - n * w - (n - 1) * gap) // 2
        for k, (ic, txt, t) in enumerate(items):
            s.el(f"c{k}", x0 + k * (w + gap), 300 if title else 250, w, 600, f"<span>{ic}</span>{txt}", "card icon")
            s.pop(f"c{k}", t)
        if title:
            s.text("h", ty, title, 80, color)
            s.up("h", tt or a + .1)


def post(s, k, x, y, net, likes, caption, gray=False, w=520):
    flt = "filter:grayscale(1);opacity:.55;" if gray else ""
    s.el(k, x, y, w, w + 240, f'<div class="ph1">{logo(net, 56)}<b>ta_boutique</b></div><img src="assets/img/bougie.jpg" style="width:100%;height:{w - 40}px;object-fit:cover;{flt}">'
         f'<div class="cap"><span style="color:#E5484D">♥</span> {likes}<br>{caption}</div>', "card post")


def mapcard(s, k, x, y, w, h, jam):
    roads = "".join(f'<path d="{d}" stroke="#fff" stroke-width="30" fill="none"/>' for d in ["M0 120 H1000", "M0 420 H1000", "M180 0 V600", "M520 0 V600", "M820 0 V600", "M0 560 L1000 60"])
    color = "#E5484D" if jam else "#22B356"
    cars = "".join(f'<rect class="{s.id(k)}car" x="{200 + i * 46}" y="408" width="38" height="24" rx="8" fill="#0B0B1A"/>' for i in range(6 if jam else 1))
    s.el(k, x, y, w, h, f'<svg viewBox="0 0 1000 600" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" style="background:#E8EDE4">'
         f'<rect x="560" y="160" width="220" height="220" rx="20" fill="#CDE8C5"/><rect x="220" y="160" width="260" height="220" rx="20" fill="#DDE3EA"/>{roads}'
         f'<path id="{s.id(k)}r" d="M180 560 V420 H820 V120" pathLength="1" stroke-dasharray="1" stroke="{color}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{cars}'
         f'<circle cx="820" cy="120" r="30" fill="#0201E5" stroke="#fff" stroke-width="10"/></svg><div class="badge">{logo("google-maps", 70)}</div>', "card", "overflow:hidden")
    s.up(k, s.a + .05)
    s.draw(f"{k}r", s.a + .3, .8)
    move = "x:-12},{x:14,duration:.5,yoyo:true,repeat:5,stagger:.07" if jam else f"x:0}},{{x:600,duration:{s.b - s.a - .6:.2f}"
    js(f"M.fromTo('.{s.id(k)}car',{{{move},ease:'sine.inOut'}},{s.a + .3});")


def gantt(s, t0, zoom_t=None):
    s.el("cal", 210, 90, 1500, 880, f'<div class="calh">{logo("google-calendar", 70)}<b>Janvier</b></div>' + "".join(f'<i class="dot" style="left:{110 + i * 160}px"></i>' for i in range(9)), "card")
    s.up("cal", s.a, dy=80)
    for k, (name, col, x, y) in enumerate([("Point équipe", "#1B4F9C", 80, 240), ("Appel client", "#A10C20", 360, 370), ("Réunion avec Julien", "#D97008", 660, 500), ("Revue du projet", "#127A33", 900, 650)]):
        s.el(f"e{k}", 210 + x, 90 + y - 40, 520 if k == 2 else 440, 96, f'<u style="background:{col}"></u><b>{name}</b>', "ev", f"border-color:{col}")
        s.side(f"e{k}", t0 + k * .25, -260, "tick" if k < 3 else None)
    if zoom_t:
        s.pulse("e2", zoom_t, 2, 1.14)
        for k in (0, 1, 3):
            s.to(f"e{k}", zoom_t, .3, opacity=.3)
        s.el("when", 1280, 570, 380, 120, "Jeudi · 14 h", "tag", "background:var(--blue)")
        s.pop("when", zoom_t + .3, "ding", .3)


def flow(s, nodes, y=420, x0=None, gap=160, size=260):
    n = len(nodes)
    x0 = x0 if x0 is not None else (1920 - n * size - (n - 1) * gap) // 2
    for k, (lg, title, sub, t) in enumerate(nodes):
        x = x0 + k * (size + gap)
        if k:
            s.add(f'<svg style="position:absolute;left:{x - gap}px;top:{y + size // 2 - 20}px" width="{gap}" height="40"><path id="{s.id(f"l{k}")}" d="M0 20H{gap}" pathLength="1" stroke-dasharray="1" stroke="#0B0B1A" stroke-width="6" fill="none"/></svg>')
            s.draw(f"l{k}", t - .25, .25)
        s.el(f"n{k}", x, y, size, size, logo(lg, int(size * .55)), "card node")
        s.pop(f"n{k}", t)
        s.add(f'<div id="{s.id(f"t{k}")}" class="nl" style="left:{x - 60}px;top:{y + size + 24}px;width:{size + 120}px"><b>{title}</b>{sub}</div>')
        s.up(f"t{k}", t + .1, dy=30)


def question(a, b, q, qt, answer, at):
    with Shot(a, b, "blue", "left") as s:
        s.text("q", 300, q, 88, "#fff")
        s.up("q", qt)
        s.el("a", 610, 560, 700, 260, answer, "stamp")
        js(f"M.fromTo('{s.sel('a')}',{{scale:3,rotation:-24,opacity:0}},{{scale:1,rotation:-7,opacity:1,duration:.28,ease:'power4.in'}},{at - .2});")
        cue(at + .05, "stamp", .35)


def stamp(s, k, t):
    js(f"M.fromTo('{s.sel(k)}',{{scale:3,rotation:-20,opacity:0}},{{scale:1,rotation:-6,opacity:1,duration:.3,ease:'power4.in'}},{t});")
    cue(t + .25, "stamp", .4)


# =================================================================== LES PLANS
with Shot(5.5, 9.0) as s:
    img(s, "im", 120, 70, 1680, 940, "robot-bureau")
    for k, (txt, t, lg, x) in enumerate([("Il cherche", 6.1, "google-icon", 240), ("Il choisit ses outils", 7.5, "google-sheets", 1040)]):
        s.el(f"k{k}", x, 830, 640, 130, logo(lg, 70) + txt, "chip")
        s.pop(f"k{k}", t)
with Shot(9.0, 13.0, "w", "left") as s:
    s.el("doc", 560, 110, 800, 860, "<b>Le travail</b>" + "".join(f'<u style="width:{w}%"></u>' for w in (92, 80, 96, 60, 88, 74, 90, 50)), "card paper")
    s.up("doc", 9.0)
    s.el("lens", 420, 280, 240, 240, "🔍", "emoji", "font-size:200px")
    s.pop("lens", 9.1, None)
    s.to("lens", 9.4, 1.1, x=520, y=260)
    s.el("ok", 1130, 760, 460, 110, "Il recommence ↻", "tag", "background:var(--green)")
    s.pop("ok", 10.1, "ding")
    s.el("bad", 1100, 180, 440, 110, "Pas assez bon", "tag", "background:var(--red)")
    s.pop("bad", 11.4, "err")
    s.to("lens", 11.5, .8, x=200, y=60, rotation=360)
with Shot(13.0, 16.2, "w", "up") as s:
    for k in range(3):
        s.el(f"c{k}", 560, 180 + k * 240, 800, 180, f'<i>{k + 1}</i>Étape à expliquer', "card step")
        s.up(f"c{k}", 13.05 + k * .12)
        s.to(f"c{k}", 14.1 + k * .42, .35, "back.in(1.4)", x=1500, rotation=14, opacity=0)
        cue(14.1 + k * .42, "drop", .25)
    s.text("h", 460, "Rien à expliquer.", 130, "var(--blue)")
    s.pop("h", 15.45, "ding")
with Shot(16.2, 18.7, "blue", "out", 1.12) as s:
    s.el("p", 360, 380, 1200, 320, "Un agent IA", "glass", "font-size:150px")
    s.pop("p", 16.6, "chime", .3)
with Shot(18.7, 24.3) as s:
    for k, (lg, label, t) in enumerate([("openai-icon", "ChatGPT", 19.7), ("n8n-icon", "Automatisation", 20.9)]):
        tile(s, f"c{k}", 190 + k * 570, 340, lg, label, 400, 46)
        s.pop(f"c{k}", t)
    s.el("c2", 1330, 340, 400, 400, '<img src="assets/img/robot-bureau.jpg" style="width:100%;height:100%;object-fit:cover"><b class="lab">Agent IA</b>', "card", "overflow:hidden")
    s.pop("c2", 21.6)
    for k, x in enumerate((595, 1165)):
        s.text(f"ne{k}", 460, "≠", 130, "var(--red)", x, 160)
        s.pop(f"ne{k}", 22.0 + k * .4, "tick", .3)
    s.text("h", 850, "Trois choses <b style='color:var(--blue)'>différentes</b>", 80)
    s.up("h", 22.9)

STAIRS = [("LLM", "openai-icon", 260, 700, 220), ("Workflow IA", "n8n-icon", 745, 540, 380), ("Agent IA", "claude-icon", 1230, 380, 540)]


def stairs(s, t, grow):
    for k, (name, lg, x, y, h) in enumerate(STAIRS):
        s.el(f"st{k}", x, y, 430, h, "", "stair")
        js(f"M.fromTo('{s.sel(f'st{k}')}',{{scaleY:{0 if grow else 1}}},{{scaleY:1,duration:.45,ease:'back.out(1.5)'}},{t + k * .3});")
        s.el(f"lb{k}", x + 35, y - 215, 360, 190, logo(lg, 80) + f"<b style='font-size:40px'>{name}</b>", "card col")


with Shot(24.3, 27.1, "w", "up") as s:
    stairs(s, 25.4, True)
    for k in range(3):
        js(f"M.set('{s.sel(f'lb{k}')}',{{opacity:0}},24.3);")
        cue(25.4 + k * .3, "pop", .2)
    s.text("h", 70, "3 marches", 96)
    s.up("h", 25.8)
with Shot(27.1, 31.0, "w", "zoom", 1.0) as s:
    stairs(s, 27.1, False)
    for k, t in enumerate((27.2, 28.3, 29.7)):
        s.pop(f"lb{k}", t)
    js(f"M.fromTo('#{s.p} .cam',{{x:330,y:-60,scale:1.35}},{{x:-60,y:0,scale:1.3,duration:1.6,ease:'power2.inOut',immediateRender:false}},27.5);")
    s.to(f"#{s.p} .cam", 29.4, .7, x=0, y=0, scale=1)
with Shot(31.0, 34.45, "dark") as s:
    W = [("LLM", 250, 180), ("RAG", 1400, 220), ("Workflow", 790, 140), ("Prompt", 300, 700), ("Agent", 1350, 720), ("ReAct", 840, 820), ("Token", 180, 450), ("API", 1600, 470)]
    for k, (w, x, y) in enumerate(W):
        s.el(f"w{k}", x, y, len(w) * 44 + 100, 130, w, "word")
        s.pop(f"w{k}", 31.05 + k * .09, "tick" if k % 2 == 0 else None)
        js(f"M.to('{s.sel(f'w{k}')}',{{x:{(-1) ** k * 14},duration:.09,yoyo:true,repeat:9}},31.55);")
        s.to(f"w{k}", 32.6, .6, x=0, scale=.7, opacity=.3)
    s.text("h", 450, "En vrai, c'est <b style='color:#9C96EE'>simple</b>", 120, "#fff")
    s.pop("h", 32.8, "chime")

# --- niveau 1
pill(39.6, 41.4, 1, "Le LLM")
bigcards(41.4, 44.6, [("openai-icon", "ChatGPT", 42.0), ("google-gemini", "Gemini", 43.1), ("claude-icon", "Claude", 43.7)])
with Shot(44.6, 47.3) as s:
    pos = [("openai-icon", 270, 130), ("google-gemini", 1430, 130), ("claude-icon", 270, 730), ("mistral-ai-icon", 1430, 730)]
    for k, (lg, x, y) in enumerate(pos):
        s.add(f'<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><path id="{s.id(f"l{k}")}" d="M{x + 110} {y + 110} L960 540" pathLength="1" stroke-dasharray="1" stroke="#9C96EE" stroke-width="7" fill="none"/></svg>')
        tile(s, f"c{k}", x, y, lg, "", 220)
        s.pop(f"c{k}", 44.7 + k * .18, "pop" if k < 2 else None)
        s.draw(f"l{k}", 45.4 + k * .1, .5)
    s.el("core", 790, 370, 340, 340, "LLM", "core")
    s.pop("core", 46.0, "chime")
with Shot(47.3, 50.4, "blue", "left") as s:
    for k, (L, word, t) in enumerate([("L", "Large", 48.3), ("L", "Language", 48.7), ("M", "Model", 49.1)]):
        s.el(f"b{k}", 200 + k * 520, 300, 440, 440, L, "letter")
        s.pop(f"b{k}", 47.4 + k * .15, None)
        s.text(f"w{k}", 800, word, 84, "#fff", 200 + k * 520, 440)
        s.up(f"w{k}", t, "pop")
        s.pulse(f"b{k}", t, 1)
with Shot(50.4, 53.3) as s:
    s.text("fr", 260, "En français", 72, "var(--blue)")
    s.up("fr", 50.5)
    for k, (word, t) in enumerate([("Grand", 51.4), ("modèle", 51.8), ("de langage", 52.3)]):
        s.el(f"b{k}", [120, 690, 1260][k], 450, 540, 240, word, "card big")
        s.pop(f"b{k}", t)
with Shot(53.3, 56.5, "w", "up") as s:
    for k in range(12):
        y = 80 + (k * 137) % 720
        x = 90 + (k % 3) * 120
        s.el(f"pg{k}", x, y, 220, 280, "<u></u>" * 8, "card page")
        t = 53.6 + k * .17
        s.pop(f"pg{k}", t, "tick" if k % 3 == 0 else None, .18)
        s.to(f"pg{k}", t + .35, .55, "power2.in", x=1390 - x, y=400 - y, scale=.1, opacity=0, rotation=30)
    s.el("core", 1280, 320, 440, 440, logo("openai-icon", 220) + "<b style='font:900 42px Inter'>le modèle</b>", "card col")
    s.up("core", 53.4)
    s.pulse("core", 55.1, 3, 1.07)
with Shot(56.5, 60.9, "dark", "zoom", 1.12) as s:
    s.el("globe", 660, 240, 600, 600, "🌍", "emoji", "font-size:480px")
    s.pop("globe", 56.6, "whoosh", .3)
    for k, (w, x, y) in enumerate([("Wikipédia", 220, 220), ("Blogs", 1420, 200), ("Forums", 180, 760), ("Journaux", 1430, 780), ("Livres", 800, 80), ("GitHub", 800, 880)]):
        s.el(f"w{k}", x, y, 320, 110, w, "chip")
        s.pop(f"w{k}", 57.0 + k * .22, "tick")
        s.to(f"w{k}", 59.7, .5, "power3.in", x=800 - x, y=480 - y, scale=.1, opacity=0)
    s.to("globe", 59.6, .5, "power3.in", scale=.15, opacity=0)
    s.el("core", 760, 340, 400, 400, logo("openai-icon", 240), "card col")
    s.pop("core", 60.1, "pop", .35)
cards(60.9, 64.2, [("🌐", "des sites", 61.3), ("📚", "des livres", 62.0), ("📰", "des articles", 62.6), ("💬", "des forums", 63.4)])
with Shot(64.2, 67.2, "w", "left") as s:
    s.el("r", 190, 240, 720, 600, "<span>🍲</span>des recettes de cuisine", "card icon")
    s.pop("r", 64.3)
    s.el("code", 1010, 240, 720, 600, "".join(f'<p>{l}</p>' for l in ["def repondre(question):", "    mots = decouper(question)", "    for i in range(1000):", "        suite = deviner(mots)", "        mots.append(suite)", "    return mots"]), "codew")
    s.side("code", 65.6, 500, "pop")
photo(67.2, 71.7, "humain-livres", [("Toi, toute ta vie : quelques livres", 67.5, 150, 860), ("Lui : toute la bibliothèque", 69.6, 980, 130)])
with Shot(71.7, 75.8, "blue", "up") as s:
    s.el("ed", 310, 190, 1300, 720, '<div class="tb"><span class="ai">✦ Ask AI</span><span>Inter ▾</span><span>16 px</span><span><b>B</b></span></div>'
         f'<div class="edt">{s.typed("q", "Bonjour Julien, je vous propose une réunion jeudi.", 71.9, 1.8)}</div>'
         f'<div class="fix" id="{s.id("fx")}"><s>je vous propose</s> → <b>je te propose</b> ✓</div>', "card win2")
    s.up("ed", 71.75)
    cursor(s, "cu", 1500, 950, 480, 420, 73.8)
    s.up("fx", 74.6, "ding", 40)
with Shot(75.8, 77.7, "w", "zoom", 1.3) as s:
    s.el("lg", 760, 340, 400, 400, logo("openai-icon", 320), "row")
    s.pop("lg", 75.9, "pop", .3)
    cursor(s, "cu", 1500, 900, 1000, 580, 76.5)
bigbar(77.7, 81.2, "Écris un mail à Julien pour une réunion", 77.8, 2.4)
chat(81.2, 86.2, "Écris un mail à Julien pour une réunion", "Bien sûr ! Voici ton mail. Objet : Réunion cette semaine. Salut Julien, on se cale une réunion jeudi après-midi ? Dis-moi l'heure qui t'arrange. À bientôt !", 81.35,
     tags=[("① L'entrée", 83.0, 1530, 150, "var(--blue)"), ("② La sortie", 84.5, 1530, 560, "var(--green)")])
with Shot(86.2, 87.1, "dark", "zoom", 1.2) as s:
    s.text("h", 440, "✨ De la magie ✨", 140, "#fff")
    s.pop("h", 86.25, "chime", .35)
bigbar(87.1, 91.5, "Elle est quand ma prochaine réunion avec Julien ?", 87.7, 2.9)
chat(91.5, 93.6, "Elle est quand ma prochaine réunion avec Julien ?", "Désolé, je n'ai pas accès à ton agenda.", 91.6, hl="pas accès à ton agenda.")
photo(93.6, 95.7, "magicien", [("Il n'a jamais vu ton agenda", 93.9, 520, 870)])
with Shot(95.7, 101.85, "w", "up") as s:
    s.text("h", 90, "Deux choses à retenir", 76)
    s.up("h", 95.8)
    s.el("a", 180, 300, 700, 600, '<span>🌍</span><b>Il sait tout sur le monde</b>', "card icon")
    s.pop("a", 98.2)
    s.el("b", 1040, 300, 700, 600, logo("google-calendar", 220) + '<b>Ta vie : rien</b>', "card icon")
    s.pop("b", 100.0, "err")
with Shot(101.85, 104.6) as s:
    for k, (lg, label, x) in enumerate([("google-calendar", "Ton agenda", 240), ("google-docs", "Tes fichiers", 760), ("google-gmail", "Tes mails", 1280)]):
        tile(s, f"c{k}", x, 340, lg, label, 400, 44)
        s.up(f"c{k}", 101.95 + k * .1)
        s.el(f"lk{k}", x + 290, 280, 130, 130, "🔒", "emoji", "font-size:110px")
        s.pop(f"lk{k}", 102.5 + k * .55, "crack", .25)
    s.text("h", 850, "tant que personne ne le <b style='color:var(--blue)'>branche</b>", 72)
    s.up("h", 102.3)
with Shot(104.6, 109.7, "dark", "left", 1.1) as s:
    s.text("h", 170, "Il ne prend jamais l'initiative", 80, "#fff")
    s.up("h", 105.7)
    s.el("bar", 230, 480, 1460, 190, f'<i>+</i><div class="tx"><span style="color:#9a9ab0">En attente de ta question</span><em id="{s.id("cr")}"></em></div>{MIC}<div class="send">↑</div>', "card bar")
    s.up("bar", 104.7)
    js(f"M.to('{s.sel('cr')}',{{opacity:0,duration:.01,yoyo:true,repeat:9,repeatDelay:.45}},105);")
    for k, t in enumerate((107.5, 108.6, 109.0)):
        s.text(f"z{k}", 340 - k * 60, "z", 70 + k * 30, "#9C96EE", 1520 + k * 80, 100)
        s.pop(f"z{k}", t, "tick")
with Shot(109.7, 113.9, "w", "zoom", 1.12) as s:
    s.el("n", 510, 130, 900, 210, logo("google-calendar", 110) + "<div><b>Réunion avec Julien</b><br>dans 5 minutes</div>", "card notif")
    js(f"M.fromTo('{s.sel('n')}',{{y:-260,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'back.out(1.5)'}},110.1);")
    cue(110.1, "chime", .3)
    s.text("cd", 420, "05:00", 260, "var(--red)")
    s.pop("cd", 110.9, "tick", .35)
    for t in (111.7, 112.3, 112.9):
        s.pulse("cd", t, 1, 1.08)
        cue(t, "tick", .3)
    s.text("h", 800, "Il ne te prévient pas", 90)
    s.up("h", 112.1)

# --- niveau 2
pill(113.9, 116.6, 2, "Le workflow IA", abo=True)
cards(116.6, 121.6, [("🥚", "1. Casser les œufs", 118.7), ("🥣", "2. Mélanger", 119.4), ("🍳", "3. Cuire", 120.3)], "Comme une recette de cuisine", 118.0, trans="up", ty=130)
with Shot(121.6, 125.2, "w", "left") as s:
    flow(s, [("openai-icon", "L'IA", "suit la liste", 121.65), ("google-calendar", "Étape 1", "l'agenda", 122.2), ("google-gmail", "Étape 2", "la réponse", 122.7)], 380, gap=240, size=270)
    s.el("dot", 420, 490, 50, 50, "", "dot2")
    s.pop("dot", 122.6, None)
    s.to("dot", 122.9, 1.9, "none", x=1030)
    s.text("h", 130, "On reprend ton agenda", 76)
    s.up("h", 123.5)
with Shot(125.2, 128.5, "blue") as s:
    tile(s, "a", 300, 340, "openai-icon", "L'IA", 400, 44)
    tile(s, "b", 1220, 340, "google-calendar", "Google Agenda", 400, 44)
    s.pop("a", 125.3)
    s.pop("b", 126.0)
    s.el("cab", 700, 525, 520, 30, "", "cable")
    s.grow("cab", 126.4, .6)
    s.el("ok", 880, 460, 160, 160, "✓", "ok")
    s.pop("ok", 127.05, "plug", .35)
bigbar(128.5, 132.5, "Pour un rendez-vous, regarde d'abord mon agenda", 128.55, 3.0)
with Shot(132.5, 136.1, "w", "up") as s:
    gantt(s, 132.7, 134.0)
chat(136.1, 139.6, "Elle est quand ma réunion avec Julien ?", "D'après ton agenda : jeudi à 14 heures.", 136.2, hl="jeudi à 14 heures.",
     tags=[("Réglé ✓", 137.7, 1530, 500, "var(--green)")])
chat(139.6, 143.9, "Et la route jusqu'au bureau, elle est chargée ?", "Je ne sais pas. Je peux seulement regarder ton agenda.", 142.4, hl="seulement regarder ton agenda.",
     tags=[("Bloqué ✕", 143.0, 1530, 500, "var(--red)")])
with Shot(143.9, 149.0, "w", "left") as s:
    tile(s, "a", 130, 340, "google-calendar", "La recette", 400, 44)
    s.pop("a", 144.1)
    mapcard(s, "m", 700, 130, 1100, 760, True)
    s.el("x", 450, 290, 130, 130, "✕", "ok", "background:var(--red)")
    s.pop("x", 146.0, "err", .3)
    s.el("tg", 990, 920, 520, 110, "Embouteillages ?", "tag", "background:var(--red)")
    s.pop("tg", 147.9)
ROW = [("openai-icon", "L'IA", "le modèle"), ("google-calendar", "Agenda", "tes rendez-vous"), ("google-maps", "Maps", "la route")]
with Shot(149.0, 154.8) as s:
    s.text("h", 130, "On ajoute deux étapes", 84)
    s.up("h", 149.7)
    flow(s, [(a, b, c, t) for (a, b, c), t in zip(ROW, (149.05, 149.4, 153.7))], 380, x0=240, gap=300, size=280)
    cursor(s, "cu", 1700, 920, 1540, 560, 152.9)
with Shot(154.8, 158.0, "w", "left") as s:
    flow(s, [(a, b, c, 154.8 + k * .06) for k, (a, b, c) in enumerate(ROW)], 400, x0=130, gap=190, size=240)
    s.el("v", 1500, 400, 240, 240, "🔊", "card emoji", "font-size:130px")
    s.pop("v", 155.8, "pop", .3)
    s.el("vt", 1430, 690, 380, 90, "Voix haute", "tag", "background:var(--blue)")
    s.pop("vt", 157.2)
with Shot(158.0, 161.6, "w", "up") as s:
    mapcard(s, "m", 160, 100, 1600, 880, False)
    s.el("q", 240, 170, 760, 120, "« La route est chargée ? »", "chip")
    s.pop("q", 158.4)
    s.el("r", 1020, 780, 660, 120, "La route est dégagée ✓", "tag", "background:var(--green)")
    s.pop("r", 160.6, "ding")
with Shot(161.6, 166.8, "dark", "zoom", 1.1) as s:
    s.text("h", 130, "🔊 « Tu arrives dans 15 minutes »", 76, "#fff")
    s.up("h", 161.7)
    for k, h in enumerate([60, 130, 220, 160, 300, 380, 240, 120, 200, 340, 260, 140, 90, 210, 330, 190, 110, 70, 150, 250, 180, 100, 60]):
        s.el(f"b{k}", 330 + k * 56, 510 - h // 2, 28, h, "", "wave")
        step = .16 + (k % 5) * .03
        js(f"M.fromTo('{s.sel(f'b{k}')}',{{scaleY:.1}},{{scaleY:{.55 + (k * 7 % 10) / 20},duration:{step:.2f},yoyo:true,repeat:{int(3.6 / step)},ease:'sine.inOut'}},161.7);")
    tile(s, "m", 560, 780, "google-maps", "", 200)
    tile(s, "v", 1160, 780, "openai-icon", "", 200)
    s.pop("m", 164.2)
    s.pop("v", 165.7)
with Shot(166.8, 169.15, "blue", "out", 1.14) as s:
    s.el("p", 410, 390, 1100, 300, "Un agent IA ?", "stamp", "font-size:120px")
    stamp(s, "p", 167.7)
with Shot(175.6, 178.3, "w", "left", 1.0) as s:
    s.text("h", 180, "Sur <b style='color:var(--blue)'>tes</b> rails", 100)
    s.up("h", 176.9)
    ties = "".join(f'<rect x="{i * 110}" y="20" width="26" height="150" rx="8" fill="#9C96EE"/>' for i in range(27))
    s.el("r", 0, 560, 2900, 200, f'<svg width="2900" height="200">{ties}<rect y="45" width="2900" height="16" fill="#0B0B1A"/><rect y="130" width="2900" height="16" fill="#0B0B1A"/></svg>', "row", "justify-content:flex-start")
    s.to("r", 175.6, 2.7, "none", x=-900)
    s.el("tr", 700, 450, 440, 300, "🚂", "emoji", "font-size:260px")
    js(f"M.set('{s.sel('tr')}',{{scaleX:-1}},175.6);")
    s.up("tr", 175.65, "whoosh", 0, .3)
with Shot(178.3, 183.7, "blue", "up") as s:
    s.text("h", 120, "Un workflow", 110, "#fff")
    s.up("h", 179.2)
    for k, (ic, txt, t) in enumerate([("📝", "tu écris les étapes", 180.6), ("⏱️", "à l'avance", 181.6), ("➡️", "l'IA les suit dans l'ordre", 182.5)]):
        s.el(f"c{k}", 130 + k * 570, 340, 520, 560, f"<span>{ic}</span>{txt}", "card icon")
        s.pop(f"c{k}", t)
with Shot(183.7, 186.2) as s:
    s.el("col", 610, 0, 700, 1400, "".join(f'<div class="wheel{" sel" if w == "RAG" else ""}">{w}</div>' for w in ["LLM", "Prompt", "Token", "API", "RAG", "Agent", "MCP"]), "wcol")
    js(f"M.fromTo('{s.sel('col')}',{{y:520}},{{y:{540 - 75 - 4 * 180},duration:1.45,ease:'power3.out'}},183.75);")
    for k in range(5):
        cue(183.9 + k * .22, "tick", .25)
    s.el("fr", 560, 445, 800, 190, "", "frame")
    s.pop("fr", 185.3, "ding", .3)
with Shot(186.2, 190.1, "w", "left") as s:
    for k, (L, word, t) in enumerate([("R", "Retrieval", 187.3), ("A", "Augmented", 188.0), ("G", "Generation", 188.5)]):
        s.el(f"b{k}", 200 + k * 520, 260, 440, 440, L, "letter", "background:var(--blue);color:#fff")
        s.pop(f"b{k}", 186.3 + k * .15, None)
        s.text(f"w{k}", 770, word, 80, "var(--ink)", 200 + k * 520, 440)
        s.up(f"w{k}", t, "pop")
        s.pulse(f"b{k}", t, 1)
with Shot(190.1, 193.4, "blue", "up") as s:
    for k, (txt, t) in enumerate([("Génération", 191.0), ("augmentée", 191.7), ("par recherche", 192.4)]):
        s.el(f"c{k}", 460, 180 + k * 260, 1000, 210, txt, "card big")
        s.side(f"c{k}", t, -600 if k % 2 == 0 else 600, "pop")
with Shot(193.4, 196.2) as s:
    s.text("h", 140, "<b style='color:var(--blue)'>Chercher</b> avant de répondre", 90)
    s.up("h", 194.1)
    flow(s, [("google-icon", "Il cherche", "", 194.5), ("google-docs", "Il trouve", "", 195.0), ("openai-icon", "Il répond", "", 195.5)], 440, gap=220, size=270)
photo(196.2, 199.1, "eleve-cahier", [("📓 le cahier", 197.7, 1270, 860), ("La question", 198.8, 160, 130)])
with Shot(199.1, 204.2, "w", "up") as s:
    gantt(s, 199.9, 201.3)
    s.el("rag", 250, 860, 560, 120, "C'est du RAG ✓", "tag", "background:var(--green)")
    s.pop("rag", 202.8, "chime", .3)

# --- 2e exemple
with Shot(204.2, 206.1, "blue", "out", 1.12) as s:
    s.el("p", 260, 410, 1400, 260, "Exemple n° 2", "glass")
    s.pop("p", 204.3, "chime")
with Shot(206.1, 210.8, "w", "up") as s:
    post(s, "a", 300, 90, "instagram-icon", 128, "Nouvelle bougie ✨", w=580)
    post(s, "b", 1040, 90, "facebook", 64, "Disponible en boutique", w=580)
    s.side("a", 206.2, -500, "pop")
    s.side("b", 207.6, 500, "pop")
    s.el("auto", 710, 940, 500, 110, "Tout seul ⚙️", "tag", "background:var(--blue)")
    s.pop("auto", 209.8, "ding")
with Shot(210.8, 213.5, "blue", "zoom", 1.2) as s:
    tile(s, "n", 710, 270, "n8n-icon", "n8n", 500, 90)
    s.pop("n", 212.1, "pop", .35)
    s.text("h", 850, "un outil pour automatiser", 70, "#fff")
    s.up("h", 211.3)
NODES = [("google-sheets", "Google Sheets", "les liens"), ("perplexity-icon", "Perplexity", "résume"), ("openai-icon", "OpenAI", "écrit le post"), ("instagram-icon", "Instagram", "publie")]
with Shot(213.5, 218.9, "w", "zoom", 1.08) as s:
    flow(s, [(a, b, c, t) for (a, b, c), t in zip(NODES, (213.7, 214.9, 215.7, 216.3))], 400)
    s.text("h", 130, "Ta recette, <b style='color:var(--blue)'>dessinée</b>", 90)
    s.up("h", 217.0)


def nodeshot(a, b, lg, title, sub, t, panel):
    with Shot(a, b, "w", "left", 1.04) as s:
        s.add('<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><path d="M0 500H1920" stroke="#0B0B1A" stroke-width="7" fill="none"/></svg>')
        s.el("n", 230, 320, 360, 360, logo(lg, 220), "card node")
        s.pop("n", a + .1)
        s.add(f'<div class="nl" style="left:160px;top:710px;width:500px;font-size:40px"><b style="font-size:54px">{title}</b>{sub}</div>')
        cursor(s, "cu", 700, 950, 430, 480, max(a + .3, t - .7))
        panel(s, t)


def p_sheet(s, t):
    s.el("pn", 800, 160, 960, 750, f'<div class="ph1">{logo("google-sheets", 56)}<b>Mes produits</b></div><table>' +
         "".join(f'<tr id="{s.id(f"r{i}")}"><td>{i + 1}</td><td>https://boutique.fr/produit-{i + 1}</td></tr>' for i in range(6)) + "</table>", "card sheet")
    s.up("pn", t, "pop")
    for i in range(6):
        s.up(f"r{i}", t + .4 + i * .17, "tick" if i % 2 == 0 else None, 30)


def p_sum(s, t):
    s.el("art", 760, 170, 500, 720, "<b>Article</b>" + "".join(f'<u style="width:{w}%"></u>' for w in (90, 96, 70, 94, 82, 98, 60, 88, 92, 75)), "card paper")
    s.up("art", t - .4)
    s.el("sum", 1320, 320, 520, 420, "<b>Résumé</b>" + "".join(f'<u style="width:{w}%"></u>' for w in (95, 75, 85)), "card paper", "border:6px solid var(--blue)")
    s.pop("sum", 227.0, "ding")
    s.to("art", 226.4, .5, scale=.86, opacity=.5)


def p_openai(s, t):
    s.el("pn", 790, 250, 1000, 580, f'<div class="ph1">{logo("openai-icon", 56)}<b>ChatGPT écrit…</b></div><div class="edt">{s.typed("p", "✨ Notre nouvelle bougie est arrivée ! Cire naturelle, fleurs séchées et une ambiance douce pour tes soirées.", t + .2, 2.2)}</div>', "card sheet")
    s.up("pn", t, "pop")


nodeshot(218.9, 223.2, "google-sheets", "1re case", "Google Sheets", 219.9, p_sheet)
nodeshot(223.2, 227.5, "perplexity-icon", "2e case", "Perplexity lit et résume", 225.1, p_sum)
nodeshot(227.5, 233.4, "openai-icon", "3e case", "OpenAI (ChatGPT)", 230.8, p_openai)
with Shot(233.4, 238.3, "w", "zoom", 1.08) as s:
    s.el("ck", 190, 300, 480, 480, f'<svg viewBox="0 0 100 100" width="100%" height="100%"><circle cx="50" cy="50" r="44" fill="#fff" stroke="#22B356" stroke-width="6"/><line id="{s.id("hh")}" x1="50" y1="50" x2="50" y2="18" stroke="#0B0B1A" stroke-width="5" stroke-linecap="round"/><line x1="50" y1="50" x2="72" y2="50" stroke="#0B0B1A" stroke-width="5" stroke-linecap="round"/></svg>', "row")
    s.pop("ck", 234.2)
    js(f"M.to('{s.sel('hh')}',{{rotation:1080,svgOrigin:'50 50',duration:2.2,ease:'power1.inOut'}},235.3);")
    cue(235.4, "tick", .3)
    for k in range(9):
        on = k % 3 == 0
        s.el(f"d{k}", 790 + (k % 3) * 340, 170 + (k // 3) * 230, 300, 200, f"<b>{k + 1}</b>{'10 h 00' if on else ''}", "card day", "background:var(--blue);color:#fff" if on else "")
        s.up(f"d{k}", 233.5 + k * .06)
        if on:
            s.pulse(f"d{k}", 236.4 + (k // 3) * .45, 1)
            cue(236.4 + (k // 3) * .45, "pop", .25)
    s.text("h", 900, "Tous les 3 jours, à 10 h", 80, "var(--blue)")
    s.up("h", 236.8)
with Shot(238.3, 243.6, "blue", "up") as s:
    s.el("pn", 330, 220, 1260, 640, f'<div class="ph1">{logo("openai-icon", 56)}<b>Modèle : ChatGPT</b></div><label>Message</label><div class="field">{s.typed("p", "Écris un post court et joyeux.", 241.5, 1.4)}<em></em></div>', "card sheet")
    s.up("pn", 238.4, "pop")
    cursor(s, "cu", 1500, 950, 620, 560, 240.3)
with Shot(243.6, 246.2, "w", "zoom", 1.14) as s:
    s.el("q", 310, 290, 1300, 220, "« Écris un post court et joyeux. »", "card big", "font-size:64px")
    s.up("q", 243.65)
    s.el("a", 460, 650, 440, 140, "la consigne", "tag", "background:var(--blue);font-size:60px")
    s.pop("a", 244.5)
    s.el("b", 1020, 650, 440, 140, "le prompt", "tag", "background:var(--ink);font-size:60px")
    s.pop("b", 245.4, "ding")
with Shot(246.2, 249.7, "w", "left") as s:
    post(s, "a", 640, 70, "instagram-icon", 2, "Voici un produit.", True, 640)
    s.up("a", 246.3)
    s.el("y", 1380, 330, 320, 320, "🥱", "emoji", "font-size:270px")
    s.pop("y", 248.8, "err", .3)
with Shot(249.7, 253.9, "w", "up") as s:
    flow(s, [(a, b, c, 249.75 + k * .12) for k, (a, b, c) in enumerate(NODES)])
    for k in range(4):
        s.el(f"v{k}", 340 + k * 420, 370, 100, 100, "✓", "ok")
        s.pop(f"v{k}", 251.0 + k * .3, "tick", .3)
    s.text("h", 850, "Pour elle, le travail est <b style='color:var(--green)'>fini</b>", 80)
    s.up("h", 252.8)
with Shot(253.9, 259.8) as s:
    for k, (ic, txt, t) in enumerate([("👀", "tu relis", 254.4), ("✏️", "tu changes la consigne", 255.2), ("🔁", "tu relances", 256.1)]):
        s.el(f"c{k}", 100, 130 + k * 290, 800, 240, f"<span>{ic}</span>{txt}", "card line")
        s.side(f"c{k}", t, -600, "pop")
    post(s, "bad", 1120, 90, "instagram-icon", 2, "Voici un produit.", True, 600)
    s.up("bad", 254.0)
    post(s, "good", 1120, 90, "instagram-icon", 240, "Ta soirée vient de changer ✨🕯️", False, 600)
    s.pop("good", 258.7, "ding", .35)
with Shot(259.8, 265.0, "blue", "out") as s:
    s.el("c", 610, 210, 700, 660, '<span>🧠</span><b>Tu réfléchis</b>', "card icon")
    s.pop("c", 261.8, "chime")
    s.el("q1", 130, 250, 500, 180, "Qu'est-ce qui<br>ne va pas ?", "chip")
    s.pop("q1", 262.9)
    s.el("q2", 1310, 660, 480, 180, "Comment<br>corriger ?", "chip")
    s.pop("q2", 263.8)
with Shot(265.0, 268.0, "w", "left") as s:
    s.text("h", 140, "⚙️ Tu agis", 110, "var(--blue)")
    s.up("h", 265.05)
    s.el("f", 260, 420, 1400, 210, s.typed("p", "Commence par une question.", 265.9, .8), "card big")
    s.up("f", 265.4)
    s.el("go", 760, 750, 400, 130, "▶ Relancer", "tag", "background:var(--green);font-size:54px")
    s.pop("go", 266.4, None)
    cursor(s, "cu", 1500, 950, 970, 800, 266.6)

question(272.4, 275.5, "Qui réfléchissait ?", 273.0, "TOI", 274.75)
question(275.5, 278.2, "Qui voyait le post ennuyeux ?", 275.55, "TOI", 277.55)
question(278.2, 281.6, "Qui changeait et relançait ?", 278.25, "ENCORE TOI", 280.6)
with Shot(281.6, 284.9, "w", "up") as s:
    s.text("h", 130, "L'IA, elle, exécutait", 90)
    s.up("h", 281.7)
    flow(s, [(a, b, c, 281.65 + k * .08) for k, (a, b, c) in enumerate(NODES)])
    for k in range(4):
        s.pulse(f"n{k}", 282.9 + k * .45, 1, 1.18)
        cue(282.9 + k * .45, "tick", .3)
photo(284.9, 288.3, "robot-bureau", [("Et si on lui confiait ce travail ?", 286.0, 430, 860)], "dark")
cards(288.3, 292.75, [("🧭", "elle choisit l'étape", 288.3), ("🔎", "elle regarde le résultat", 289.6), ("🔁", "elle décide de recommencer", 290.9)], "C'est elle qui décide", 291.1, trans="zoom", color="var(--blue)")


def column(s, k, x, t, name, lg, rows, color):
    s.el(k, x, 140, 760, 800, f'<div class="ph1">{logo(lg, 80)}<b style="color:{color}">{name}</b></div>', "card sheet", f"border:8px solid {color}")
    s.up(k, t, "pop")
    for i, (txt, tt) in enumerate(rows):
        s.el(f"{k}r{i}", x + 60, 390 + i * 220, 640, 170, txt, "card line2")
        s.side(f"{k}r{i}", tt, -120, "pop")


with Shot(297.7, 302.5, "w", "left") as s:
    column(s, "w", 580, 298.0, "Workflow", "n8n-icon", [("👤 tu décides", 300.2), ("🤖 l'IA exécute", 301.3)], "#EA4B71")
with Shot(302.5, 305.5, "w", "left") as s:
    column(s, "a", 580, 302.55, "Agent", "claude-icon", [("👤 tu donnes le but", 303.4), ("🤖 l'IA décide", 304.5)], "#0201E5")
with Shot(305.5, 309.4, "w", "up") as s:
    for k, (ic, txt, t) in enumerate([("🔢", "le nombre d'étapes", 305.7), ("💪", "la puissance des outils", 308.0)]):
        s.el(f"c{k}", 240 + k * 780, 280, 660, 560, f"<span>{ic}</span>{txt}", "card icon")
        s.pop(f"c{k}", t)
        s.el(f"x{k}", 750 + k * 780, 230, 180, 180, "✕", "ok", "background:var(--red);font-size:110px")
        s.pop(f"x{k}", t + .6, "err", .3)
    s.text("h", 90, "La différence, ce n'est pas…", 76)
    s.up("h", 305.55)
with Shot(309.4, 312.0, "blue", "out", 1.14) as s:
    s.text("h", 420, "Qui décide ?", 200, "#fff")
    s.pop("h", 310.6, "chime", .35)

# --- niveau 3
pill(312.0, 314.1, 3, "L'agent IA", abo=True)
bigbar(314.1, 319.0, "Prépare un bon post sur mes produits", 317.0, 1.3)
with Shot(319.0, 322.9) as s:
    img(s, "im", 120, 70, 1680, 940, "robot-bureau")
    s.el("t1", 160, 140, 760, 130, "💭 De quoi ai-je besoin ?", "chip")
    s.pop("t1", 320.6)
    s.el("t2", 1080, 840, 660, 130, "📰 Lire les articles", "chip")
    s.pop("t2", 321.8)
with Shot(322.9, 326.7, "w", "left") as s:
    s.text("h", 130, "Avec quel outil ?", 96)
    s.up("h", 323.0)
    for k, (lg, name) in enumerate([("microsoft-word", "Word"), ("microsoft-excel", "Excel"), ("google-sheets", "Google Sheets")]):
        tile(s, f"c{k}", 270 + k * 480, 370, lg, name, 420, 44)
        s.pop(f"c{k}", 323.1 + k * .2)
    s.pulse("c2", 324.0, 2)
    for k in (0, 1):
        s.to(f"c{k}", 324.9, .3, opacity=.25, scale=.85)
    s.el("ok", 1580, 310, 150, 150, "✓", "ok")
    s.pop("ok", 325.7, "ding", .35)
with Shot(326.7, 331.9, "w", "up") as s:
    flow(s, [("claude-icon", "L'agent", "décide", 326.75), ("google-sheets", "Ouvre", "le tableau", 328.2), ("google-docs", "Lit", "les articles", 329.3), ("instagram-icon", "Écrit", "le 1er post", 330.5)], 400, gap=170, size=270)
    cursor(s, "cu", 300, 900, 830, 540, 327.5)
with Shot(331.9, 336.0) as s:
    s.el("pn", 330, 250, 1260, 600, f'<div class="ph1">{logo("instagram-icon", 56)}<b>Brouillon 1</b></div><div class="edt"><span id="{s.id("old")}">Voici un produit.</span></div><div class="edt" style="color:var(--blue)">{s.typed("n", "Et si ta soirée sentait la fleur séchée ?", 334.9, .9)}</div>', "card sheet")
    s.up("pn", 332.0, "pop")
    s.el("t", 1220, 190, 560, 120, "« C'est ennuyeux »", "tag", "background:var(--red)")
    s.pop("t", 333.4, "err")
    s.to("old", 334.0, .3, color="#E5484D", textDecoration="line-through", opacity=.5)
with Shot(336.0, 341.1, "w", "left") as s:
    tile(s, "a", 250, 320, "claude-icon", "L'agent", 400, 46)
    tile(s, "b", 1270, 320, "openai-icon", "2e IA : le juge", 400, 46)
    s.pop("a", 336.05)
    s.pop("b", 337.0)
    s.el("doc", 830, 410, 260, 220, "📄", "card emoji", "font-size:120px")
    s.side("doc", 336.4, -380, "whoosh")
    for k in range(5):
        s.text(f"st{k}", 740, "★", 110, "#F0B90B", 660 + k * 120, 120)
        s.pop(f"st{k}", 338.0 + k * .28, "tick", .3)
    s.el("ok", 710, 910, 500, 110, "Assez bon ✓", "tag", "background:var(--green)")
    s.pop("ok", 340.3, "ding", .35)
with Shot(341.1, 345.2, "blue", "out", 1.1) as s:
    s.el("p", 360, 380, 1200, 320, "ReAct", "glass", "font-size:180px")
    s.pop("p", 342.4, "chime", .3)
    s.text("h", 800, "la façon de travailler d'un agent", 66, "#fff")
    s.up("h", 341.3)
with Shot(345.2, 348.5) as s:
    s.el("a", 200, 260, 660, 560, "<span>🧠</span><b>Reason</b>réfléchir", "card icon")
    s.el("b", 1060, 260, 660, 560, "<span>⚙️</span><b>Act</b>agir", "card icon")
    s.pop("a", 345.3)
    s.pop("b", 346.9)
    s.text("plus", 440, "+", 160, "var(--blue)", 860, 200)
    s.pop("plus", 346.8, None)
photo(348.5, 352.1, "robot-chef", [("Les 3 marches en un dîner", 350.3, 150, 130)])
with Shot(352.1, 355.1, "w", "left") as s:
    tile(s, "a", 220, 340, "openai-icon", "LLM", 400, 52)
    s.pop("a", 352.3)
    s.el("r", 850, 180, 850, 700, "<b>Recette</b>" + "".join(f'<u style="width:{w}%"></u>' for w in (90, 80, 94, 70, 86, 60)), "card paper")
    s.up("r", 353.4, "pop")
    s.el("tg", 1000, 910, 560, 110, "il te la donne", "tag", "background:var(--blue)")
    s.pop("tg", 354.4)
with Shot(355.1, 359.4, "w", "left") as s:
    s.text("h", 130, "Workflow : il <b style='color:var(--blue)'>suit</b> ta recette", 80)
    s.up("h", 355.3)
    for k, ic in enumerate(["🥕", "🔪", "🍳", "🍽️"]):
        s.el(f"c{k}", 130 + k * 440, 380, 340, 420, f"<span>{ic}</span>étape {k + 1}", "card icon")
        s.pop(f"c{k}", 355.5 + k * .2)
        s.el(f"v{k}", 390 + k * 440, 340, 110, 110, "✓", "ok")
        s.pop(f"v{k}", 357.6 + k * .32, "tick", .3)
photo(359.4, 362.6, "robot-chef", [("« Prépare-moi un bon dîner »", 360.6, 500, 850)])
with Shot(362.6, 366.1, "w", "zoom", 1.06) as s:
    for k, (ic, txt, t) in enumerate([("🍝", "il choisit", 363.1), ("🛒", "il fait les courses", 364.0), ("👅", "il goûte", 364.9), ("🔧", "il corrige", 365.3)]):
        s.el(f"c{k}", 70 + k * 455, 260, 420, 560, f"<span>{ic}</span>{txt}", "card icon")
        s.pop(f"c{k}", t, "pop" if k < 3 else "ding")
    s.text("h", 90, "L'agent fait tout", 80, "var(--blue)")
    s.up("h", 362.65)
with Shot(372.0, 374.7) as s:
    for k, (ic, txt, t, col) in enumerate([("👤", "Un humain écrit tout<br><b style='color:var(--red)'>pas un agent</b>", 372.05, "#E5484D"), ("🤖", "L'IA décide<br><b style='color:var(--green)'>un agent</b>", 373.4, "#22B356")]):
        s.el(f"c{k}", 240 + k * 780, 240, 660, 620, f"<span>{ic}</span>{txt}", "card icon", f"border:10px solid {col}")
        s.pop(f"c{k}", t, "pop" if k == 0 else "ding")
with Shot(374.7, D, "w", "up", 1.0) as s:
    s.el("bar", 260, 800, 1400, 200, f'<img src="assets/logos/youtube-icon.svg" style="width:110px;height:90px"><b>Babi AI</b><span id="{s.id("like")}" class="btn">👍 J\'aime</span><span class="btn">↗ Partager</span><span id="{s.id("sub")}" class="btn" style="background:#E5484D;color:#fff">S\'abonner</span>', "card ytbar")
    s.up("bar", 374.8, "pop", 300)
    cursor(s, "cu", 1700, 600, 960, 900, 375.8)
    s.to("like", 376.45, .2, backgroundColor="#0201E5", color="#ffffff")
    s.to("cu", 377.1, .5, x=1500)
    s.to("sub", 377.7, .2, backgroundColor="#22B356")
    cue(377.65, "click", .35)
    cue(377.75, "ding", .35)

# =================================================================== assemblage
(HERE / "assets/fonts").mkdir(parents=True, exist_ok=True)
for fn in (KIT / "fonts").glob("*.woff2"):
    shutil.copy(fn, HERE / "assets/fonts" / fn.name)

LIB, SR = AIS / "tools/short_bleu/sfx_lib", 44100
bed = np.zeros(int(SR * (D + 1)), dtype=np.float32)
cache = {}


def load(name):
    if name not in cache:
        with wave.open(str(LIB / f"{name}.wav")) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768
            if w.getnchannels() == 2:
                x = x.reshape(-1, 2).mean(1)
            if w.getframerate() != SR:
                x = np.interp(np.arange(0, len(x), w.getframerate() / SR), np.arange(len(x)), x).astype(np.float32)
        x = x[: int(SR * (1.6 if name == "typing" else 2.0))]
        cache[name] = x / (np.abs(x).max() + 1e-9)
    return cache[name]


last = {}
for t, name, vol in sorted(CUES):
    if t - last.get(name, -9) < .14:   # pas de rafales
        continue
    last[name] = t
    i = max(0, int(t * SR))
    x = (load(name) * vol * .8)[: len(bed) - i]
    bed[i:i + len(x)] += x
with wave.open(str(HERE / "assets/sfx.wav"), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(bed, -1, 1) * 32767).astype("<i2").tobytes())

av_html, av_js, wipes = [], [], []
for name, a, b in AV:
    cls = "av avc" if name == "A7" else "av"
    inner = (f'<video id="v{name}" class="clip" src="assets/avatar/{name}.mp4" data-start="{a}" data-duration="{b - a:.2f}" data-track-index="0" muted playsinline></video>'
             if (HERE / f"assets/avatar/{name}.mp4").exists() else f'<div class="ph">AVATAR {name}</div>')
    av_html.append(f'<div id="w{name}" class="{cls}">{inner}</div>')
    av_js.append(f"M.set('#w{name}',{{opacity:1}},{a});" + (f"M.set('#w{name}',{{opacity:0}},{b});" if b < D else ""))
    if name != "A7":
        av_js.append(f"M.fromTo('#w{name}',{{scale:1}},{{scale:1.07,duration:{b - a:.2f},ease:'none',immediateRender:false}},{a});")
    if a > 0:
        wipes.append(a - .24)
    if b < D:
        wipes.append(b - .24)

bg_js = ["M.set('.bgl',{opacity:0},0);M.set('#bg-w',{opacity:1},0);"] + [f"M.set('.bgl',{{opacity:0}},{t});M.set('#bg-{k}',{{opacity:1}},{t});" for t, k in sorted(BG)]
tpl = (KIT / "template.html").read_text(encoding="utf-8")
base_css = tpl[tpl.index("<style>") + 7:tpl.index("/* ---------- fond motion")]
band_css = tpl[tpl.index("/* ---------- volet diagonal ---------- */"):tpl.index("</style>")]
CSS = (HERE / "style.css").read_text(encoding="utf-8")
html = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>LLM, workflow, agent</title>
<script src="assets/gsap.min.js"></script>
<style>
{base_css}{band_css}
{CSS}
</style></head><body>
<div id="root" data-composition-id="agent-3-niveaux" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
<div class="bgl" id="bg-w"></div><div class="bgl" id="bg-blue"></div><div class="bgl" id="bg-dark"></div>
{chr(10).join(av_html)}
{chr(10).join(SC)}
<div id="wipe" data-layout-allow-overflow class="clip" data-start="0" data-duration="{D}" data-track-index="9"><div class="band b1"></div><div class="band b2"></div><div class="band b3"></div></div>
<audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="{D}" data-track-index="10" data-volume="1"></audio>
<audio id="fx" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="11" data-volume="1"></audio>
</div>
<script>
const M=gsap.timeline({{paused:true}});
const B=gsap.utils.toArray('.band');
gsap.set(B,{{yPercent:80,rotation:-12}});
function wipe(t){{
  M.fromTo(B[0],{{yPercent:80}},{{yPercent:-38,duration:.26,ease:'power2.in',immediateRender:false}},t);
  M.fromTo(B[1],{{yPercent:80}},{{yPercent:-38,duration:.26,ease:'power2.in',immediateRender:false}},t+.04);
  M.fromTo(B[2],{{yPercent:80}},{{yPercent:-38,duration:.24,ease:'power2.in',immediateRender:false}},t+.08);
  M.set([B[0],B[1]],{{yPercent:80}},t+.33);
  M.to(B[2],{{yPercent:80,duration:.34,ease:'power3.out'}},t+.34);
}}
{chr(10).join(bg_js)}
{chr(10).join(av_js)}
{chr(10).join(J)}
{''.join(f'wipe({t:.2f});' for t in sorted(wipes))}
M.to({{}},{{duration:.01}},{D - .01});
window.__timelines=window.__timelines||{{}};window.__timelines['agent-3-niveaux']=M;
</script></body></html>
"""
# ouverture (assets/intro.mp4) : toute la composition est décalée de O secondes
import subprocess
O = 0
if (HERE / "assets/intro.mp4").exists():
    O = round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(HERE / "assets/intro.mp4")], capture_output=True, text=True).stdout), 3)
    html = re.sub(r'data-start="([\d.]+)"( data-duration="[\d.]+" data-track-index="(?:0|1|10|11)")', lambda m: f'data-start="{float(m.group(1)) + O:.3f}"{m.group(2)}', html)
    html = html.replace(f'data-duration="{D}" data-width', f'data-duration="{D + O:.3f}" data-width')
    html = html.replace(f'data-start="0" data-duration="{D}" data-track-index="9"', f'data-start="0" data-duration="{D + O:.3f}" data-track-index="9"')
    intro = (f'<div id="wintro" style="position:absolute;inset:0;z-index:40"><video id="vintro" class="clip" src="assets/intro.mp4" data-start="0" data-duration="{O:.3f}" data-track-index="2" muted playsinline '
             f'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video></div>\n'
             f'<audio id="aintro" src="assets/intro.mp4" data-start="0" data-duration="{O:.3f}" data-track-index="12" data-volume="1"></audio>\n')
    html = html.replace('<div id="wipe"', intro + '<div id="wipe"')
    html = html.replace("const M=gsap.timeline({paused:true});", "const M=gsap.timeline();")
    html = html.replace("window.__timelines=window.__timelines||{};window.__timelines['agent-3-niveaux']=M;",
                        f"const R=gsap.timeline({{paused:true}});R.add(M,{O});R.set('#wintro',{{opacity:0}},{O});R.to({{}},{{duration:.01}},{D + O - .01:.3f});\n"
                        "window.__timelines=window.__timelines||{};window.__timelines['agent-3-niveaux']=R;")
    words = json.loads((HERE / "transcript_vo.json").read_text(encoding="utf-8"))
    for w in words:
        w["start"], w["end"] = round(w["start"] + O, 3), round(w["end"] + O, 3)
    (HERE / "transcript.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
else:
    O = 0
(HERE / "index.html").write_text(html, encoding="utf-8")
spans = sorted((float(a), float(d)) for a, d in re.findall(r'data-start="([\d.]+)" data-duration="([\d.]+)" data-track-index="1"', html))
(HERE / "times.json").write_text(json.dumps([round(a + d * .85, 2) for a, d in spans]), encoding="utf-8")
spans = [(a - O, d) for a, d in spans]   # contrôle des trous sur le temps de la voix
# trous : chaque instant doit avoir un plan ou l'avatar
cov = sorted([(a, a + d) for a, d in spans] + [(a, b) for _, a, b in AV])
end, holes = 0, []
for a, b in cov:
    if a > end + .05:
        holes.append((end, a))
    end = max(end, b)
print(len(spans), "plans, le plus long", round(max(d for _, d in spans), 2), "s,", len(CUES), "sons, trous :", holes)
