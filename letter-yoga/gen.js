// Letter-yoga card generator: one pose per letter, six drawing styles.
// Usage: node gen.js <outDir>   -> writes project/*.dc.html + canvas.json
const fs = require('fs'), path = require('path');
const OUT = process.argv[2] || './out';
const MARK = '/_blob/7012696375c753bd3d3dfc7126416f17';
const LOGO = '/_blob/810af7b62602597b390a653de6847aeb';

// ---- poses (viewBox 0 0 240 320, ground y=300) ----
const base = { H: [120, 56], SL: [103, 92], SR: [137, 92], PL: [110, 172], PR: [130, 172],
  KL: [113, 234], FL: [113, 294], KR: [127, 234], FR: [127, 294] };
const L = [
  { k: 'I', c: '#E8492B', cue: 'Ice pop', he: 'עומדים ישר וגבוה כמו ארטיק', b: 3,
    p: { EL: [98, 50], AL: [112, 10], ER: [142, 50], AR: [128, 10] },
    d: 'M120 8 V298 M90 8 H150 M90 298 H150' },
  { k: 'T', c: '#E39A00', cue: 'T-shirt', he: 'ידיים ישרות לצדדים, כמו חולצה', b: 3,
    p: { EL: [62, 92], AL: [22, 92], ER: [178, 92], AR: [218, 92] },
    d: 'M14 92 H226 M120 92 V298' },
  { k: 'Y', c: '#1E9E5A', cue: 'Yay!', he: 'ידיים למעלה באלכסון – יש!', b: 3,
    p: { EL: [78, 52], AL: [54, 16], ER: [162, 52], AR: [186, 16] },
    d: 'M50 10 L120 112 L190 10 M120 112 V298' },
  { k: 'X', c: '#2D6FE0', cue: 'Star', he: 'ידיים ורגליים פתוחות כמו כוכב', b: 3,
    p: { EL: [78, 67], AL: [54, 18], ER: [162, 67], AR: [186, 18], KL: [82, 236], FL: [54, 294], KR: [158, 236], FR: [186, 294] },
    d: 'M50 12 L190 296 M190 12 L50 296' },
  { k: 'A', c: '#8A4FD8', cue: 'Roof', he: 'רגליים פתוחות, ידיים נפגשות למעלה כמו גג', b: 3,
    p: { EL: [98, 50], AL: [116, 12], ER: [142, 50], AR: [124, 12], KL: [80, 234], FL: [62, 294], KR: [160, 234], FR: [178, 294] },
    d: 'M60 298 L120 6 L180 298 M86 178 H154' },
  { k: 'K', c: '#D9367F', cue: 'Kick', he: 'יד ורגל לאלכסון, לאותו הצד', b: 3,
    p: { EL: [96, 132], AL: [94, 172], ER: [172, 56], AR: [196, 16], KR: [160, 232], FR: [192, 294] },
    d: 'M112 8 V298 M196 12 L118 152 L196 296' },
];
L.forEach(l => l.j = Object.assign({}, base, l.p));

const pt = p => p.join(' ');
const line = (a, b, col, w, extra = '') => `<path d="M${pt(a)} L${pt(b)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" fill="none"${extra}/>`;
const poly = (ps, col, w, extra = '') => `<path d="M${ps.map(pt).join(' L')}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" fill="none"${extra}/>`;
const lerp = (a, b, t) => [+(a[0] + (b[0] - a[0]) * t).toFixed(1), +(a[1] + (b[1] - a[1]) * t).toFixed(1)];
const hex = (h, a) => h + Math.round(a * 255).toString(16).padStart(2, '0');
function shade(h, f) { // f<0 darker, f>0 lighter
  const n = parseInt(h.slice(1), 16); let r = n >> 16, g = n >> 8 & 255, b = n & 255;
  const m = v => Math.round(f < 0 ? v * (1 + f) : v + (255 - v) * f);
  return '#' + [m(r), m(g), m(b)].map(v => v.toString(16).padStart(2, '0')).join('');
}

// ---- flat body parts, reused by flat / coloring / soft ----
function body(j, o) {
  // o: {skin, shirt, pants, shoe, hair, out(extra width for outline pass)}
  const e = o.out || 0, s = [];
  const torso = `<path d="M103 88 L137 88 L132 178 L108 178 Z" fill="${o.shirt}" stroke="${o.shirt}" stroke-width="${8 + e}" stroke-linejoin="round"/>`;
  for (const [h, k, f] of [[j.PL, j.KL, j.FL], [j.PR, j.KR, j.FR]]) {
    const ank = lerp(k, f, 0.86);
    s.push(poly([h, k, ank], o.pants, 15 + e));
    s.push(`<ellipse cx="${f[0] + (f[0] < 120 ? -3 : 3)}" cy="${f[1] + 1}" rx="${10 + e / 2}" ry="${6 + e / 2}" fill="${o.shoe}"/>`);
  }
  s.push(`<path d="M108 168 L132 168 L132 182 L108 182 Z" fill="${o.pants}" stroke="${o.pants}" stroke-width="${6 + e}" stroke-linejoin="round"/>`);
  s.push(torso);
  for (const [sh, el, ha] of [[j.SL, j.EL, j.AL], [j.SR, j.ER, j.AR]]) {
    s.push(poly([sh, el, ha], o.skin, 10 + e));
    s.push(`<circle cx="${ha[0]}" cy="${ha[1]}" r="${6 + e / 2}" fill="${o.skin}"/>`);
    s.push(line(sh, lerp(sh, el, 0.5), o.shirt, 15 + e));
  }
  s.push(line([120, 68], [120, 88], o.skin, 9 + e));
  const [hx, hy] = j.H;
  s.push(`<circle cx="${hx}" cy="${hy}" r="${16 + e / 2}" fill="${o.skin}"/>`);
  s.push(`<path d="M${hx - 17 - e / 2} ${hy + 1} Q${hx - 18} ${hy - 22 - e / 2} ${hx} ${hy - 19 - e / 2} Q${hx + 18} ${hy - 22 - e / 2} ${hx + 17 + e / 2} ${hy + 1} Q${hx + 8} ${hy - 9} ${hx - 4} ${hy - 9} Q${hx - 12} ${hy - 6} ${hx - 17 - e / 2} ${hy + 1} Z" fill="${o.hair}"/>`);
  return s.join('');
}
const face = (j, ink) => { const [x, y] = j.H; return `<circle cx="${x - 6}" cy="${y + 1}" r="2.2" fill="${ink}"/><circle cx="${x + 6}" cy="${y + 1}" r="2.2" fill="${ink}"/><path d="M${x - 6} ${y + 7} Q${x} ${y + 12} ${x + 6} ${y + 7}" stroke="${ink}" stroke-width="2" fill="none" stroke-linecap="round"/>`; };

// ---- the six renderers ----
const S = {};
S.picto = { name: 'פיקטוגרמה', en: 'Pictogram', bg: '#FFFFFF',
  desc: 'דמות שחורה ופשוטה על רקע לבן, כמו סמלי תקשורת תומכת. אין פרטים שמסיחים את הדעת, והאות הצבעונית בולטת מאחור.',
  draw: (l) => { const j = l.j, k = '#151515';
    return `<path d="${l.d}" stroke="${l.c}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
      poly([j.PL, j.KL, j.FL], k, 14) + poly([j.PR, j.KR, j.FR], k, 14) +
      `<path d="M106 86 L134 86 L130 176 L110 176 Z" fill="${k}" stroke="${k}" stroke-width="10" stroke-linejoin="round"/>` +
      poly([j.SL, j.EL, j.AL], k, 12) + poly([j.SR, j.ER, j.AR], k, 12) +
      `<circle cx="${j.H[0]}" cy="${j.H[1]}" r="17" fill="${k}"/>`; } };

S.flat = { name: 'איור שטוח וצבעוני', en: 'Flat illustration',  bg: '#FFF8EC',
  desc: 'ילד/ה מאויר/ת בצבעים שמחים. מושך, אבל עדיין נקי: בגדים בצבעים שקטים, והצבע החזק שמור לאות.',
  draw: (l) => `<path d="${l.d}" stroke="${hex(l.c, .32)}" stroke-width="36" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
    `<path d="${l.d}" stroke="${l.c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="0.1 11"/>` +
    body(l.j, { skin: '#E9B48C', shirt: '#2F4A6D', pants: '#7B8794', shoe: '#E0543A', hair: '#3A2A20' }) + face(l.j, '#2B1D14') };

S.line = { name: 'דף צביעה ועקיבה', en: 'Colour & trace', bg: '#FFFFFF',
  desc: 'קווי מתאר בלבד, לצביעה. האות חלולה, ובאמצעה קו מקווקו לעקיבה עם נקודת התחלה. מדפיסים בשחור־לבן.',
  draw: (l) => { const j = l.j, o = { skin: '#151515', shirt: '#151515', pants: '#151515', shoe: '#151515', hair: '#151515', out: 6 },
      w = { skin: '#fff', shirt: '#fff', pants: '#fff', shoe: '#fff', hair: '#fff' };
    const starts = [...l.d.matchAll(/M(\d+) (\d+)/g)].map(m => `<circle cx="${m[1]}" cy="${m[2]}" r="5" fill="#151515"/>`).join('');
    return `<path d="${l.d}" stroke="#151515" stroke-width="38" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
      `<path d="${l.d}" stroke="#fff" stroke-width="33" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
      `<path d="${l.d}" stroke="#8a8a8a" stroke-width="2.5" stroke-linecap="round" fill="none" stroke-dasharray="7 6"/>` + starts +
      body(j, o) + body(j, w) + face(j, '#151515') +
      `<path d="M${j.H[0] - 17} ${j.H[1] + 1} Q${j.H[0] + 4} ${j.H[1] - 12} ${j.H[0] + 17} ${j.H[1] + 1}" stroke="#151515" stroke-width="2" fill="none"/>`; } };

S.soft = { name: 'רך ומוצל', en: 'Soft 3D', bg: '#F3F1FB',
  desc: 'אותו ילד/ה עם הצללה עדינה ונפח, כמו בובת פלסטלינה. האות נראית כמו צינור צבעוני שאפשר "לגעת" בו.',
  draw: (l, id) => { const g = (n, a, b) => `<linearGradient id="${id}${n}" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="200" y2="320"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
    const c = l.c;
    return `<defs>${g('L', shade(c, .35), shade(c, -.25))}${g('s', '#F6CBA6', '#C98E66')}${g('t', '#4C6C96', '#22374F')}${g('p', '#9AA6B2', '#5D6975')}${g('h', '#5A4232', '#2A1C14')}<filter id="${id}f" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="2" dy="4" stdDeviation="3.5" flood-color="#2a2340" flood-opacity=".28"/></filter></defs>` +
      `<ellipse cx="120" cy="302" rx="78" ry="9" fill="#2a2340" opacity=".13"/>` +
      `<g filter="url(#${id}f)"><path d="${l.d}" stroke="url(#${id}L)" stroke-width="32" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
      `<path d="${l.d}" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".35" transform="translate(-5 -5)"/></g>` +
      `<g filter="url(#${id}f)">${body(l.j, { skin: `url(#${id}s)`, shirt: `url(#${id}t)`, pants: `url(#${id}p)`, shoe: '#E0543A', hair: `url(#${id}h)` })}</g>` +
      face(l.j, '#2B1D14') + `<circle cx="${l.j.H[0] - 9}" cy="${l.j.H[1] + 6}" r="3.5" fill="#F28B82" opacity=".5"/><circle cx="${l.j.H[0] + 9}" cy="${l.j.H[1] + 6}" r="3.5" fill="#F28B82" opacity=".5"/>`; } };

function taper(a, b, w1, w2, fill) {
  const dx = b[0] - a[0], dy = b[1] - a[1], n = Math.hypot(dx, dy) || 1, nx = -dy / n, ny = dx / n, f = v => v.toFixed(1);
  return `<path d="M${f(a[0] + nx * w1 / 2)} ${f(a[1] + ny * w1 / 2)} L${f(b[0] + nx * w2 / 2)} ${f(b[1] + ny * w2 / 2)} L${f(b[0] - nx * w2 / 2)} ${f(b[1] - ny * w2 / 2)} L${f(a[0] - nx * w1 / 2)} ${f(a[1] - ny * w1 / 2)} Z" fill="${fill}"/>` +
    `<circle cx="${a[0]}" cy="${a[1]}" r="${w1 / 2}" fill="${fill}"/><circle cx="${b[0]}" cy="${b[1]}" r="${w2 / 2}" fill="${fill}"/>`;
}
S.real = { name: 'ריאליסטי־למחצה', en: 'Semi-realistic', bg: '#2A2E3A',
  desc: 'גוף בפרופורציות אמיתיות, אור וצל, מזרן יוגה ואות של אור. הכי קרוב לצילום שאפשר לצייר בלי בינה מלאכותית בתשלום.',
  draw: (l, id) => { const j = l.j, c = l.c, sk = `url(#${id}sk)`, lg = `url(#${id}lg)`, tp = `url(#${id}tp)`;
    const g = (n, a, b, x1 = 60, y1 = 0, x2 = 180, y2 = 320) => `<linearGradient id="${id}${n}" gradientUnits="userSpaceOnUse" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
    const s = [];
    s.push(`<defs>${g('wall', '#3B4254', '#252936', 0, 0, 0, 250)}${g('flo', '#6B5646', '#4A3B30', 0, 250, 0, 320)}${g('sk', '#E7B995', '#A86F4E')}${g('lg', '#3A3F4B', '#15171C')}${g('tp', shade(c, .15), shade(c, -.45))}${g('hr', '#4A3426', '#1B120C', 100, 30, 140, 80)}` +
      `<filter id="${id}gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter><filter id="${id}sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".45"/></filter></defs>`);
    s.push(`<rect x="-20" y="-20" width="280" height="272" fill="url(#${id}wall)"/><rect x="-20" y="250" width="280" height="90" fill="url(#${id}flo)"/>`);
    s.push(`<path d="M44 282 L196 282 L222 314 L18 314 Z" fill="${shade(c, -.35)}" opacity=".9"/><path d="M44 282 L196 282 L198 285 L42 285 Z" fill="#fff" opacity=".15"/>`);
    s.push(`<path d="${l.d}" stroke="${c}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#${id}gl)" opacity=".95"/>`);
    s.push(`<path d="${l.d}" stroke="${shade(c, .55)}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`);
    s.push(`<path d="${l.d}" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".9"/>`);
    s.push(`<ellipse cx="${(j.FL[0] + j.FR[0]) / 2}" cy="299" rx="${Math.abs(j.FR[0] - j.FL[0]) / 2 + 22}" ry="5" fill="#000" opacity=".45"/>`);
    const b = [];
    for (const [h, k, f, sgn] of [[j.PL, j.KL, j.FL, -1], [j.PR, j.KR, j.FR, 1]]) {
      b.push(taper(h, k, 17, 12, lg), taper(k, lerp(k, f, .9), 12, 8, lg), taper(lerp(k, f, .88), f, 7, 6, sk));
      b.push(`<ellipse cx="${f[0] + sgn * 4}" cy="${f[1] + 1}" rx="9" ry="4.2" fill="${sk}"/>`);
    }
    b.push(`<path d="M108 164 Q120 160 132 164 L134 180 Q120 186 106 180 Z" fill="${lg}"/>`);
    b.push(`<path d="M104 90 Q120 84 136 90 L134 130 Q131 150 133 168 L107 168 Q109 150 106 130 Z" fill="${tp}"/>`);
    b.push(`<path d="M110 88 Q120 100 130 88" stroke="${sk}" stroke-width="6" fill="none"/>`);
    for (const [sh, el, ha] of [[j.SL, j.EL, j.AL], [j.SR, j.ER, j.AR]]) {
      b.push(taper(sh, el, 11, 8, sk), taper(el, lerp(el, ha, .85), 8, 6, sk));
      b.push(`<ellipse cx="${ha[0]}" cy="${ha[1]}" rx="4.6" ry="6" fill="${sk}" transform="rotate(${(Math.atan2(ha[1] - el[1], ha[0] - el[0]) * 180 / Math.PI + 90).toFixed(0)} ${ha[0]} ${ha[1]})"/>`);
      b.push(`<circle cx="${sh[0]}" cy="${sh[1] + 1}" r="7" fill="${sk}"/>`);
    }
    const [x, y] = j.H;
    b.push(taper([x, y + 12], [x, y + 30], 9, 10, sk));
    b.push(`<ellipse cx="${x - 13.5}" cy="${y + 2}" rx="3" ry="4.5" fill="${sk}"/><ellipse cx="${x + 13.5}" cy="${y + 2}" rx="3" ry="4.5" fill="${sk}"/>`);
    b.push(`<ellipse cx="${x}" cy="${y}" rx="13.5" ry="16.5" fill="${sk}"/>`);
    b.push(`<path d="M${x - 15} ${y + 2} Q${x - 17} ${y - 20} ${x} ${y - 19} Q${x + 17} ${y - 20} ${x + 15} ${y + 2} Q${x + 13} ${y - 9} ${x + 4} ${y - 11} Q${x - 9} ${y - 10} ${x - 15} ${y + 2} Z" fill="url(#${id}hr)"/>`);
    b.push(`<path d="M${x - 8} ${y - 3} q3 -2 6 0 M${x + 2} ${y - 3} q3 -2 6 0" stroke="#3a2618" stroke-width="1.4" fill="none"/>`);
    b.push(`<ellipse cx="${x - 5}" cy="${y + 1}" rx="1.8" ry="1.4" fill="#22160f"/><ellipse cx="${x + 5}" cy="${y + 1}" rx="1.8" ry="1.4" fill="#22160f"/>`);
    b.push(`<path d="M${x} ${y + 2} l-1.6 5 h3" stroke="#9c6446" stroke-width="1.1" fill="none"/><path d="M${x - 4} ${y + 10} Q${x} ${y + 13} ${x + 4} ${y + 10}" stroke="#8a4a3a" stroke-width="1.6" fill="none" stroke-linecap="round"/>`);
    s.push(`<g filter="url(#${id}sh)">${b.join('')}</g>`);
    return s.join(''); } };

S.photo = { name: 'תבנית לצילום אמיתי', en: 'Real photo', bg: '#F4F4F2', photo: true,
  desc: 'הכי ריאליסטי ובחינם: מצלמים את הילדים עצמם (או אתכם) בתנוחה, וגוררים את התמונה למסגרת. האות שקופה מעל.',
  draw: (l) => `<path d="${l.d}" stroke="${hex(l.c, .45)}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>` +
    `<path d="${l.d}" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="9 7"/>` };

// ---- card markup ----
function card(l, key, id) {
  const st = S[key], svg = `<svg viewBox="-12 -16 264 352" width="218" height="290" aria-hidden="true" style="display: block; ${st.photo ? 'position: absolute; inset: 0; margin: auto; pointer-events: none' : ''}">${st.draw(l, id)}</svg>`;
  const dots = Array.from({ length: l.b }, () => `<span style="width: 13px; height: 13px; border-radius: 50%; background: ${l.c}; display: inline-block"></span>`).join('');
  const dark = key === 'real';
  const art = st.photo
    ? `<div style="position: relative; width: 218px; height: 290px; margin: 0 auto"><div data-picture-slot style="position: absolute; inset: 0; border-radius: 14px; background: #E4E2DC; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 12px; font-size: 13px; color: #555">גררו לכאן תמונה</div>${svg}</div>`
    : `<div style="width: 218px; height: 290px; margin: 0 auto; border-radius: 14px; overflow: hidden; background: ${dark ? 'transparent' : 'transparent'}">${svg}</div>`;
  return `<div dir="rtl" style="width: 300px; height: 470px; box-sizing: border-box; padding: 14px 16px; border-radius: 22px; background: ${st.bg}; border: 2px solid ${key === 'line' ? '#151515' : hex(l.c, .5)}; display: flex; flex-direction: column; gap: 8px; color: ${dark ? '#F4F2EE' : '#1d1d1f'}">
<div dir="ltr" style="display: flex; align-items: baseline; justify-content: space-between; height: 56px">
<span style="font-family: Fredoka, sans-serif; font-weight: 600; font-size: 60px; line-height: 1; color: ${key === 'line' ? '#151515' : (dark ? shade(l.c, .45) : l.c)}">${l.k}</span>
<span style="font-family: Fredoka, sans-serif; font-weight: 500; font-size: 22px">${l.cue}</span>
</div>
${art}
<p style="margin: 0; font-size: 17px; line-height: 1.35; font-weight: 700; min-height: 46px">${l.he}</p>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px">
<span style="display: flex; align-items: center; gap: 6px; font-size: 13px">${dots}<span>נשימות</span></span>
<span dir="rtl" style="display: flex; align-items: center; gap: 4px; font-size: 10px; opacity: .8"><img src="${MARK}" alt="" style="width: 22px; height: 20px; object-fit: contain">© רועי גולדפדר - גולד</span>
</div>
</div>`;
}

const head = (title) => `<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>${title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600&amp;family=Varela+Round&amp;display=swap">
<style>
body{margin:0}
a{color:#2D6FE0}a:hover{color:#1d4fa8}
</style>
</helmet>`;
const tail = (w, h) => `</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":${w},"height":${h}}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>
`;
const footer = `<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; border-top: 1px solid #d8d6d0; padding-top: 14px">
<span style="font-size: 14px">© כל הזכויות שמורות לרועי גולדפדר - גולד, 2026</span>
<img src="${LOGO}" alt="גולד – נגישות, תקשורת, חינוך, תוכן" style="height: 64px; width: 66px; object-fit: contain">
</div>`;

fs.mkdirSync(path.join(OUT, 'project'), { recursive: true });
const keys = ['picto', 'flat', 'line', 'soft', 'real', 'photo'];
const files = {};
// Main: one letter, six styles
{
  const y = L[2], W = 6 * 300 + 5 * 24 + 96, H = 760;
  files['Main.dc.html'] = [W, H, head('אות Y בשישה סגנונות') + `
<div dir="rtl" style="width: ${W}px; height: ${H}px; box-sizing: border-box; padding: 40px 48px; background: #FFFDF8; font-family: 'Varela Round', sans-serif; color: #1d1d1f; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 24px">
<div><h1 style="margin: 0; font-size: 44px; line-height: 1.05">יוגה אותיות: אותה תנוחה, שישה סגנונות</h1>
<p style="margin: 8px 0 0; font-size: 18px">מהפשוט ביותר (ימין) ועד הקרוב ביותר למציאות (שמאל). אותה אות, אותו צבע ואותו מבנה כרטיס – רק הציור משתנה.</p></div>
<img src="${LOGO}" alt="גולד" style="height: 90px; width: 92px; object-fit: contain">
</div>
<div style="display: flex; gap: 24px">
${keys.map(k => `<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 17px; font-weight: 700">${S[k].name} <span style="font-family: Fredoka, sans-serif; font-weight: 500; color: #666">· ${S[k].en}</span></div>${card(y, k, 'm' + k)}</div>`).join('\n')}
</div>
${footer}
</div>
` + tail(W, H)];
}
keys.forEach((k, i) => {
  const W = 3 * 300 + 2 * 24 + 96, H = 1290;
  files[`Style${i + 1}-${k}.dc.html`] = [W, H, head(S[k].name) + `
<div dir="rtl" style="width: ${W}px; height: ${H}px; box-sizing: border-box; padding: 40px 48px; background: #FFFDF8; font-family: 'Varela Round', sans-serif; color: #1d1d1f; display: flex; flex-direction: column; gap: 22px">
<div><h1 style="margin: 0; font-size: 40px; line-height: 1.05">${i + 1}. ${S[k].name} <span style="font-family: Fredoka, sans-serif; font-weight: 500; font-size: 26px; color: #666">${S[k].en}</span></h1>
<p style="margin: 8px 0 0; font-size: 17px; max-width: 900px">${S[k].desc}</p></div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">
${L.map(l => card(l, k, k + l.k)).join('\n')}
</div>
${footer}
</div>
` + tail(W, H)];
});
const boards = {}, order = [];
let n = 0;
for (const [f, [w, h, src]] of Object.entries(files)) {
  fs.writeFileSync(path.join(OUT, 'project', f), src);
  let x = 0, y = 0;
  if (n > 0) { const i = n - 1; x = (i % 3) * (w + 80); y = 880 + Math.floor(i / 3) * (h + 120); }
  boards[f] = { x, y, w, h, title: f === 'Main.dc.html' ? 'השוואה – אות Y' : f.replace('.dc.html', '') };
  order.push(f); n++;
}
fs.writeFileSync(path.join(OUT, 'project', 'canvas.json'), JSON.stringify({ v: 3, createdOnFiles: { v: 1, at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') },
  title: 'יוגה אותיות – כרטיסיות', launch: { view: 'canvas' }, pages: [], boards, order, notes: {}, designSystems: [] }, null, 1));
console.log(order.join('\n'));
