# -*- coding: utf-8 -*-
"""Soutenance Master 2 — Chalet Mobile — DESIGN PREMIUM (style « Canva »).
- En-têtes riches : numéro géant en filigrane + kicker de section + ligne de
  CONTEXTE sous chaque titre + décor géométrique.
- Cartes à ombres, listes à puces colorées, bandeaux dégradés.
- Transitions de diapo (fondu) + entrées en fondu séquencé.
- Captures insérées automatiquement (cadres réservés si absentes).
- Chatbot présenté fidèlement : proxy serveur → Groq / Llama 3.3.
Sans diapositives de diagrammes UML.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
try:
    from PIL import Image
except Exception:
    Image = None

BASE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(BASE, "www", "shared", "images", "logo.png")
SHOTS = os.path.join(BASE, "www", "shared", "images", "screenshots")

# ── Palette ──
# ── PALETTE LUXE : NOIR CHARBON + OR (accents chauds) ──
NAVY  = RGBColor(0x2A, 0x21, 0x14)   # brun foncé (en-têtes de tableaux, bandeaux)
NAVY2 = RGBColor(0x3A, 0x2E, 0x1A)
DEEP  = RGBColor(0x10, 0x0D, 0x0A)   # charbon profond
BLUE  = RGBColor(0xC9, 0x98, 0x2E)   # OR primaire
BLUE2 = RGBColor(0xAE, 0x83, 0x26)   # or foncé
SKY   = RGBColor(0xD9, 0xB6, 0x5C)   # or clair / sable
TEAL  = RGBColor(0xB0, 0x7A, 0x2E)   # cuivre / bronze
TEAL2 = RGBColor(0x8A, 0x5E, 0x24)   # bronze profond
GOLD  = RGBColor(0xE6, 0xB9, 0x48)   # or vif (accent principal)
GOLD2 = RGBColor(0xCF, 0x9F, 0x32)
RED   = RGBColor(0xC0, 0x49, 0x2E)   # rouge chaud (avertissement / ✗)
GREEN = RGBColor(0xA9, 0x85, 0x32)   # olive-or (variété)
LIGHT = RGBColor(0xF2, 0xEF, 0xE7)
PANEL = RGBColor(0x24, 0x1E, 0x14)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREY  = RGBColor(0x6B, 0x60, 0x4E)
DARK  = RGBColor(0x26, 0x20, 0x14)
PALE  = RGBColor(0xCB, 0xBB, 0x9E)   # crème secondaire (contexte en-tête)
FAINT = RGBColor(0x3A, 0x2E, 0x1A)   # numéro géant en filigrane (or sombre)

# ── THÈME SOMBRE PREMIUM (charbon + or) ──
BGTOP  = RGBColor(0x14, 0x11, 0x0E)   # fond haut (noir charbon)
BGBOT  = RGBColor(0x22, 0x1B, 0x12)   # fond bas (brun chaud)
GLASS  = RGBColor(0x24, 0x1E, 0x14)   # panneau "glass" doré
GLASS2 = RGBColor(0x2F, 0x27, 0x18)   # panneau clair
BORDER = RGBColor(0x4C, 0x40, 0x29)   # bordure chaude subtile
TXT    = RGBColor(0xF4, 0xEE, 0xDF)   # texte crème principal
TXT2   = RGBColor(0xCB, 0xBB, 0x9E)   # texte crème secondaire
OURS   = RGBColor(0x3E, 0x30, 0x12)   # surbrillance colonne "notre solution" (or sombre)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]
TOTAL = 21
BAND = Inches(1.95)
CT   = Inches(2.28)   # haut de la zone de contenu
CURNUM = 1            # numéro de la diapo courante (pour la barre de progression)

# ───────────────────────── helpers ─────────────────────────
def add_slide(): return prs.slides.add_slide(BLANK)

def solid(sp, color):
    sp.fill.solid(); sp.fill.fore_color.rgb = color; sp.line.fill.background()

def grad(sp, c1, c2, angle=90):
    sp.fill.gradient()
    gs = sp.fill.gradient_stops
    gs[0].color.rgb = c1; gs[0].position = 0.0
    gs[1].color.rgb = c2; gs[1].position = 1.0
    try: sp.fill.gradient_angle = angle
    except Exception: pass
    sp.line.fill.background()

def bg_grad(slide, c1, c2, angle=90):
    f = slide.background.fill; f.gradient()
    gs = f.gradient_stops
    gs[0].color.rgb = c1; gs[0].position = 0.0
    gs[1].color.rgb = c2; gs[1].position = 1.0
    try: f.gradient_angle = angle
    except Exception: pass

def rect(slide, x, y, w, h, color, rounded=False):
    shp = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sp = slide.shapes.add_shape(shp, x, y, w, h); solid(sp, color); return sp

def oval(slide, x, y, w, h, color):
    sp = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, w, h); solid(sp, color); return sp

def tbox(slide, x, y, w, h):
    tb = slide.shapes.add_textbox(x, y, w, h); tb.text_frame.word_wrap = True
    return tb, tb.text_frame

def run(p, text, size, color, bold=False, italic=False, font="Calibri", spacing=None):
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.color.rgb = color
    r.font.bold = bold; r.font.italic = italic; r.font.name = font
    return r

_SHDW = ('<a:effectLst %s><a:outerShdw blurRad="60000" dist="30000" dir="5400000" '
         'rotWithShape="0"><a:srgbClr val="0F2C4A"><a:alpha val="28000"/></a:srgbClr>'
         '</a:outerShdw></a:effectLst>') % nsdecls('a')
def shadow(sp):
    try: sp.spPr.append(parse_xml(_SHDW))
    except Exception: pass

def alpha_fill(sp, color, pct):
    """Remplissage semi-transparent (pct = opacité %)."""
    sp.fill.solid(); sp.fill.fore_color.rgb = color; sp.line.fill.background()
    a = int(pct * 1000)
    el = sp.fill.fore_color._xFill.find(qn('a:srgbClr'))
    if el is not None:
        el.append(parse_xml('<a:alpha %s val="%d"/>' % (nsdecls('a'), a)))

# ── transitions & animations ──
def add_transition(slide):
    sld = slide._element
    for t in sld.findall(qn('p:transition')): sld.remove(t)
    el = parse_xml('<p:transition %s spd="med"><p:fade/></p:transition>' % nsdecls('p'))
    tm = sld.find(qn('p:timing'))
    if tm is not None: tm.addprevious(el)
    else: sld.append(el)

def _effect(spid, delay, dur, base):
    """Entrée moderne « rise + fade » : fondu + légère montée."""
    a, b, c, d = base, base+1, base+2, base+3
    return (f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" '
            f'fill="hold" grpId="0" nodeType="afterEffect"><p:stCondLst><p:cond delay="{delay}"/>'
            f'</p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst>'
            f'<p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c}" dur="{dur}"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{d}" '
            f'dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'<p:attrNameLst><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0.055"/></p:val></p:tav>'
            f'<p:tav tm="100000"><p:val><p:fltVal val="0"/></p:val></p:tav></p:tavLst></p:anim>'
            f'</p:childTnLst></p:cTn></p:par>')

def _spin(spid, base, dur=20000):
    """Rotation continue (360°) en boucle infinie."""
    a, b = base, base+1
    return (f'<p:par><p:cTn id="{a}" presetClass="emph" repeatCount="indefinite" fill="hold" '
            f'nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:animRot by="21600000"><p:cBhvr><p:cTn id="{b}" dur="{dur}" '
            f'repeatCount="indefinite" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'</p:cBhvr></p:animRot></p:childTnLst></p:cTn></p:par>')

def _loop(spid, base, dur=2600):
    """Pulsation continue (emphasis grow/shrink), en boucle infinie."""
    a, b = base, base+1
    return (f'<p:par><p:cTn id="{a}" presetID="6" presetClass="emph" presetSubtype="0" '
            f'repeatCount="indefinite" autoRev="1" fill="hold" nodeType="afterEffect">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:animScale><p:cBhvr><p:cTn id="{b}" dur="{dur}" autoRev="1" '
            f'repeatCount="indefinite" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
            f'</p:cBhvr><p:by x="118000" y="118000"/></p:animScale></p:childTnLst></p:cTn></p:par>')

def add_anim(slide, dur=420):
    def nm(sp): return str(getattr(sp, 'name', ''))
    ent = [sp.shape_id for sp in slide.shapes
           if getattr(sp, 'top', None) is not None and sp.top >= Inches(1.9)
           and not nm(sp).startswith('deco')]
    pulses = [sp.shape_id for sp in slide.shapes if nm(sp).startswith('decoLoop')]
    spins  = [sp.shape_id for sp in slide.shapes if nm(sp).startswith('decoSpin')]
    if not ent and not pulses and not spins: return
    base = 10; effects = ""
    if ent:
        step = max(55, min(140, int(1400 / len(ent))))
        for i, spid in enumerate(ent):
            effects += _effect(spid, i*step, dur, base); base += 4
    seq = ('<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
           '<p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="0"/>'
           '</p:stCondLst><p:childTnLst>%s</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
           '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
           '</p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/>'
           '</p:tgtEl></p:cond></p:nextCondLst></p:seq>') % effects if ent else ""
    loop_pars = ""
    for i, spid in enumerate(pulses):
        loop_pars += _loop(spid, base, 2400 + i*500); base += 2
    for i, spid in enumerate(spins):
        loop_pars += _spin(spid, base, 22000 + i*4000); base += 2
    timing = ('<p:timing %s><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" '
              'nodeType="tmRoot"><p:childTnLst>%s%s</p:childTnLst></p:cTn></p:par></p:tnLst>'
              '</p:timing>') % (nsdecls('p'), seq, loop_pars)
    sld = slide._element
    for t in sld.findall(qn('p:timing')): sld.remove(t)
    sld.append(parse_xml(timing))

# ── en-tête riche (style Canva) ──
def hero(slide, num, kicker, title, context):
    global CURNUM; CURNUM = num
    bg_grad(slide, BGTOP, BGBOT, 120)
    # anneau décoratif qui tourne lentement (fond animé)
    spin = slide.shapes.add_shape(MSO_SHAPE.BLOCK_ARC, W-Inches(3.3), Inches(3.6), Inches(4.6), Inches(4.6))
    alpha_fill(spin, TEAL, 9); spin.name = "decoSpin"
    band = rect(slide, 0, 0, W, BAND, NAVY); grad(band, DEEP, NAVY2, 0)
    # décor : grand cercle + cercle turquoise translucide
    c1 = oval(slide, W-Inches(2.4), -Inches(1.2), Inches(3.6), Inches(3.6), NAVY2)
    grad(c1, NAVY2, TEAL, 35)
    c2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, W-Inches(3.6), Inches(0.6), Inches(1.5), Inches(1.5))
    alpha_fill(c2, SKY, 18)
    # numéro géant en filigrane
    nb, nf = tbox(slide, W-Inches(3.3), Inches(0.05), Inches(3.0), BAND)
    nf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pn = nf.paragraphs[0]; pn.alignment = PP_ALIGN.RIGHT
    run(pn, f"{num:02d}", 80, FAINT, bold=True)
    # logo
    tx = Inches(0.55)
    if os.path.exists(LOGO):
        slide.shapes.add_picture(LOGO, Inches(0.4), Inches(0.42), height=Inches(1.05))
        tx = Inches(1.7)
    # kicker
    kb, kf = tbox(slide, tx, Inches(0.28), Inches(9.0), Inches(0.4))
    run(kf.paragraphs[0], kicker.upper(), 13, GOLD, bold=True)
    # titre
    ttb, ttf = tbox(slide, tx, Inches(0.6), Inches(9.2), Inches(0.85))
    run(ttf.paragraphs[0], title, 27, WHITE, bold=True)
    # contexte (sous-titre informatif)
    cb, cf = tbox(slide, tx, Inches(1.42), Inches(9.6), Inches(0.5))
    pc = cf.paragraphs[0]
    run(pc, "▸ ", 13, GOLD, bold=True)
    run(pc, context, 13.5, PALE, italic=True)
    # filet doré
    rect(slide, 0, BAND, W, Inches(0.06), GOLD)
    # décor d'ambiance animé dans la zone de contenu (cercles qui "respirent")
    d1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, -Inches(1.8), Inches(4.9), Inches(3.8), Inches(3.8))
    alpha_fill(d1, GOLD, 12); d1.name = "decoLoopA"
    d2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, W-Inches(2.2), Inches(5.2), Inches(3.4), Inches(3.4))
    alpha_fill(d2, TEAL, 11); d2.name = "decoLoopB"
    # pagination
    pb, pf = tbox(slide, Inches(11.9), Inches(0.12), Inches(1.3), Inches(0.35))
    pp = pf.paragraphs[0]; pp.alignment = PP_ALIGN.RIGHT
    run(pp, f"{num} / {TOTAL}", 11, PALE)

def chips(slide, words):
    rect(slide, 0, Inches(6.98), W, Inches(0.52), DEEP)
    # barre de progression : portion dorée = position dans le diaporama
    rect(slide, 0, Inches(6.96), W, Inches(0.05), GLASS2)
    frac = max(0.04, CURNUM / TOTAL)
    pbar = rect(slide, 0, Inches(6.96), Emu(int(W * frac)), Inches(0.05), GOLD)
    grad(pbar, GOLD2, GOLD, 0)
    cb, cf = tbox(slide, Inches(0.55), Inches(7.02), Inches(12.3), Inches(0.48))
    cf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = cf.paragraphs[0]
    run(p, "🔑  ", 12, GOLD)
    run(p, words, 12, PALE, italic=True, bold=True)

def blist(slide, items, x=Inches(0.7), y=CT, w=Inches(12), size=17, gap=9, disc=GOLD,
          tcol=TXT, t2col=TXT2):
    tb, tf = tbox(slide, x, y, w, Inches(4.5)); first = True
    for it in items:
        text, lvl, bold = (list(it) + [0, False])[:3] if isinstance(it, tuple) else (it, 0, False)
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.level = lvl; p.space_after = Pt(gap)
        if lvl == 0:
            run(p, "●  ", size-2, disc, bold=True); run(p, text, size, tcol, bold=bold)
        elif lvl == 1:
            run(p, "—  ", size-3, disc); run(p, text, size-2, t2col, bold=bold)
        else:
            run(p, "·  ", size-3, disc); run(p, text, size-3, t2col)
    return tf

def section_card(slide, x, y, w, h, head, headcol, items, isz=14, igap=6):
    body = rect(slide, x, y, w, h, GLASS, rounded=True); shadow(body)
    bar = rect(slide, x, y, w, Inches(0.52), headcol, rounded=True)
    grad(bar, headcol, _darken(headcol), 0)
    hb, hf = tbox(slide, x+Inches(0.18), y+Inches(0.02), w-Inches(0.3), Inches(0.48))
    hf.vertical_anchor = MSO_ANCHOR.MIDDLE
    run(hf.paragraphs[0], head, 15, WHITE, bold=True)
    bd = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    bd.fill.background(); bd.line.color.rgb = BORDER; bd.line.width = Pt(1.25)
    blist(slide, items, x=x+Inches(0.22), y=y+Inches(0.72), w=w-Inches(0.44),
          size=isz, gap=igap, disc=_light(headcol))

def _darken(c):
    return RGBColor(max(0,c[0]-30), max(0,c[1]-30), max(0,c[2]-30))

def _light(c):
    return RGBColor(min(255,c[0]+70), min(255,c[1]+70), min(255,c[2]+70))

# ── diagrammes ──
def rbox(slide, x, y, w, h, text, fillc, sub=None, sz=14, subsz=11):
    sp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    grad(sp, fillc, _darken(fillc), 90); shadow(sp)
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    run(p, text, sz, WHITE, bold=True)
    if sub:
        p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
        run(p2, sub, subsz, RGBColor(0xE6,0xEE,0xF6))
    return sp

def conn(slide, x1, y1, x2, y2, color=GREY, wt=2.25):
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = color; cn.line.width = Pt(wt)
    try: cn.line.end_arrowhead = True
    except Exception: pass
    return cn

def find_shot(name):
    for ext in (".png", ".jpg", ".jpeg", ".PNG", ".JPG"):
        p = os.path.join(SHOTS, name + ext)
        if os.path.exists(p): return p
    return None

def place_shot(slide, name, x, y, w, h, caption):
    path = find_shot(name)
    frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    frame.fill.solid(); frame.fill.fore_color.rgb = WHITE
    frame.line.color.rgb = BLUE; frame.line.width = Pt(1.5)
    frame.shadow.inherit = False; shadow(frame)
    if path and Image:
        try:
            iw, ih = Image.open(path).size
            box_r = w/h; img_r = iw/ih; pad = Inches(0.07)
            if img_r > box_r: nw = w-2*pad; nh = int(nw/img_r)
            else: nh = h-2*pad; nw = int(nh*img_r)
            slide.shapes.add_picture(path, x+(w-nw)//2, y+(h-nh)//2, width=nw, height=nh)
        except Exception: path = None
    elif path:
        slide.shapes.add_picture(path, x+Inches(0.07), y+Inches(0.07), width=w-Inches(0.14), height=h-Inches(0.14))
    if not path:
        tf = frame.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
        run(p, "🖼", 24, SKY)
        p2 = tf.add_paragraph(); p2.alignment=PP_ALIGN.CENTER
        run(p2, "capture à insérer", 12, GREY, bold=True)
        p3 = tf.add_paragraph(); p3.alignment=PP_ALIGN.CENTER
        run(p3, f"screenshots/{name}.png", 10, BLUE, italic=True)
    cb, cf = tbox(slide, x, y+h+Inches(0.04), w, Inches(0.35))
    cp = cf.paragraphs[0]; cp.alignment=PP_ALIGN.CENTER
    run(cp, caption, 12, TXT, bold=True)


# ════════════════ 1 — TITRE ════════════════
s = add_slide()
bgsp = rect(s, 0, 0, W, H, NAVY); grad(bgsp, DEEP, NAVY2, 45)
c = oval(s, Inches(9.3), -Inches(2.2), Inches(6.5), Inches(6.5), NAVY2); grad(c, NAVY2, TEAL, 35)
c2 = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.4), Inches(2.6), Inches(2.2), Inches(2.2))
alpha_fill(c2, SKY, 15)
rect(s, Inches(0.9), Inches(4.5), Inches(2.4), Inches(0.08), GOLD)
if os.path.exists(LOGO):
    s.shapes.add_picture(LOGO, Inches(10.6), Inches(0.55), height=Inches(1.7))
kb, kf = tbox(s, Inches(0.9), Inches(0.7), Inches(9.5), Inches(0.5))
run(kf.paragraphs[0], "MÉMOIRE DE FIN D'ÉTUDES — MASTER 2 INFORMATIQUE (GÉNIE LOGICIEL)", 14, GOLD, bold=True)
tb, tf = tbox(s, Inches(0.9), Inches(1.85), Inches(11.4), Inches(2.6))
run(tf.paragraphs[0], "CHALET MOBILE", 56, WHITE, bold=True)
p2 = tf.add_paragraph(); p2.space_before = Pt(8)
run(p2, "Plateforme web de vente et de gestion de chalets préfabriqués", 23, RGBColor(0xEC,0xF2,0xF8), bold=True)
p3 = tf.add_paragraph(); p3.space_before = Pt(4)
run(p3, "CRM intégré · Contrôle d'accès par rôles · Assistant IA conversationnel", 17, PALE)
tb, tf = tbox(s, Inches(0.9), Inches(4.75), Inches(11.5), Inches(2.4))
for label, val in [("Présenté par", "[Votre Nom]"),
                   ("Encadré par", "[Nom de l'encadreur]"),
                   ("Membres du jury", "[Président] · [Examinateur]"),
                   ("Année universitaire", "2025 – 2026")]:
    p = tf.add_paragraph(); p.space_after = Pt(6)
    run(p, f"{label} :  ", 16, RGBColor(0x9F,0xB3,0xC8), bold=True); run(p, val, 16, WHITE)

# ════════════════ 2 — PLAN ════════════════
s = add_slide()
hero(s, 2, "Sommaire", "Plan de la présentation",
     "Le déroulé en 12 étapes, du cadrage du projet jusqu'au bilan critique et aux perspectives.")
plan = [
    ("01", "Introduction — la genèse de l'idée", BLUE),
    ("02", "Contexte & marché", BLUE2),
    ("03", "Problématique", SKY),
    ("04", "Objectifs", TEAL),
    ("05", "Étude de l'existant", TEAL2),
    ("06", "Solution proposée", GREEN),
    ("07", "Architecture (communication & couches)", BLUE),
    ("08", "Flux Chatbot IA → devis automatique", BLUE2),
    ("09", "Technologies & base de données", SKY),
    ("10", "Rôles & sécurité (RBAC, JWT)", TEAL),
    ("11", "Fonctionnalités & démonstration", TEAL2),
    ("12", "Résultats · Limites · Perspectives", GREEN),
]
xs = [Inches(0.7), Inches(6.85)]; y0 = CT
for i, (nn, txt, col) in enumerate(plan):
    col_i = i % 2; row = i // 2
    x = xs[col_i]; y = y0 + Inches(0.72) * row
    badge = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(0.55), Inches(0.55))
    grad(badge, col, _darken(col), 45)
    bf = badge.text_frame; bf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp = bf.paragraphs[0]; bp.alignment = PP_ALIGN.CENTER
    run(bp, nn, 14, WHITE, bold=True)
    tb, tf = tbox(s, x+Inches(0.7), y, Inches(5.3), Inches(0.55))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    run(tf.paragraphs[0], txt, 15, TXT, bold=True)
chips(s, "fil conducteur · focus architecture · communication FE/BE/BD · chatbot → devis")

# ════════════════ 3 — INTRODUCTION / GENÈSE ════════════════
s = add_slide()
hero(s, 3, "Point de départ", "Introduction — la genèse de l'idée",
     "Comment un constat de terrain s'est transformé en concept de plateforme unifiée.")
section_card(s, Inches(0.7), CT, Inches(3.8), Inches(4.3), "① LE CONSTAT", RED, [
    ("Acheter un chalet = parcours lent et opaque.", 0, True),
    ("Déplacements multiples, devis papier.", 1),
    ("Échanges téléphoniques dispersés.", 1),
    ("Aucun suivi clair pour le client.", 1),
])
section_card(s, Inches(4.75), CT, Inches(3.8), Inches(4.3), "② LE PROBLÈME ENTREPRISE", GOLD2, [
    ("Prospects perdus faute de réactivité.", 0, True),
    ("Dossiers gérés sur cahiers / Excel.", 1),
    ("Pas de vision du pipeline commercial.", 1),
    ("Chiffre d'affaires non piloté.", 1),
])
section_card(s, Inches(8.8), CT, Inches(3.85), Inches(4.3), "③ LE DÉCLIC", GREEN, [
    ("Digitaliser TOUT le parcours.", 0, True),
    ("Le client configure et chiffre en ligne.", 1),
    ("L'entreprise pilote depuis un seul outil.", 1),
    ("Une IA disponible 24h/24.", 1),
])
chips(s, "constat de terrain · digitalisation · vitrine + CRM unifiés · assistance IA 24/7")

# ════════════════ 4 — CONTEXTE ════════════════
s = add_slide()
hero(s, 4, "Le marché & le besoin", "Contexte",
     "Un secteur en croissance, un produit sur-mesure, un cycle de vente long et exigeant.")
blist(s, [
    ("Marché en croissance des chalets préfabriqués mobiles et fixes en Algérie.", 0, True),
    ("Trois usages : habitation · location de vacances · bureaux modulaires.", 1),
    ("Un produit à cycle de vente long et personnalisé :", 0, True),
    ("devis → visite → fabrication (plusieurs semaines) → livraison → paiement échelonné.", 1),
    ("Une entreprise du secteur doit séduire un large public ET suivre chaque vente.", 0, True),
    ("Contexte algérien : 58 wilayas · clientèle francophone · montants en Dinars (DA).", 0, True),
], gap=11)
chips(s, "chalets préfabriqués · cycle de vente long · sur-mesure · 58 wilayas · DA")

# ════════════════ 5 — PROBLÉMATIQUE ════════════════
s = add_slide()
hero(s, 5, "La question centrale", "Problématique",
     "Cinq défis à résoudre pour digitaliser tout le parcours sur une seule plateforme.")
q = rect(s, Inches(0.7), CT, Inches(11.95), Inches(1.0), GLASS, rounded=True)
q.line.color.rgb = GOLD; q.line.width = Pt(1.25); shadow(q)
qf = q.text_frame; qf.word_wrap=True; qf.vertical_anchor=MSO_ANCHOR.MIDDLE
qf.margin_left=Pt(16); qf.margin_right=Pt(16)
run(qf.paragraphs[0],
    "« Comment digitaliser l'INTÉGRALITÉ du parcours — du visiteur anonyme jusqu'au "
    "client dont on suit la construction et les versements — sur une plateforme unique ? »",
    18, TXT, bold=True, italic=True)
defis = [
    ("1", "Unification", "Vitrine publique + back-office CRM sur une seule application.", BLUE),
    ("2", "Sécurité & accès", "Chaque acteur n'accède qu'à ce qui le concerne.", TEAL),
    ("3", "Estimation", "Chiffrage fiable et instantané d'un produit sur-mesure.", BLUE2),
    ("4", "Disponibilité", "Assistance immédiate au prospect, 24h/24.", GOLD2),
    ("5", "Cohérence", "Une seule source de vérité, du catalogue aux paiements.", GREEN),
]
y = Inches(3.6)
for nn, t, d, col in defis:
    badge = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.75), y, Inches(0.5), Inches(0.5))
    grad(badge, col, _darken(col), 45)
    bf = badge.text_frame; bf.vertical_anchor=MSO_ANCHOR.MIDDLE
    bp = bf.paragraphs[0]; bp.alignment=PP_ALIGN.CENTER; run(bp, nn, 16, WHITE, bold=True)
    tb, tf = tbox(s, Inches(1.45), y-Inches(0.03), Inches(11.2), Inches(0.55))
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    run(p, t + " — ", 15, _light(col), bold=True); run(p, d, 14, TXT)
    y += Inches(0.62)
chips(s, "unification · contrôle d'accès · chiffrage temps réel · disponibilité 24/7 · source unique")

# ════════════════ 6 — OBJECTIFS ════════════════
s = add_slide()
hero(s, 6, "Ce que nous voulions bâtir", "Objectifs",
     "Un objectif général décliné en six objectifs spécifiques, concrets et mesurables.")
g = rect(s, Inches(0.7), CT, Inches(11.95), Inches(0.62), BLUE, rounded=True)
grad(g, BLUE, BLUE2, 0)
gf = g.text_frame; gf.vertical_anchor=MSO_ANCHOR.MIDDLE; gf.margin_left=Pt(14)
run(gf.paragraphs[0], "OBJECTIF GÉNÉRAL : une application web full-stack unifiée de vente et de gestion des chalets.", 15, WHITE, bold=True)
objs = [
    ("Vitrine + catalogue dynamique", "géré en base de données", BLUE),
    ("Simulateur de devis", "prix recalculé en temps réel", TEAL),
    ("CRM / pipeline complet", "devis → visite → construction → paiement", BLUE2),
    ("Contrôle d'accès (RBAC)", "visiteur / client / agent / admin", GOLD2),
    ("Assistant IA", "oriente et génère un devis", GREEN),
    ("Architecture en couches", "maintenable, testable, sécurisée", TEAL2),
]
xs = [Inches(0.7), Inches(4.85), Inches(9.0)]; ys = [Inches(3.15), Inches(5.05)]; i=0
for ry in ys:
    for rx in xs:
        t, d, col = objs[i]; i+=1
        card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, rx, ry, Inches(3.7), Inches(1.7))
        solid(card, GLASS); card.line.color.rgb = BORDER; card.line.width=Pt(1); shadow(card)
        tag = rect(s, rx, ry, Inches(0.16), Inches(1.7), col)
        cf = card.text_frame; cf.word_wrap=True; cf.vertical_anchor=MSO_ANCHOR.MIDDLE
        cf.margin_left=Pt(18); cf.margin_right=Pt(10)
        run(cf.paragraphs[0], t, 16, TXT, bold=True)
        p2 = cf.add_paragraph(); p2.space_before=Pt(4); run(p2, d, 12.5, TXT2)
chips(s, "full-stack · simulateur · CRM · RBAC · IA · architecture en couches")

# ════════════════ 7 — ÉTUDE DE L'EXISTANT ════════════════
s = add_slide()
hero(s, 7, "Pourquoi une nouvelle solution", "Étude de l'existant",
     "Aucune solution du marché ne couvre les quatre besoins métier à la fois.")
rows = [
    ["Critère", "Site vitrine", "E-commerce", "CRM générique", "Notre solution"],
    ["Catalogue dynamique", "✔", "✔", "✗", "✔"],
    ["Devis sur-mesure temps réel", "✗", "≈", "✗", "✔"],
    ["Suivi construction & paiement", "✗", "✗", "≈", "✔"],
    ["Spécialisation métier (chalet)", "✗", "✗", "✗", "✔"],
    ["Assistant IA ancré catalogue", "✗", "✗", "✗", "✔"],
    ["Coût / complexité", "Faible", "Moyen", "Élevé", "Maîtrisé"],
]
cols, rws = 5, len(rows)
gt = s.shapes.add_table(rws, cols, Inches(0.6), CT, Inches(12.1), Inches(4.4)).table
gt.columns[0].width = Inches(4.3)
for cI in range(1, cols): gt.columns[cI].width = Inches((12.1-4.3)/4)
for r in range(rws):
    for cI in range(cols):
        cell = gt.cell(r, cI); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
        cell.margin_top=Pt(2); cell.margin_bottom=Pt(2); cell.margin_left=Pt(6)
        para = cell.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.LEFT if cI==0 else PP_ALIGN.CENTER
        val = rows[r][cI]
        if r == 0:
            run(para, val, 13, WHITE, bold=True); cell.fill.solid(); cell.fill.fore_color.rgb = NAVY2
        else:
            ours = (cI==cols-1)
            color = _light(TEAL) if val=="✔" else (RGBColor(0xE7,0x6A,0x5B) if val=="✗" else TXT2)
            run(para, val, 12, (_light(TEAL) if ours and val=="✔" else (color if cI>0 else TXT)), bold=(cI==0 or ours))
            cell.fill.solid(); cell.fill.fore_color.rgb = OURS if ours else (GLASS if r%2 else GLASS2)
chips(s, "comparatif · produit sur-mesure à cycle long · niche métier non couverte")

# ════════════════ 8 — SOLUTION ════════════════
s = add_slide()
hero(s, 8, "Notre réponse", "Solution proposée",
     "Une plateforme unique à deux faces : vitrine publique et CRM interne.")
section_card(s, Inches(0.7), CT, Inches(5.85), Inches(2.55), "FRONT-OFFICE (public)", BLUE, [
    ("Vitrine & catalogue dynamique", 0, True),
    ("Simulateur de devis temps réel", 0, True),
    ("Chatbot IA « Nour »", 0, True),
    ("Espace de suivi client", 0, True),
], isz=14, igap=7)
section_card(s, Inches(6.8), CT, Inches(5.85), Inches(2.55), "BACK-OFFICE (interne, CRM)", TEAL, [
    ("Pipeline des devis", 0, True),
    ("Visites & suivi de construction", 0, True),
    ("Factures & versements", 0, True),
    ("Administration & statistiques", 0, True),
], isz=14, igap=7)
blist(s, [
    ("Une plateforme unique servie par un seul serveur Flask (API REST + pages).", 0, True),
    ("Quatre rôles aux droits cumulatifs ; agents soumis à approbation.", 0, True),
    ("Données 100 % en base : MySQL est la source unique de vérité.", 0, True),
    ("Un assistant IA qui conseille ET transforme une conversation en devis enregistré.", 0, True),
], y=Inches(5.05), size=14, gap=5)
chips(s, "plateforme unifiée · front-office / back-office · origine unique · IA → devis")

# ════════════════ 9 — ARCHITECTURE COMMUNICATION ════════════════
s = add_slide()
hero(s, 9, "Vue d'ensemble", "Architecture — Frontend ↔ Backend ↔ Base de données",
     "Comment le navigateur, le serveur et la base dialoguent — et où s'insère l'IA.")
rbox(s, Inches(0.6), Inches(2.6), Inches(3.0), Inches(1.7), "FRONTEND", BLUE,
     sub="Navigateur\nHTML · CSS · JS\nServices → api.js")
rbox(s, Inches(5.0), Inches(2.6), Inches(3.3), Inches(1.7), "BACKEND", NAVY,
     sub="Serveur Flask\nRoutes (Blueprints)\n+ Modèles (ORM)")
rbox(s, Inches(9.7), Inches(2.6), Inches(3.0), Inches(1.7), "BASE DE DONNÉES", TEAL,
     sub="MySQL\nchalet_mobile_db\n7 tables")
rbox(s, Inches(5.0), Inches(5.15), Inches(3.3), Inches(1.2), "ASSISTANT IA", GOLD2,
     sub="Proxy → Groq / Llama 3.3")
conn(s, Inches(3.6), Inches(3.15), Inches(5.0), Inches(3.15), BLUE2)
conn(s, Inches(5.0), Inches(3.75), Inches(3.6), Inches(3.75), GREY)
conn(s, Inches(8.3), Inches(3.15), Inches(9.7), Inches(3.15), TEAL)
conn(s, Inches(9.7), Inches(3.75), Inches(8.3), Inches(3.75), GREY)
conn(s, Inches(6.65), Inches(4.3), Inches(6.65), Inches(5.15), GOLD2)
for tx, ty, txt, col in [(3.45,2.62,"requête + JWT",BLUE2),(3.6,3.78,"réponse JSON",GREY),
                          (8.25,2.62,"requête SQL",TEAL),(8.35,3.78,"objets/lignes",GREY),
                          (6.75,4.5,"prompt = catalogue réel",GOLD2)]:
    tb, tf = tbox(s, Inches(tx), Inches(ty), Inches(1.7), Inches(0.35))
    run(tf.paragraphs[0], txt, 10, col, italic=True)
blist(s, [
    ("Origine unique : Flask sert l'API ET les pages → pas de CORS, déploiement simple.", 0, True),
    ("Authentification par jeton JWT ; la clé de l'IA reste sur le serveur (proxy).", 0, True),
], y=Inches(6.4), size=13, gap=3)
chips(s, "client-serveur · origine unique · HTTP/JSON · JWT · ORM · proxy IA")

# ════════════════ 10 — ARCHITECTURE EN COUCHES ════════════════
s = add_slide()
hero(s, 10, "Conception logicielle", "Architecture en couches",
     "Du clic de l'utilisateur jusqu'à la base : chaque couche a une responsabilité unique.")
layers = [
    ("Pages HTML  (features/*.html)", "Présentation", BLUE),
    ("Services JS  (authService, quoteService…)", "Service (client)", BLUE2),
    ("api.js  —  point d'accès réseau UNIQUE (JWT, JSON, erreurs)", "Passerelle réseau", NAVY),
    ("Routes Flask (Blueprints)  —  @role_required", "API + autorisation", TEAL),
    ("Modèles SQLAlchemy  (ORM)", "Métier / données", TEAL2),
    ("Base de données MySQL", "Persistance (source de vérité)", DARK),
]
y = CT; hh = Inches(0.6); x = Inches(0.7); w = Inches(8.7)
for i, (txt, tag, col) in enumerate(layers):
    sp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, hh)
    grad(sp, col, _darken(col), 0); shadow(sp)
    tf = sp.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; tf.margin_left=Pt(12)
    run(tf.paragraphs[0], txt, 12.5, WHITE, bold=True)
    tb, t2 = tbox(s, Inches(9.6), y, Inches(3.1), hh); t2.vertical_anchor=MSO_ANCHOR.MIDDLE
    run(t2.paragraphs[0], tag, 12, TXT2, italic=True)
    if i < len(layers)-1: conn(s, x+w/2, y+hh, x+w/2, y+hh+Inches(0.1), SKY, 2)
    y += hh + Inches(0.12)
rg = rect(s, Inches(0.7), Inches(6.25), Inches(11.95), Inches(0.55), GLASS, rounded=True)
rg.line.color.rgb = GOLD; rg.line.width = Pt(1)
tb, tf = tbox(s, Inches(0.9), Inches(6.28), Inches(11.6), Inches(0.5)); tf.vertical_anchor=MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
run(p, "Règle d'or : ", 13, GOLD, bold=True)
run(p, "une page n'appelle jamais fetch() directement → service → api.js. "
       "Bénéfices : maintenabilité · testabilité · cohérence · évolutivité.", 13, TXT)
chips(s, "séparation des responsabilités · point réseau unique · Blueprints · ORM")

# ════════════════ 11 — FLUX CHATBOT → DEVIS ════════════════
s = add_slide()
hero(s, 11, "Scénario phare", "Flux : Chatbot IA → création automatique de devis",
     "Quand une simple conversation se transforme automatiquement en devis enregistré en base.")
steps = [
    ("1", "CLIENT", "« Je veux un devis : chalet 60 m², 2 chambres, climatisation »", BLUE),
    ("2", "CHATBOT « NOUR »", "Proxy serveur → Groq / Llama ; prompt = catalogue RÉEL en base", GOLD2),
    ("3", "EXTRACTION DES BESOINS", "Modèle, surface et options détectés dans la conversation", BLUE2),
    ("4", "BACKEND  POST /api/quotes/submit", "Création du devis : calcul du prix, snapshot JSON des options", NAVY),
    ("5", "BASE  quote_requests", "Devis enregistré avec le statut « Nouveau »", TEAL),
    ("6", "AGENT", "Le devis apparaît dans le pipeline du back-office → prise en charge", TEAL2),
]
y = CT
for nn, role, desc, col in steps:
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.75), y, Inches(0.6), Inches(0.6))
    grad(circ, col, _darken(col), 45)
    cf = circ.text_frame; cf.vertical_anchor=MSO_ANCHOR.MIDDLE
    cp = cf.paragraphs[0]; cp.alignment=PP_ALIGN.CENTER; run(cp, nn, 17, WHITE, bold=True)
    box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.6), y-Inches(0.02), Inches(11.05), Inches(0.66))
    solid(box, GLASS if nn!="5" else OURS); box.line.color.rgb = col; box.line.width=Pt(1.5); shadow(box)
    tf = box.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; tf.margin_left=Pt(12)
    p = tf.paragraphs[0]
    run(p, role + "  —  ", 13, _light(col), bold=True); run(p, desc, 12.5, TXT)
    if nn != "6": conn(s, Inches(1.05), y+Inches(0.6), Inches(1.05), y+Inches(0.74), GREY, 1.75)
    y += Inches(0.74)
chips(s, "IA conversationnelle · extraction d'intention · POST /quotes/submit · devis automatique")

# ════════════════ 12 — TECHNOLOGIES ════════════════
s = add_slide()
hero(s, 12, "La pile technique", "Technologies utilisées",
     "Des choix robustes et justifiés, du backend Python au frontend sans framework.")
tech = [
    ["Couche", "Technologie", "Rôle"],
    ["Backend / API", "Python Flask 3.0", "Micro-framework REST + serveur statique"],
    ["ORM", "Flask-SQLAlchemy", "Dialogue avec MySQL sans SQL manuel"],
    ["Authentification", "Flask-JWT-Extended", "Jetons JWT signés (rôle embarqué)"],
    ["Base de données", "MySQL / MariaDB", "Persistance relationnelle (PyMySQL)"],
    ["Sécurité mots de passe", "Werkzeug (scrypt)", "Hachage salé, jamais en clair"],
    ["Assistant IA", "Proxy → Groq (Llama 3.3 70B)", "Chatbot ancré sur le catalogue réel"],
    ["Frontend", "JavaScript vanilla, HTML5, CSS3", "Sans framework, sans build"],
]
rws, cols = len(tech), 3
gt = s.shapes.add_table(rws, cols, Inches(0.6), CT, Inches(12.1), Inches(4.5)).table
gt.columns[0].width = Inches(3.0); gt.columns[1].width = Inches(3.8); gt.columns[2].width = Inches(5.3)
for r in range(rws):
    for cI in range(cols):
        cell = gt.cell(r, cI); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
        cell.margin_top=Pt(2); cell.margin_bottom=Pt(2); cell.margin_left=Pt(8)
        if r==0:
            run(cell.text_frame.paragraphs[0], tech[r][cI], 13, WHITE, bold=True)
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY2
        else:
            run(cell.text_frame.paragraphs[0], tech[r][cI], 12.5, (GOLD if cI==1 else TXT), bold=(cI==1))
            cell.fill.solid(); cell.fill.fore_color.rgb = GLASS if r%2 else GLASS2
chips(s, "Flask · SQLAlchemy · JWT · MySQL · scrypt · Groq/Llama · vanilla JS")

# ════════════════ 13 — BASE DE DONNÉES ════════════════
s = add_slide()
hero(s, 13, "Modèle de données", "Base de données — chalet_mobile_db",
     "Sept tables, une entité centrale qui porte tout le cycle de vie d'une affaire.")
blist(s, [
    ("users  —  identité : rôle, statut de compte, mot de passe haché.", 0, True),
    ("quote_requests  —  ENTITÉ CENTRALE : demande, pipeline, visite,", 0, True),
    ("construction (%), facture, versements (JSON), affectation agent.", 2),
    ("contact_messages  —  formulaire de contact public.", 0, True),
    ("internal_messages  —  messagerie interne (émetteur ↔ destinataire).", 0, True),
    ("catalog_models  —  catalogue des modèles de chalets.", 0, True),
    ("catalog_options  —  24 options/équipements du simulateur.", 0, True),
    ("testimonials  —  avis affichés en page d'accueil.", 0, True),
], y=CT, gap=6, size=16)
box = rect(s, Inches(0.7), Inches(6.05), Inches(11.95), Inches(0.78), GLASS, rounded=True)
box.line.color.rgb = GOLD; box.line.width = Pt(1.25); shadow(box)
tb, tf = tbox(s, Inches(0.9), Inches(6.08), Inches(11.6), Inches(0.72)); tf.vertical_anchor=MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
run(p, "Principe directeur : ", 14, GOLD, bold=True)
run(p, "MySQL est la source unique de vérité. L'application ne détruit jamais les tables ; "
       "l'amorçage des données est idempotent.", 14, TXT)
chips(s, "7 tables · entité pivot QuoteRequest · JSON (options, versements) · seed idempotent")

# ════════════════ 14 — RBAC ════════════════
s = add_slide()
hero(s, 14, "Contrôle d'accès", "Rôles utilisateurs (RBAC)",
     "Quatre rôles aux droits cumulatifs ; les agents soumis à approbation par un admin.")
mat = [
    ["Capacité", "Visiteur", "Client", "Agent", "Admin"],
    ["Catalogue · simulateur · devis · chatbot", "✔", "✔", "✔", "✔"],
    ["Authentification (JWT)", "—", "✔", "✔ *", "✔"],
    ["Suivi demandes · demande de visite", "—", "✔", "✔", "✔"],
    ["Messagerie interne", "—", "✔", "✔", "✔"],
    ["Pipeline · construction · facture · versement", "—", "—", "✔", "✔"],
    ["Traiter le formulaire de contact", "—", "—", "✔", "✔"],
    ["Approuver agents · gérer utilisateurs", "—", "—", "—", "✔"],
    ["Catalogue · affecter · supprimer · dashboard", "—", "—", "—", "✔"],
]
rws, cols = len(mat), 5
gt = s.shapes.add_table(rws, cols, Inches(0.5), CT, Inches(12.3), Inches(4.0)).table
gt.columns[0].width = Inches(5.5)
for cI in range(1,5): gt.columns[cI].width = Inches((12.3-5.5)/4)
for r in range(rws):
    for cI in range(cols):
        cell = gt.cell(r,cI); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
        cell.margin_top=Pt(1); cell.margin_bottom=Pt(1); cell.margin_left=Pt(6)
        para = cell.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.LEFT if cI==0 else PP_ALIGN.CENTER
        val = mat[r][cI]
        if r==0:
            run(para, val, 12, WHITE, bold=True); cell.fill.solid(); cell.fill.fore_color.rgb = NAVY2
        else:
            col = _light(TEAL) if val.startswith("✔") else RGBColor(0x6E,0x82,0x99)
            run(para, val, 11.5, (TXT if cI==0 else col), bold=(cI==0 or val.startswith("✔")))
            cell.fill.solid(); cell.fill.fore_color.rgb = GLASS if r%2 else GLASS2
tb, tf = tbox(s, Inches(0.5), Inches(6.4), Inches(12.3), Inches(0.5))
run(tf.paragraphs[0], "* Un agent ne peut se connecter qu'APRÈS approbation par un administrateur (statut « pending »).",
    13, GOLD2, bold=True)
chips(s, "RBAC · droits cumulatifs · workflow d'approbation des agents")

# ════════════════ 15 — SÉCURITÉ ════════════════
s = add_slide()
hero(s, 15, "Protection & confiance", "Sécurité",
     "La décision d'accès appartient au serveur : on ne fait jamais confiance au client.")
blist(s, [
    ("Authentification JWT : à la connexion, le serveur émet un jeton signé contenant le rôle.", 0, True),
    ("Autorisation côté serveur (faisant autorité) : @role_required lit le rôle dans le jeton", 0, True),
    ("et renvoie 403 si non autorisé → le rôle ne peut pas être falsifié.", 2),
    ("Double barrière : garde-fous frontend = ergonomie ; la décision réelle est côté serveur.", 0, True),
    ("Mots de passe hachés avec scrypt (salé, lent, résistant à la force brute).", 0, True),
    ("Clé de l'API IA confinée au serveur (proxy) — jamais exposée au navigateur.", 0, True),
], y=CT, gap=11, size=16)
chips(s, "JWT signé · rôle dans le token · @role_required · 403 · scrypt · proxy")

# ════════════════ 16 — FONCTIONNALITÉS ════════════════
s = add_slide()
hero(s, 16, "Ce que fait la plateforme", "Fonctionnalités principales",
     "Six familles de fonctionnalités couvrant tout le parcours commercial.")
cards = [
    ("🏠", "Catalogue dynamique", "Modèles, options & avis gérés en base", BLUE),
    ("🧮", "Simulateur de devis", "Prix recalculé en temps réel (DA)", TEAL),
    ("🤖", "Assistant IA « Nour »", "Conseille et génère un devis", GOLD2),
    ("📊", "CRM / pipeline", "Nouveau → … → Livré → Payé", NAVY),
    ("📍", "Suivi client", "Statut, visite, construction %, paiement", BLUE2),
    ("⚙️", "Administration", "Utilisateurs, agents, catalogue, revenus", TEAL2),
]
xs = [Inches(0.7), Inches(4.85), Inches(9.0)]; ys = [Inches(2.45), Inches(4.6)]; i=0
for ry in ys:
    for rx in xs:
        ic, t, d, col = cards[i]; i+=1
        card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, rx, ry, Inches(3.7), Inches(1.95))
        grad(card, col, _darken(col), 120); shadow(card)
        cf = card.text_frame; cf.word_wrap=True; cf.vertical_anchor=MSO_ANCHOR.MIDDLE
        cf.margin_left=Pt(14); cf.margin_right=Pt(12)
        p0 = cf.paragraphs[0]; run(p0, ic + "  " + t, 17, WHITE, bold=True)
        p2 = cf.add_paragraph(); p2.space_before=Pt(5); run(p2, d, 12.5, RGBColor(0xEC,0xF2,0xF8))
chips(s, "catalogue · simulateur · chatbot IA · pipeline CRM · suivi client · administration")

# ════════════════ 17 — FOCUS SIMULATEUR & IA ════════════════
s = add_slide()
hero(s, 17, "Zoom technique", "Focus : Simulateur de devis & Assistant IA",
     "Deux briques différenciantes : le chiffrage en temps réel et l'IA ancrée sur la base.")
section_card(s, Inches(0.6), CT, Inches(5.0), Inches(3.4), "SIMULATEUR", TEAL, [
    ("Modèle prédéfini ou chalet sur-mesure.", 0, True),
    ("Options par catégorie, total en direct.", 0, True),
    ("Soumission possible sans compte.", 0, True),
    ("Snapshot JSON → traçabilité du prix.", 0, True),
], isz=13.5, igap=7)
place_shot(s, "simulateur", Inches(5.95), CT, Inches(3.4), Inches(2.7), "Simulateur de devis")
place_shot(s, "chatbot", Inches(9.55), CT, Inches(3.25), Inches(2.7), "Assistant « Nour »")
ia = rect(s, Inches(5.95), Inches(5.75), Inches(6.85), Inches(0.95), GLASS, rounded=True)
ia.line.color.rgb = GOLD; ia.line.width = Pt(1); shadow(ia)
tb, tf = tbox(s, Inches(6.15), Inches(5.8), Inches(6.5), Inches(0.85)); tf.vertical_anchor=MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
run(p, "IA « Nour » : ", 13, GOLD, bold=True)
run(p, "proxy serveur → Groq / Llama 3.3 ; prompt = catalogue réel → anti-hallucination ; "
       "repli local si l'IA est indisponible.", 12.5, TXT)
chips(s, "temps réel · snapshot JSON · IA ancrée · fallback gracieux")

# ════════════════ 18 — DÉMONSTRATION ════════════════
s = add_slide()
hero(s, 18, "En conditions réelles", "Démonstration — parcours utilisateur",
     "Un parcours complet enchaînant les quatre rôles de la plateforme.")
place_shot(s, "accueil",      Inches(0.6),  CT, Inches(3.9), Inches(2.15), "1 · Visiteur — accueil")
place_shot(s, "simulateur",   Inches(4.75), CT, Inches(3.9), Inches(2.15), "1 · Simuler un devis")
place_shot(s, "suivi-client", Inches(8.9),  CT, Inches(3.8), Inches(2.15), "2 · Client — suivi")
place_shot(s, "agent",        Inches(2.6),  Inches(4.95), Inches(3.9), Inches(2.15), "3 · Agent — pipeline")
place_shot(s, "admin",        Inches(6.75), Inches(4.95), Inches(3.9), Inches(2.15), "4 · Admin — statistiques")
chips(s, "parcours visiteur → client → agent → admin · prévoir une vidéo de secours")

# ════════════════ 19 — RÉSULTATS & LIMITES ════════════════
s = add_slide()
hero(s, 19, "Bilan objectif", "Résultats obtenus & Limites",
     "Des objectifs atteints, et un auto-audit lucide des points à améliorer.")
section_card(s, Inches(0.7), CT, Inches(5.85), Inches(4.0), "✓ RÉSULTATS", GREEN, [
    ("Application fonctionnelle de bout en bout.", 0, True),
    ("Tous les objectifs spécifiques atteints.", 0, True),
    ("7 entités · 6 modules d'API · 4 rôles.", 0, True),
    ("Déployable en une commande (LANCER.bat).", 0, True),
    ("Données de test réalistes (tous les stades).", 0, True),
], isz=14, igap=9)
section_card(s, Inches(6.8), CT, Inches(5.85), Inches(4.0), "⚠ LIMITES (AUTO-AUDIT)", RED, [
    ("Endpoints de devis non authentifiés (IDOR).", 0, True),
    ("Reset mot de passe sans vérif. email.", 0, True),
    ("JWT sans expiration stricte ; CORS ouvert.", 0, True),
    ("Pas de tests automatisés / CI-CD.", 0, True),
    ("Pas de paiement en ligne réel.", 0, True),
], isz=14, igap=9)
chips(s, "objectifs atteints · qualité architecturale · honnêteté scientifique")

# ════════════════ 20 — PERSPECTIVES & CONCLUSION ════════════════
s = add_slide()
hero(s, 20, "Et après ?", "Perspectives & Conclusion",
     "Une feuille de route claire vers l'industrialisation, et un mot de conclusion.")
section_card(s, Inches(0.7), CT, Inches(5.85), Inches(3.5), "🚀 PERSPECTIVES", BLUE, [
    ("Durcir la sécurité (auth. devis, reset email, JWT).", 0, True),
    ("Intégrer un paiement en ligne réel.", 0, True),
    ("Notifications email / SMS.", 0, True),
    ("Tests automatisés + CI/CD + Docker.", 0, True),
    ("Application mobile (API REST déjà prête).", 0, True),
], isz=13.5, igap=7)
section_card(s, Inches(6.8), CT, Inches(5.85), Inches(3.5), "🎯 CONCLUSION", TEAL, [
    ("Plateforme unifiée, complète et cohérente.", 0, True),
    ("Maîtrise du génie logiciel : couches, REST,", 0, True),
    ("JWT, RBAC, ORM, intégration IA.", 2),
    ("Un socle évolutif, prêt à industrialiser.", 0, True),
], isz=13.5, igap=7)
band = rect(s, Inches(0.7), Inches(6.05), Inches(11.95), Inches(0.78), NAVY, rounded=True)
grad(band, NAVY, NAVY2, 0)
tb, tf = tbox(s, Inches(0.9), Inches(6.08), Inches(11.6), Inches(0.72)); tf.vertical_anchor=MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
run(p, "Merci de votre attention — je reste à votre disposition pour vos questions.", 16, WHITE, bold=True, italic=True)
chips(s, "plateforme unifiée · maîtrise du génie logiciel · socle évolutif")

# ════════════════ 21 — MERCI ════════════════
s = add_slide()
bgsp = rect(s, 0, 0, W, H, NAVY); grad(bgsp, DEEP, NAVY2, 45)
c = oval(s, Inches(-2.0), Inches(3.5), Inches(6.0), Inches(6.0), NAVY2); grad(c, NAVY2, TEAL, 35)
c2 = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.5), Inches(-2.0), Inches(5.0), Inches(5.0))
alpha_fill(c2, SKY, 14)
if os.path.exists(LOGO):
    s.shapes.add_picture(LOGO, Inches(6.0), Inches(1.2), height=Inches(2.0))
tb, tf = tbox(s, Inches(0.9), Inches(3.6), Inches(11.5), Inches(2.0))
p = tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
run(p, "MERCI DE VOTRE ATTENTION", 42, WHITE, bold=True)
p2 = tf.add_paragraph(); p2.alignment=PP_ALIGN.CENTER; p2.space_before=Pt(12)
run(p2, "Questions & discussion", 22, GOLD, bold=True)
rect(s, Inches(4.0), Inches(3.35), Inches(5.3), Inches(0.06), GOLD)

# ════════════════ FINALISATION ════════════════
for sl in prs.slides:
    add_anim(sl)
    add_transition(sl)

out = os.path.join(BASE, "Soutenance_Chalet_Mobile.pptx")
prs.save(out)
print("OK ->", out, "| diapositives:", len(prs.slides._sldIdLst))
