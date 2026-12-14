#!/usr/bin/env python3
"""Generate 'My English' Unit 2 (c k e h r m d) as print HTML."""
import sys

OUT = sys.argv[1]
LOGO = sys.argv[2] if len(sys.argv) > 2 else ""   # optional path/URL to logo image
COPY = "© כל הזכויות שמורות לרועי גולדפדר - גולד"

HE = {'s':'ס','a':'אֶ','t':'ט','p':'פ','i':'אִ','n':'נ','c':'ק','k':'ק','e':'אֶ','h':'ה','r':'ר','m':'מ','d':'ד'}

# ---------- icons (24x24 line icons) ----------
def svg(inner, size=40, sw=2, extra=''):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" {extra}>{inner}</svg>')
I = {
 'refresh':'<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
 'eye':'<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
 'pencil':'<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/><path d="m15 5 4 4"/>',
 'dash':'<circle cx="12" cy="12" r="9" stroke-dasharray="3 3"/>',
 'link':'<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
 'smile':'<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><path d="M9 9h.01"/><path d="M15 9h.01"/>',
 'bulb':'<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
 'star':'<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>',
 'trophy':'<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
 'book':'<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 'note':'<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M9 7h6"/><path d="M9 11h6"/><path d="M2 6h3"/><path d="M2 12h3"/><path d="M2 18h3"/>',
 'key':'<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>',
 'bookmark':'<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/>',
 'route':'<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
 'q':'<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'check':'<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
 'thumb':'<path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/>',
 # objects
 'cat':'<path d="M5 20v-8.5L4 4l4.5 3.5h7L20 4l-1 7.5V20Z"/><path d="M9.5 13h.01"/><path d="M14.5 13h.01"/><path d="M11 16.5h2l-1 1z"/><path d="M2 15.5h4"/><path d="M18 15.5h4"/>',
 'pen':'<path d="M18.5 2.5a2.12 2.12 0 0 1 3 3L8 19l-5 2 2-5Z"/><path d="m15 6 3 3"/>',
 'hat':'<path d="M7 16V7a1 1 0 0 1 1-1h8a1 1 0 0 1 1 1v9"/><path d="M2 16h20v2H2z"/><path d="M7 12h10"/>',
 'mic':'<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
 'map':'<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15"/><path d="M15 6v15"/>',
 'drop':'<path d="M12 2.7 5.6 9.1a9 9 0 1 0 12.8 0Z" fill="currentColor"/>',
 'man':'<circle cx="12" cy="5" r="3"/><path d="M12 8v7"/><path d="M7 11h10"/><path d="m8 22 4-7 4 7"/>',
 'sad':'<circle cx="12" cy="12" r="10"/><path d="M16 16s-1.5-2-4-2-4 2-4 2"/><path d="M9 9h.01"/><path d="M15 9h.01"/>',
 'hand':'<path d="M18 11V9a2 2 0 0 0-4 0"/><path d="M14 10V8a2 2 0 0 0-4 0v2"/><path d="M10 10V4a2 2 0 0 0-4 0v10"/><path d="M18 11a2 2 0 1 1 4 0v3a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>',
 'chair':'<path d="M19 9V6a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v3"/><path d="M3 16a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v1.5a.5.5 0 0 1-.5.5h-9a.5.5 0 0 1-.5-.5V11a2 2 0 0 0-4 0z"/><path d="M5 18v2"/><path d="M19 18v2"/>',
 'zz':'<path d="M3 12h7l-7 9h7"/><path d="M14 3h7l-7 9h7"/>',
 'box':'<path d="M21 8 12 3 3 8v8l9 5 9-5Z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/>',
 'net':'<path d="M3 4h18v12H3z"/><path d="M3 8h18M3 12h18M7 4v12M11 4v12M15 4v12M19 4v12"/><path d="M5 16v5M19 16v5"/>',
}
def ic(name, size=40, sw=2): return svg(I[name], size, sw)

def tiles(word, he=True, big=False, first_black=False):
    out = []
    for j, ch in enumerate(word):
        cls = 'tl' + (' big' if big else '') + (' blk' if first_black and j == 0 else '')
        sub = f'<i>{HE.get(ch.lower(),"")}</i>' if he else ''
        out.append(f'<span class="{cls}"><b>{ch}</b>{sub}</span>')
    return f'<span class="tiles">{"".join(out)}</span>'

def dots(n):
    return ''.join('<i class="on"></i>' if k < n else '<i></i>' for k in range(10))[::-1] if False else \
        ''.join('<i></i>' for _ in range(10 - n)) + ''.join('<i class="on"></i>' for _ in range(n))

def header(title, sub, icon=None, lesson=None):
    left = (f'<div class="prog"><span class="dots">{dots(lesson)}</span><span>שיעור {lesson} מתוך 10</span></div>'
            if lesson else (ic(icon, 30, 1.8) if icon else ''))
    return f'<div class="hdr"><div><h1>{title}</h1><div class="sub">{sub}</div></div>{left}</div>'

def foot(n):
    logo = f'<img class="flogo" src="{LOGO.replace("gold-logo.png","gold-mark.png")}" alt="גולד">' if LOGO else ''
    return f'<div class="foot"><span class="cr">{COPY}</span><span class="pn">{n}</span><span class="fl">{logo}</span></div>'

def task(n, icon, text, note=''):
    nt = f' <span class="note">{note}</span>' if note else ''
    return f'<div class="task"><span class="num">{n}</span>{ic(icon, 22, 1.8)}<span class="tt">{text}</span>{nt}</div>'

def cando(items):
    return ('<div class="cando"><b>אני יכול/ה</b>' +
            ''.join(f'<span><span class="cb"></span>{x}</span>' for x in items) + '</div>')

def trace(ch, word):
    g = ''.join(f'<span style="left:{2+k*20}%">{ch}</span>' for k in range(3))
    return (f'<div class="hw ghost"><div class="g" dir="ltr">{g}</div></div>'
            f'<p class="wr">ועכשיו כתבו לבד את המילה <b class="en">{word}</b> :</p><div class="hw"></div>')

UNIT = 'יחידה 2 · <span class="en sp">c k e h r m d</span>'

def letter_lesson(n, page, letters, name, sound, warm_label, warm, ex_word, ex_he, ex_icon, tip,
                  circ_letters, circ_target, words, ex_read, cando_items):
    upper = ' '.join(l.upper() for l in letters)
    lower = ' '.join(letters)
    title = f'הצליל <span class="en">{lower}</span>'
    warm_html = (''.join(tiles(w) for w in warm))
    circ = ''.join(f'<span class="{"cir" if k == 0 else ""}">{c}</span>' for k, c in enumerate(circ_letters))
    rw = ''
    for k, w in enumerate(words):
        lab = f'<span class="ex">דוגמה — קוראים: {ex_read}</span>' if k == 0 else ''
        rw += f'<div class="rw">{tiles(w)}{lab}</div>'
    return f'''
<section class="page">
  {header(title, UNIT, lesson=n)}
  <div class="warm">{ic('refresh', 22, 1.8)}<span>{warm_label}</span>{warm_html}</div>
  <div class="lcard">
    <div class="big en">{lower}<small>{upper}</small></div>
    <div class="mid"><small>שם האות</small><span>{name}</span></div>
    <div class="snd"><small>הצליל בתוך מילה</small><b>{sound}</b></div>
  </div>
  <div class="exs">
    <span class="mean">{ex_he}</span>
    <span class="word en">{ex_word}</span><span class="arr">→</span>{tiles(ex_word, big=True, first_black=True)}
    <span class="obj">{ic(ex_icon, 46, 1.7)}</span>
  </div>
  <p class="tip">{ic('bulb', 18, 1.7)} {tip}</p>
  {task(1, 'dash', f'הקיפו כל <b class="en">{circ_target}</b>')}
  <div class="circ en" dir="ltr">{circ}</div>
  {task(2, 'eye', 'קראו צליל אחר צליל, ואז את כל המילה:')}
  <div class="rws" dir="ltr">{rw}</div>
  {task(3, 'pencil', 'עברו על האפור, ואז המשיכו לבד עד סוף השורה:')}
  {trace(letters[0], ex_word)}
  {cando(cando_items)}
  {foot(page)}
</section>'''

def blend_rows(rows):
    out = ''
    for k, (w, icon, he) in enumerate(rows):
        exm = '<span class="exb">דוגמה</span>' if k == 0 else ''
        val = f'<span class="ghostw en">{w}</span>' if k == 0 else ''
        out += (f'<div class="brow{" first" if k == 0 else ""}">{exm}<span class="bi">{ic(icon, 34, 1.7)}<small>{he}</small></span>'
                f'<span class="bl">{val}</span><span class="arr">→</span>{tiles(w, big=True)}</div>')
    return out

HOWTO = '''<div class="howto"><b>איך קוראים מילה?</b>
<p><b>1.</b> אומרים כל צליל לאט: <b>ק… אֶ… ט</b></p>
<p><b>2.</b> אומרים שוב, מהר ומחובר — ושומעים מילה.</p>
<p><b>3.</b> בודקים בתמונה — זה מתאים?</p></div>'''

CSS = r'''
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#111;--mute:#6b6b6b;--line:#cfcfcf;--soft:#f1f1f1}
html,body{background:#ddd;color:var(--ink)}
body{font-family:"Arimo","Heebo",sans-serif;font-size:11.5pt;line-height:1.45}
@media print{html,body{background:#fff}.page{margin:0;box-shadow:none}}
.en{font-family:"Lexend",sans-serif;direction:ltr;unicode-bidi:isolate}
.sp{letter-spacing:.12em}
.page{width:210mm;height:297mm;padding:13mm 14mm 18mm;margin:8mm auto;background:#fff;position:relative;overflow:hidden;
  break-after:page;page-break-after:always;box-shadow:0 2px 10px rgba(0,0,0,.15)}
.page:last-child{break-after:auto}
.ic{flex:none;vertical-align:middle}
.hdr{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2.5px solid var(--ink);padding-bottom:2.5mm;margin-bottom:5mm}
.hdr h1{font-size:19pt;font-weight:700;line-height:1.1}
.hdr .sub{color:var(--mute);font-size:9.5pt}
.prog{display:flex;align-items:center;gap:2.5mm;color:var(--mute);font-size:8.5pt}
.dots{display:flex;gap:1.2mm;direction:ltr}
.dots i{width:3.6mm;height:3.6mm;border-radius:50%;border:1.6px solid var(--ink);display:block}
.dots i.on{background:var(--ink)}
.warm{background:var(--soft);border-radius:4mm;padding:3mm 5mm;display:flex;align-items:center;gap:3mm;margin-bottom:4mm;font-size:10.5pt}
.warm .tiles{margin-inline-start:2mm}
.tiles{display:inline-flex;gap:1mm;direction:ltr;vertical-align:middle}
.tl{display:inline-flex;flex-direction:column;align-items:center}
.tl b{font-family:"Lexend";font-weight:500;border:1.6px solid var(--ink);border-radius:2mm;min-width:7mm;height:8mm;padding:0 1mm;
  display:flex;align-items:center;justify-content:center;font-size:13pt;line-height:1}
.tl i{font-style:normal;font-size:8pt;color:var(--mute);margin-top:.5mm;height:3.5mm}
.tl.big b{min-width:10.5mm;height:12mm;font-size:20pt;border-width:2px}
.tl.blk b{background:var(--ink);color:#fff}
.warm .tiles + .tiles{margin-inline-start:4mm}
.lcard{border:2px solid var(--ink);border-radius:5mm;padding:4mm 7mm;display:grid;grid-template-columns:1fr 32mm 40mm;align-items:center;margin-bottom:4mm}
.lcard .big{font-weight:700;font-size:58pt;line-height:1;direction:ltr;text-align:right;display:flex;align-items:baseline;gap:4mm;justify-content:flex-end;flex-direction:row-reverse}
.lcard .big small{font-size:34pt;color:var(--mute);font-weight:600}
.lcard .mid{border-inline-start:1.5px solid var(--line);border-inline-end:1.5px solid var(--line);text-align:center;padding:2mm 0}
.lcard small{display:block;color:var(--mute);font-size:9pt}
.lcard .mid span{font-size:16pt;color:#555}
.lcard .snd{text-align:center}
.lcard .snd b{font-size:36pt;line-height:1.1}
.exs{background:var(--soft);border-radius:4mm;padding:3mm 6mm;display:flex;align-items:center;gap:5mm;margin-bottom:2mm}
.exs .mean{color:var(--mute);font-size:11pt;margin-inline-end:auto}
.exs .word{font-weight:700;font-size:28pt}
.arr{font-size:16pt;color:var(--mute)}
.tip{color:var(--mute);font-size:9.5pt;margin:0 0 3.5mm;display:flex;gap:1.5mm;align-items:center}
.task{display:flex;align-items:center;gap:2.5mm;margin:3mm 0 2mm;font-size:11.5pt}
.task .num{width:7.5mm;height:7.5mm;border-radius:50%;background:var(--ink);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:10pt;flex:none}
.task .tt{font-weight:700}
.task .note{color:var(--mute);font-size:9.5pt}
.circ{display:flex;justify-content:space-between;padding:0 2mm;font-size:24pt;margin-bottom:1mm}
.circ span{width:12mm;height:12mm;display:flex;align-items:center;justify-content:center}
.circ .cir{border:2px solid var(--ink);border-radius:50%}
.rws{display:flex;justify-content:space-between;align-items:flex-start;padding:0 2mm;margin-bottom:1mm}
.rw{display:flex;flex-direction:column;align-items:center;gap:1mm}
.ex{background:var(--ink);color:#fff;border-radius:1.5mm;padding:.3mm 2mm;font-size:8pt;direction:rtl}
.hw{position:relative;height:15mm;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:2mm 0}
.hw::before{content:"";position:absolute;left:0;right:0;top:4mm;border-top:1px dashed var(--line)}
.hw::after{content:"";position:absolute;left:0;right:0;top:10mm;border-top:2px solid var(--ink)}
.hw .g span{position:absolute;bottom:4.2mm;font-family:"Lexend";font-size:24pt;color:#bdbdbd;line-height:1}
.wr{font-size:11pt;margin-top:3mm}
.wr b{font-size:14pt}
.cando{position:absolute;left:14mm;right:14mm;bottom:20mm;border:2px dashed var(--ink);border-radius:4mm;padding:2.5mm 5mm;display:flex;gap:7mm;align-items:center;font-size:10.5pt}
.cando > span{display:inline-flex;align-items:center;gap:2mm}
.cb{display:inline-block;width:5mm;height:5mm;border:1.6px solid var(--ink);border-radius:1.2mm}
.foot{position:absolute;bottom:7mm;left:14mm;right:14mm;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;font-size:8pt;color:var(--mute)}
.foot .cr{text-align:right}
.foot .pn{text-align:center}
.foot .fl{text-align:left}
.flogo{height:7mm;width:auto;vertical-align:middle}
.howto{background:var(--soft);border-radius:4mm;padding:4mm 6mm;margin-bottom:4mm;font-size:11pt;line-height:1.7}
.brow{border:1.5px solid var(--line);border-radius:4mm;padding:2.5mm 6mm;display:flex;align-items:center;gap:5mm;margin-bottom:2.5mm;position:relative}
.brow.first{border:2px solid var(--ink)}
.exb{position:absolute;top:-2.6mm;left:6mm;background:var(--ink);color:#fff;font-size:8pt;border-radius:1.5mm;padding:0 2mm}
.bi{display:flex;flex-direction:column;align-items:center;width:20mm;color:var(--ink)}
.bi small{font-size:8pt;color:var(--mute)}
.bl{flex:1;border-bottom:2px solid var(--ink);height:11mm;position:relative}
.ghostw{position:absolute;right:3mm;bottom:.5mm;font-size:22pt;color:#aaa;font-weight:500}
.readrow{display:flex;justify-content:space-around;margin:3mm 0}
.sent{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.sent div{border:2px solid var(--ink);border-radius:4mm;text-align:center;padding:3mm}
.sent b{display:block;font-family:"Lexend";font-size:19pt;font-weight:700}
.sent small{color:var(--mute);font-size:9pt}
.cover h1{font-family:"Lexend";font-weight:700;font-size:62pt;line-height:.92;letter-spacing:-.02em}
.cover .tag{font-family:"Lexend";font-size:19pt;color:var(--mute);margin-top:2mm}
.ltrs{display:grid;grid-template-columns:repeat(4,15mm);gap:2.5mm;direction:ltr}
.ltrs span{width:15mm;height:15mm;border:2px solid var(--ink);border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:"Lexend";font-weight:700;font-size:19pt}
.path{border:2px solid var(--ink);border-radius:5mm;padding:3mm 6mm}
.path .pr{display:grid;grid-template-columns:31mm 1fr 16mm 8mm 22mm;align-items:center;border-bottom:1px solid var(--line);padding:1.6mm 0;font-size:10.5pt}
.path .pr:last-child{border-bottom:0}
.path .pr .l{font-weight:700;color:#444;font-size:9.5pt}
.path .pr .pg{color:var(--mute);font-size:9pt}
.path .pr .dt{border-bottom:1px solid var(--line);color:#aaa;font-size:8pt;text-align:left}
.endbox{background:var(--soft);border-radius:4mm;padding:4mm 6mm;font-size:10.5pt;line-height:1.7}
.card{border:2px solid var(--ink);border-radius:5mm;overflow:hidden}
.card .r{display:grid;grid-template-columns:30mm 22mm 1fr 18mm;align-items:center;padding:2.2mm 6mm;border-bottom:1px solid var(--line)}
.card .r:last-child{border-bottom:0}
.card .r.h{background:var(--soft);font-size:9pt;color:var(--mute);padding:1.8mm 6mm}
.card .L{font-family:"Lexend";font-weight:700;font-size:28pt;line-height:1;direction:ltr;text-align:right}
.card .L small{font-size:16pt;color:#777;margin-left:2mm}
.card .S{font-size:24pt;font-weight:700;text-align:center}
.card .W{display:flex;align-items:center;gap:3mm;justify-content:flex-start}
.card .W b{font-family:"Lexend";font-size:18pt}
.card .W b u{text-decoration-thickness:2px;text-underline-offset:3px}
.card .W small{display:block;color:var(--mute);font-size:8.5pt}
.card .N{color:var(--mute);font-size:10pt;text-align:left}
.old{display:flex;gap:2mm;direction:ltr;justify-content:flex-end}
.old span{border:1.5px solid var(--line);border-radius:2mm;padding:.5mm 2.5mm;font-family:"Lexend";font-size:12pt}
.old span i{font-style:normal;font-family:"Arimo";font-size:8pt;color:var(--mute);margin-left:1mm}
.match{display:grid;grid-template-columns:1fr 1fr;gap:0 60mm;padding:0 10mm;direction:ltr}
.match div{display:flex;align-items:center;gap:4mm;font-size:24pt;font-weight:700;height:12mm}
.match .lt{font-family:"Lexend"}
.match .rt{justify-content:flex-end}
.match .d{width:3mm;height:3mm;border-radius:50%;background:var(--ink)}
.chk{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm;direction:ltr}
.chk div{border:1.5px solid var(--line);border-radius:3mm;padding:2mm 3mm;display:flex;justify-content:space-between;align-items:center;font-family:"Lexend";font-size:16pt}
.story{border-inline-start:4px solid var(--ink);padding:1mm 5mm;font-family:"Lexend";font-size:20pt;direction:ltr;text-align:left;line-height:1.5}
.pills{display:flex;gap:3mm}
.pills span{border:1.6px solid var(--ink);border-radius:99px;padding:1mm 4mm;font-size:10pt}
.cert{border:3px double var(--ink);border-radius:5mm;padding:5mm 7mm;display:flex;gap:6mm;align-items:center}
.cert .k{font-family:"Lexend";letter-spacing:.2em;font-size:8.5pt;color:var(--mute)}
.cert h2{font-size:17pt}
.cert .ln{display:grid;grid-template-columns:1fr 1fr;gap:2mm 8mm;margin-top:2mm;font-size:9pt;color:var(--mute)}
.cert .ln span{border-bottom:1.3px solid var(--ink);padding-bottom:1mm}
.mw{border:2px solid var(--ink);border-radius:5mm;overflow:hidden}
.mw div{display:grid;grid-template-columns:1fr 1fr 1fr;border-bottom:1px solid var(--line);height:14mm;align-items:center;padding:0 6mm}
.mw div:last-child{border-bottom:0}
.mw .h{background:var(--soft);color:var(--mute);font-size:9.5pt;height:9mm}
.keyg{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.keyg div{border:1.5px solid var(--line);border-radius:3.5mm;padding:2.5mm 4mm;font-size:9.6pt;line-height:1.55}
.keyg b{display:block;font-size:10pt}
.boxes{display:flex;gap:2mm;direction:ltr}
.boxes span{width:16mm;height:18mm;border:1.6px solid var(--ink);border-radius:2.5mm;display:flex;align-items:center;justify-content:center;font-family:"Lexend";font-size:24pt;color:#aaa}
.boxes span.dsh{border-style:dashed}
.boxes span.k{color:var(--ink)}
.bw{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.bw > div{border:1.5px solid var(--line);border-radius:4mm;padding:4mm 5mm;display:flex;align-items:center;justify-content:space-between;position:relative}
.bw > div.first{border:2px solid var(--ink)}
.miss{display:flex;justify-content:space-around;align-items:flex-end;margin-top:3mm}
.miss > div{display:flex;flex-direction:column;align-items:center;gap:1.5mm}
.miss small{color:var(--mute);font-size:8.5pt}
.logo-cover{height:44mm;width:auto;flex:none}
.logo-slot{position:absolute;left:14mm;bottom:20mm;width:34mm;height:22mm;border:1.5px dashed #bbb;border-radius:3mm;display:flex;align-items:center;justify-content:center;color:#aaa;font-size:8pt}
.legend{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}
.legend div{border:1.5px solid var(--line);border-radius:4mm;text-align:center;padding:4mm 0 3mm;font-size:10pt}
.legend svg{display:block;margin:0 auto 1.5mm}
.steps p{display:flex;gap:4mm;align-items:center;margin-bottom:4mm;font-size:12pt}
.steps p b.n{width:9mm;height:9mm;border-radius:50%;background:var(--ink);color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.stuck{position:absolute;left:14mm;right:14mm;bottom:20mm;border:2px dashed var(--ink);border-radius:5mm;padding:4mm 6mm;display:flex;gap:4mm;align-items:center;font-size:11pt}
'''

pages = []

# ---------- p1 cover ----------
logo_cover = f'<img class="logo-cover" src="{LOGO}" alt="גולד">' if LOGO else ''
path_rows = [
 ('לפני שמתחילים', 'איך עובדים עם החוברת', 2),
 ('חזרה', 'מה כבר למדתי ביחידה 1', 3),
 ('כרטיס הצלילים', 'לגזור ולשמור', 4),
 ('שיעור 1', 'הצליל <span class="en">c k</span>', 5),
 ('שיעור 2', 'הצליל <span class="en">e</span>', 6),
 ('שיעור 3', 'הצליל <span class="en">h</span>', 7),
 ('שיעור 4', 'הצליל <span class="en">r</span>', 8),
 ('שיעור 5', 'מחברים צלילים', 9),
 ('שיעור 6', 'הצליל <span class="en">m</span>', 10),
 ('שיעור 7', 'הצליל <span class="en">d</span>', 11),
 ('שיעור 8', 'מחברים צלילים 2', 12),
 ('שיעור 9', 'בונים מילים', 13),
 ('שיעור 10', 'בודק/ת את עצמי', 14),
]
pr = ''.join(f'<div class="pr"><span class="l">{a}</span><span>{b}</span><span class="pg">עמ\' {c}</span><span class="cb"></span><span class="dt">תאריך</span></div>' for a, b, c in path_rows)
pages.append(f'''
<section class="page cover">
  <div style="display:flex;justify-content:space-between;color:var(--mute);font-size:10pt;margin-bottom:6mm"><span>חוברת 2</span><span class="en sp">UNIT 2</span></div>
  <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:4mm">
    <div class="ltrs"><span>c</span><span>k</span><span>e</span><span>h</span><span>r</span><span>m</span><span>d</span></div>
    <div dir="ltr" style="text-align:left"><h1>My<br>English</h1><div class="tag">Keep going.</div></div>
  </div>
  <div style="display:flex;gap:3mm;align-items:flex-end;margin-bottom:5mm"><span>שם:</span><span style="flex:1;border-bottom:2px solid var(--ink);height:7mm"></span></div>
  <div class="path">
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:1mm"><b style="font-size:13pt">המסלול שלי</b><span style="color:var(--mute);font-size:9pt">סמנו ✓ בכל עמוד שסיימתם</span></div>
    {pr}
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8mm;margin-top:6mm">
  <div class="endbox" style="flex:1">
    <b>בסוף החוברת אני יכול/ה:</b><br>
    ✓ לומר את הצליל של 7 אותיות חדשות<br>
    ✓ לקרוא מילים כמו <span class="en">cat · pen · map</span><br>
    ✓ לקרוא סיפור קצר — <span class="en">I am Dan. I can rap.</span>
  </div>
  {logo_cover}
  </div>
  {foot(1)}
</section>''')

# ---------- p2 how it works ----------
legend = [('eye','קוראים'),('pencil','כותבים'),('dash','מקיפים'),('link','מחברים בקו'),('check','מסמנים ✓')]
lg = ''.join(f'<div>{ic(a, 30, 1.6)}{b}</div>' for a, b in legend)
pages.append(f'''
<section class="page">
  {header('איך עובדים עם החוברת?', 'לפני שמתחילים · כמו בחוברת 1', icon='route')}
  <p style="font-size:12.5pt;margin-bottom:6mm">ממשיכים בדיוק כמו בחוברת 1: לבד, בקצב שלכם. <b>אין מבחן ואין ציונים.</b></p>
  <div class="steps">
    <p><b class="n">1</b>כל שיעור הוא עמוד אחד. בכל עמוד לומדים <b>צליל אחד</b>.</p>
    <p><b class="n">2</b>בכל משימה יש קודם <span class="ex">דוגמה</span> — פתורה בשבילכם. מסתכלים עליה ועושים אותו דבר.</p>
    <p><b class="n">3</b>מתחת לכל אות באנגלית כתוב <b>הצליל שלה בעברית</b>. זה עוזר לקרוא.</p>
    <p><b class="n">4</b>שכחתם צליל? מסתכלים ב<b>כרטיס הצלילים</b> (עמוד 4). יש בו גם את הצלילים מחוברת 1.</p>
    <p><b class="n">5</b>סיימתם עמוד? בודקים לבד ב<b>דף התשובות</b> (עמוד 16), ומסמנים ✓ ב"המסלול שלי".</p>
  </div>
  <p style="font-weight:700;margin:6mm 0 3mm">הסימנים בחוברת:</p>
  <div class="legend">{lg}</div>
  <div class="stuck">{ic('q', 30, 1.8)}<div><b>נתקעתם?</b> זה בסדר גמור. מסמנים <b>?</b> ליד המשימה וממשיכים הלאה.<br>נעבור על זה יחד בשיעור.</div></div>
  {foot(2)}
</section>''')

# ---------- p3 recap ----------
recap_words = ['sat','tip','pan','nap','sit','tap','pin','an']
rc = ''.join(f'<div><span>{w}</span><span class="cb"></span></div>' for w in recap_words)
old6 = ''.join(f'<span class="tl"><b style="min-width:13mm;height:14mm;font-size:24pt">{c}</b><i></i></span>' for c in 'satpin')
pages.append(f'''
<section class="page">
  {header('חזרה: מה כבר למדתי', 'לפני שמתחילים · יחידה 1', icon='thumb')}
  <p style="margin-bottom:5mm">ביחידה 1 למדתם 6 צלילים וקראתם את המילים הראשונות שלכם. <b>בואו נראה מה נשאר בראש.</b></p>
  {task(1, 'pencil', 'כתבו מתחת לכל אות את הצליל שלה בעברית:', '(מותר להציץ בכרטיס הצלילים)')}
  <div style="display:flex;justify-content:center;gap:4mm;direction:ltr;margin:3mm 0 7mm">{old6}</div>
  {task(2, 'eye', 'קראו לבד וסמנו:', '✓ קראתי לבד &nbsp; ~ עם קצת עזרה')}
  <div class="chk" style="margin:3mm 0 7mm">{rc}</div>
  {task(3, 'eye', 'קראו את הסיפור מחוברת 1:')}
  <div class="story" style="margin:3mm 0 7mm">I sit. I tap. I nap.</div>
  <div class="endbox"><b>{ic('bulb', 18, 1.7)} למה חוזרים?</b><br>כשנזכרים במשהו שלמדנו לפני זמן, המוח שומר אותו חזק יותר. מה ששכחתם — חוזר מהר. וזה בדיוק המטרה.</div>
  {cando(['לזכור את 6 הצלילים', 'לקרוא מילים מחוברת 1'])}
  {foot(3)}
</section>''')

# ---------- p4 sound card ----------
card_rows = [
 ('c','C','ק','cat','חתול','cat','<u>c</u>at','סִי'),
 ('k','K','ק','kit','ערכה','box','<u>k</u>it','קֵיי'),
 ('e','E','אֶ','pen','עט','pen','p<u>e</u>n','אִי'),
 ('h','H','ה','hat','כובע','hat','<u>h</u>at','אֵייץ׳'),
 ('r','R','ר','rap','ראפ','mic','<u>r</u>ap','אָר'),
 ('m','M','מ','map','מפה','map','<u>m</u>ap','אֶם'),
 ('d','D','ד','red','אדום','drop','re<u>d</u>','דִי'),
]
cr = ''.join(f'<div class="r"><span class="L">{l}<small>{u}</small></span><span class="S">{s}</span>'
             f'<span class="W">{ic(icn, 30, 1.6)}<span><b>{wu}</b><small>{he}</small></span></span><span class="N">{nm}</span></div>'
             for l, u, s, w, he, icn, wu, nm in card_rows)
old = ''.join(f'<span>{c}<i>{HE[c]}</i></span>' for c in 'satpin')
pages.append(f'''
<section class="page">
  {header('כרטיס הצלילים שלי', f'{UNIT} · חוזרים לעמוד הזה בכל פעם שצריך', icon='bookmark')}
  <p style="margin-bottom:3mm">שכחתם צליל? <b>מסתכלים כאן.</b> 7 אותיות חדשות — אבל רק 6 צלילים, כי <span class="en">c</span> ו-<span class="en">k</span> נשמעות אותו דבר.</p>
  <div class="card">
    <div class="r h"><span>האות</span><span style="text-align:center">נשמעת כמו</span><span>מילה לדוגמה</span><span style="text-align:left">שם האות</span></div>
    {cr}
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-top:4mm">
    <span style="font-size:10pt;color:var(--mute)">ומחוברת 1:</span><div class="old">{old}</div>
  </div>
  <div class="endbox" style="margin-top:4mm">{ic('bulb', 18, 1.7)} <b>שימו לב:</b> גם <span class="en">a</span> וגם <span class="en">e</span> נשמעות קרוב ל-אֶ.
  ב-<span class="en">a</span> הפה נפתח רחב (<span class="en">cat</span>), ב-<span class="en">e</span> חיוך קטן (<span class="en">pen</span>).</div>
  {foot(4)}
</section>''')

# ---------- lessons ----------
pages.append(letter_lesson(1, 5, ['c','k'], 'סִי · קֵיי', 'ק', 'חזרה — אמרו את הצלילים:',
  ['s','a','t','p','i','n'], 'cat', 'חתול', 'cat',
  'שתי אותיות, צליל אחד: ק. כמו <span class="en">cat</span> וכמו <span class="en">kit</span>.',
  list('coke cak s'.replace(' ','')) if False else ['c','o','k','e','c','a','k','s'], 'c / k',
  ['cat','can','kit','cap'], 'קֶט', ['לומר את הצליל של <span class="en">c k</span>', 'לקרוא 4 מילים']))

pages.append(letter_lesson(2, 6, ['e'], 'אִי', 'אֶ', 'חימום — קראו צליל אחר צליל:',
  ['cat','kit','cap'], 'pen', 'עט', 'pen',
  '<span class="en">e</span> היא תנועה: צליל קצר, כמו אֶ. חיוך קטן — <span class="en">pen</span>.',
  ['e','a','e','o','e','c','e','i'], 'e', ['pen','ten','net','pet'], 'פֶּן',
  ['לומר את הצליל של <span class="en">e</span>', 'לקרוא 4 מילים']))

pages.append(letter_lesson(3, 7, ['h'], 'אֵייץ׳', 'ה', 'חימום — קראו צליל אחר צליל:',
  ['pen','net','cat'], 'hat', 'כובע', 'hat',
  'שימו יד מול הפה ואמרו <span class="en">h</span>. מרגישים אוויר? זה הצליל.',
  ['h','n','h','k','h','b','h','m'], 'h', ['hat','hit','hen','him'], 'הֶט',
  ['לומר את הצליל של <span class="en">h</span>', 'לקרוא 4 מילים']))

pages.append(letter_lesson(4, 8, ['r'], 'אָר', 'ר', 'חימום — קראו צליל אחר צליל:',
  ['hat','hen','pet'], 'rap', 'ראפ', 'mic',
  '<span class="en">r</span> באנגלית רכה: הלשון מתקפלת אחורה ולא נוגעת. לא מגרגרים בגרון.',
  ['r','n','r','h','r','v','r','m'], 'r', ['rat','ran','rip','rent'], 'רֶט',
  ['לומר את הצליל של <span class="en">r</span>', 'לקרוא 4 מילים']))

# lesson 5 blending
b5 = blend_rows([('cat','cat','חתול'),('pen','pen','עט'),('hat','hat','כובע'),('rap','mic','ראפ')])
plain5 = ''.join(tiles(w, he=False, big=True) for w in ['cat','pen','hat','rap'])
pages.append(f'''
<section class="page">
  {header('מחברים צלילים', UNIT, lesson=5)}
  {HOWTO}
  {task(1, 'pencil', 'קראו וכתבו את המילה. התמונה תעזור לבדוק.')}
  <div style="margin-top:3mm">{b5}</div>
  <p class="tip" style="margin-top:2mm">{ic('bulb', 18, 1.7)} שמתם לב? <span class="en">cat</span> ו-<span class="en">hat</span> — רק צליל אחד שונה, ויש מילה חדשה.</p>
  {task(2, 'eye', 'ועכשיו — <b>בלי העברית!</b> קראו את אותן מילים.', '(מותר להציץ בכרטיס הצלילים)')}
  <div class="readrow">{plain5}</div>
  {cando(['לחבר 3 צלילים', 'לקרוא בלי עזרה'])}
  {foot(9)}
</section>''')

pages.append(letter_lesson(6, 10, ['m'], 'אֶם', 'מ', 'חימום — קראו צליל אחר צליל:',
  ['rat','rip','hat'], 'map', 'מפה', 'map',
  'סוגרים שפתיים ומזמזמים: מממ… מרגישים את הרטט בשפתיים? זה <span class="en">m</span>.',
  ['m','n','m','w','m','h','m','r'], 'm', ['man','him','mint','Sam'], 'מֶן',
  ['לומר את הצליל של <span class="en">m</span>', 'לקרוא 4 מילים']))

pages.append(letter_lesson(7, 11, ['d'], 'דִי', 'ד', 'חימום — קראו צליל אחר צליל:',
  ['map','man','him'], 'red', 'אדום', 'drop',
  'טריק: <span class="en">d</span> = <span class="en">c</span> ואחריה מקל גבוה. כותבים קודם את העיגול, ואז את המקל.',
  ['d','b','d','p','d','a','d','q'], 'd', ['dad','did','sad','dip'], 'דֶד',
  ['לומר את הצליל של <span class="en">d</span>', 'לקרוא 4 מילים']))

# lesson 8 blending 2 + sentences
b8 = blend_rows([('map','map','מפה'),('red','drop','אדום'),('man','man','איש'),('sad','sad','עצוב')])
pages.append(f'''
<section class="page">
  {header('מחברים צלילים 2', UNIT, lesson=8)}
  {HOWTO}
  {task(1, 'pencil', 'קראו וכתבו את המילה. התמונה תעזור לבדוק.')}
  <div style="margin-top:3mm">{b8}</div>
  {task(2, 'eye', 'המשפטים החדשים שלי:')}
  <div class="sent" style="margin-top:2mm">
    <div>{ic('mic', 30, 1.6)}<b dir="ltr">I can rap.</b><small>אני יכול/ה לעשות ראפ.</small></div>
    <div>{ic('sad', 30, 1.6)}<b dir="ltr">I am sad.</b><small>אני עצוב/ה.</small></div>
    <div>{ic('hand', 30, 1.6)}<b dir="ltr">I can tap.</b><small>אני יכול/ה לגעת.</small></div>
  </div>
  <p class="tip" style="margin-top:3mm">{ic('bulb', 18, 1.7)} מילים חדשות: <span class="en">can</span> = יכול/ה · <span class="en">I am</span> = אני (נשמע: אַי אֶם)</p>
  {cando(['לחבר 3 צלילים למילה', 'לקרוא משפט באנגלית'])}
  {foot(12)}
</section>''')

# lesson 9 build words
ours = ''.join(f'<span class="tl"><b style="border:0;font-size:18pt;min-width:6mm">{c}</b><i>{HE[c]}</i></span>' for c in 'satpinckehrmd')
def bw(icon, he, word, first=False):
    bx = ''.join(f'<span>{c if first else ""}</span>' for c in word)
    exm = '<span class="exb">דוגמה</span>' if first else ''
    return f'<div class="{"first" if first else ""}">{exm}<span class="bi">{ic(icon, 38, 1.6)}<small>{he}</small></span><span class="boxes">{bx}</span></div>'
def miss(icon, he, word, gap):
    bx = ''.join(f'<span class="{"dsh" if k == gap else "k"}">{"" if k == gap else c}</span>' for k, c in enumerate(word))
    return f'<div>{ic(icon, 36, 1.6)}<span class="boxes">{bx}</span><small>{he}</small></div>'
pages.append(f'''
<section class="page">
  {header('בונים מילים', UNIT, lesson=9)}
  <div class="warm" style="justify-content:space-between"><span>האותיות שלנו:</span><span class="tiles">{ours}</span></div>
  {task(1, 'pencil', 'הסתכלו בתמונה. כתבו את המילה — אות אחת בכל תיבה:')}
  <div class="bw" style="margin-top:3mm">{bw('cat','חתול','cat',True)}{bw('pen','עט','pen')}{bw('hat','כובע','hat')}{bw('map','מפה','map')}</div>
  {task(2, 'pencil', 'איזו אות חסרה? השלימו בעיפרון:')}
  <div class="miss">{miss('drop','אדום','red',0)}{miss('map','מפה','map',1)}{miss('hat','כובע','hat',2)}</div>
  <p class="tip" style="margin-top:5mm">{ic('star', 18, 1.7)} <b>אתגר:</b> אילו עוד מילים אפשר לכתוב עם 13 האותיות שלנו? כתבו אותן בדף "המילים שלי" (עמוד 15).</p>
  {cando(['לכתוב מילה לפי תמונה', 'למצוא אות חסרה'])}
  {foot(13)}
</section>''')

# lesson 10 self check
left = ['c','h','m','d','r']
right = ['ה','ד','ק','ר','מ']
mt = ''
for k in range(5):
    lab = '<span class="ex" style="font-size:8pt">דוגמה</span>' if k == 0 else ''
    mt += f'<div><span class="lt">{left[k]}</span><span class="d"></span>{lab}</div><div class="rt"><span class="d"></span><span>{right[k]}</span></div>'
chk = ''.join(f'<div><span>{w}</span><span class="cb"></span></div>' for w in ['cat','pen','hat','rap','map','red','dad','him'])
pages.append(f'''
<section class="page">
  {header('בודק/ת את עצמי', 'יחידה 2 · סיום', lesson=10)}
  {task(1, 'link', 'חברו כל אות לצליל שלה בעברית:', 'אפשר להיעזר בכרטיס הצלילים')}
  <div style="position:relative">
    <svg style="position:absolute;left:0;top:0;width:100%;height:60mm" aria-hidden="true"><line x1="11%" y1="6mm" x2="88%" y2="30mm" stroke="#111" stroke-width="2"/></svg>
    <div class="match">{mt}</div>
  </div>
  {task(2, 'eye', 'קראו לבד וסמנו:', '✓ קראתי לבד &nbsp; ~ עם קצת עזרה')}
  <div class="chk">{chk}</div>
  {task(3, 'eye', 'קראו את הסיפור הקצר:')}
  <div class="story">I am Dan. I can rap.<br>I can tap. I sit. I nap.</div>
  {task(4, 'smile', 'איך היה לי?', 'הקיפו')}
  <div class="pills"><span>היה לי קל</span><span>היה בסדר</span><span>עוד מתאמן/ת — וזה בסדר</span></div>
  <div class="cert" style="margin-top:5mm">
    {ic('trophy', 56, 1.5)}
    <div style="flex:1"><div class="k">UNIT 2 · COMPLETE</div><h2>סיימתי את חוברת 2!</h2>
    <p style="font-size:10pt">אני מכיר/ה 13 אותיות וקורא/ת מילים ומשפטים באנגלית.</p>
    <div class="ln"><span>שם:</span><span>תאריך:</span><span>המילה שהכי אהבתי:</span><span>חתימת המורה:</span></div></div>
  </div>
  {foot(14)}
</section>''')

# ---------- p15 my words ----------
rows = '<div class="h"><span>המילה באנגלית</span><span>איפה ראיתי / שמעתי</span><span>מה זה בעברית</span></div>'
rows += '<div><span class="en" style="font-size:18pt;color:#999;text-align:right">rap</span><span style="color:#999">שיר ביוטיוב</span><span style="color:#999">ראפ</span></div>'
rows += '<div><span></span><span></span><span></span></div>' * 10
pages.append(f'''
<section class="page">
  {header('המילים שלי', 'ממשיכים מחוברת 1 · מילים באנגלית שאני פוגש/ת — בשירים, במשחקים, בטלפון', icon='note')}
  <p style="margin-bottom:4mm">אין תשובה נכונה או לא נכונה. אוספים כאן מילים שמעניינות <b>אתכם</b>.</p>
  <div class="mw">{rows}</div>
  <p style="margin-top:3mm"><span class="ex">השורה הראשונה היא דוגמה</span></p>
  {foot(15)}
</section>''')

# ---------- p16 answers ----------
keys = [
 ('שיעור 1 · הצליל c k (עמ\' 5)', '1. יש 4 (c ×2, k ×2) · 2. cat = קֶט, can = קֶן, kit = קִט, cap = קֶפּ'),
 ('שיעור 2 · הצליל e (עמ\' 6)', '1. יש 4 פעמים e · 2. pen = פֶּן, ten = טֶן, net = נֶט, pet = פֶּט'),
 ('שיעור 3 · הצליל h (עמ\' 7)', '1. יש 4 פעמים h · 2. hat = הֶט, hit = הִט, hen = הֶן, him = הִם'),
 ('שיעור 4 · הצליל r (עמ\' 8)', '1. יש 4 פעמים r · 2. rat = רֶט, ran = רֶן, rip = רִפּ, rent = רֶנְט'),
 ('שיעור 5 · מחברים צלילים (עמ\' 9)', 'cat · pen · hat · rap'),
 ('שיעור 6 · הצליל m (עמ\' 10)', '1. יש 4 פעמים m · 2. man = מֶן, him = הִם, mint = מִנְט, Sam = סֶם'),
 ('שיעור 7 · הצליל d (עמ\' 11)', '1. יש 4 פעמים d · 2. dad = דֶד, did = דִד, sad = סֶד, dip = דִפּ'),
 ('שיעור 8 · מחברים צלילים 2 (עמ\' 12)', '1. map · red · man · sad'),
 ('שיעור 9 · בונים מילים (עמ\' 13)', '1. cat · pen · hat · map · 2. red · map · hat'),
 ('שיעור 10 · בודק/ת את עצמי (עמ\' 14)', '1. c–ק, h–ה, m–מ, d–ד, r–ר'),
 ('חזרה (עמ\' 3)', 's–ס, a–אֶ, t–ט, p–פ, i–אִ, n–נ'),
]
def fix(t):
    import re
    return re.sub(r'([A-Za-z][A-Za-z ]*[A-Za-z]|\b[A-Za-z]\b)', r'<span class="en">\1</span>', t)
kg = ''.join(f'<div><b>{fix(a)}</b>{fix(b)}</div>' for a, b in keys)
allw = 'cat · can · kit · cap · pen · ten · net · pet · hat · hit · hen · him · rat · ran · rip · rent · rap · man · mint · map · dad · did · sad · dip · red'
pages.append(f'''
<section class="page">
  {header('דף התשובות', 'בודקים לבד — ומסמנים ✓ ב"המסלול שלי"', icon='key')}
  <p style="margin-bottom:4mm;color:var(--mute)">טעיתם? מעולה — ככה לומדים. מתקנים בעיפרון וממשיכים.</p>
  <div class="keyg">{kg}</div>
  <div class="endbox" style="position:absolute;left:14mm;right:14mm;bottom:20mm">{ic('bulb', 18, 1.7)} כל המילים ביחידה: <span class="en">{allw}</span></div>
  {foot(16)}
</section>''')

html = f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My English · Unit 2</title>
<link href="https://fonts.googleapis.com/css2?family=Arimo:wght@400;600;700&family=Lexend:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{''.join(pages)}
</body></html>'''
open(OUT, 'w').write(html)
print('ok', len(pages), 'pages')
