/* Verifies wordpress/christmas-closure-popup.html inside a deliberately
 * hostile fake WordPress page (a theme that styles every button, link,
 * heading and list it can reach, on a 62.5% root font size).
 *
 *   node tools/verify-popup.mjs           checks
 *   node tools/verify-popup.mjs --shots   checks + screenshots in .verify/
 *
 * The clock is faked per test, so the date window, the approval switch and
 * the "on call today" highlight are all exercised without waiting for
 * Christmas. */
import { chromium } from 'playwright';
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

const SNIPPET = readFileSync('wordpress/christmas-closure-popup.html', 'utf8');
const SHOTS = process.argv.includes('--shots');
mkdirSync('.verify', { recursive: true });

const EXE = (() => {
  const base = '/opt/pw-browsers';
  const layouts = ['chrome-linux64/chrome', 'chrome-linux/chrome'];
  try {
    for (const d of readdirSync(base).filter(d => /^chromium-\d+$/.test(d))
      .sort((a, b) => (+b.split('-')[1]) - (+a.split('-')[1])))
      for (const l of layouts) if (existsSync(`${base}/${d}/${l}`)) return `${base}/${d}/${l}`;
  } catch {}
  return undefined;
})();

const HOSTILE_THEME = `
html{font-size:62.5%} body{margin:0;font:1.6rem/1.7 "Comic Sans MS",cursive;color:#222;background:#fff}
button{background:#e00;color:#ff0;padding:20px 40px;text-transform:uppercase;letter-spacing:4px;border:6px solid #000;min-width:200px;font-size:2rem}
a{color:#00f;text-decoration:underline wavy;font-weight:900;text-transform:uppercase}
h2{font-size:6rem;margin:60px 0;text-transform:uppercase;letter-spacing:6px;color:#0a0;border-bottom:8px solid #f0f}
p{margin:3em 0;font-size:2.2rem}
ul{padding-left:60px;list-style:square;margin:40px}
li{margin:20px 0;padding:10px}
img{border:8px solid red;padding:10px}
hr{height:20px;background:#f0f;border:0;margin:50px}
strong{color:#f0f;font-weight:300}
p{font-family:Poppins,"Courier New",monospace}
span{font-family:Impact,sans-serif;color:#0ff}
/* the live theme's reset pattern: a face on every element, lists included */
html,body,div,span,p,ul,ol,li,strong,i,h2,a{font-family:"Times New Roman",serif}
`;

function page(approved) {
  // Set the switch explicitly either way, so both states stay tested
  // whichever one the shipped snippet carries.
  const snip = SNIPPET.replace(/approved:\s+(true|false),/, `approved:     ${approved},`);
  if (!/approved:\s+(true|false),/.test(SNIPPET)) throw new Error('approved switch not found');
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cygnet House</title><style>${HOSTILE_THEME}</style></head><body>
<header><a href="#">Home</a> <button>Book now</button></header>
<main>${'<h2>Section</h2><p>Lorem ipsum dolor sit amet.</p>'.repeat(12)}</main>
${snip}</body></html>`;
}
const OUT = resolve('.verify');
writeFileSync(`${OUT}/popup-draft.html`, page(false));
writeFileSync(`${OUT}/popup-approved.html`, page(true));
const URL_DRAFT = 'file://' + `${OUT}/popup-draft.html`;
const URL_APPR = 'file://' + `${OUT}/popup-approved.html`;

let fails = 0;
const ok = m => console.log(`  \x1b[32m✓\x1b[0m ${m}`);
const bad = m => { fails++; console.log(`  \x1b[31m✗ ${m}\x1b[0m`); };

const browser = await chromium.launch(EXE ? { executablePath: EXE } : {});
async function open(url, when, w = 1280, h = 900) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h } });
  await ctx.clock.setFixedTime(new Date(when));
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'load' });
  await p.waitForTimeout(150);
  return p;
}
const shown = p => p.isVisible('#cyg-xmas .cyg-xmas__card');
const todayRow = p => p.evaluate(() => {
  const li = document.querySelector('#cyg-xmas li.is-today');
  return li ? li.querySelector('strong').textContent.trim() : null;
});

/* ------------------------------------------------ when it shows */
console.log('\n\x1b[1mWhen it shows\x1b[0m');
const cases = [
  ['draft, mid-closure: never shows publicly', URL_DRAFT, '2026-12-26T12:00:00Z', false],
  ['approved, 2:59pm on 23 Dec: not yet', URL_APPR, '2026-12-23T14:59:00Z', false],
  ['approved, 3:00pm on 23 Dec: shows', URL_APPR, '2026-12-23T15:00:00Z', true],
  ['approved, New Year\'s Day: shows', URL_APPR, '2027-01-01T10:00:00Z', true],
  ['approved, 8:59am on 4 Jan: still shows', URL_APPR, '2027-01-04T08:59:00Z', true],
  ['approved, 9:00am on 4 Jan: gone (practice reopens)', URL_APPR, '2027-01-04T09:00:00Z', false],
  ['draft + ?xmas-preview, today: shows for review', URL_DRAFT + '?xmas-preview', '2026-12-17T12:00:00Z', true],
];
for (const [label, url, when, want] of cases) {
  const p = await open(url, when);
  (await shown(p)) === want ? ok(label) : bad(`${label} — got ${!want ? 'shown' : 'hidden'}`);
  await p.context().close();
}

/* ------------------------------------------------ on-call highlight */
console.log('\n\x1b[1mOn-call highlight\x1b[0m');
for (const [when, want] of [
  ['2026-12-23T16:00:00Z', null],
  ['2026-12-24T10:00:00Z', '24–29 December'],
  ['2026-12-29T23:30:00Z', '24–29 December'],
  ['2026-12-30T00:30:00Z', '30 December–1 January'],
  ['2027-01-01T12:00:00Z', '30 December–1 January'],
  ['2027-01-02T09:00:00Z', '2–3 January'],
  ['2027-01-03T20:00:00Z', '2–3 January'],
]) {
  const p = await open(URL_APPR, when);
  const got = await todayRow(p);
  got === want ? ok(`${when.slice(0, 16)} → ${want || 'none (rota starts 24 Dec)'}`)
               : bad(`${when} → expected ${want}, got ${got}`);
  await p.context().close();
}
{
  const p = await open(URL_DRAFT + '?xmas-preview=2027-01-02', '2026-12-17T12:00:00Z');
  (await todayRow(p)) === '2–3 January' ? ok('?xmas-preview=2027-01-02 previews that day\'s highlight')
                                        : bad('preview date did not drive the highlight');
  await p.context().close();
}

/* ------------------------------------------------ links */
console.log('\n\x1b[1mLinks\x1b[0m');
{
  const p = await open(URL_APPR, '2026-12-26T12:00:00Z');
  const wa = await p.getAttribute('#cyg-xmas .cyg-xmas__wa', 'href');
  const text = decodeURIComponent((wa.split('?text=')[1] || ''));
  wa.startsWith('https://wa.me/447822002780?text=') && /free consultation/.test(text) && /My name is:/.test(text)
    ? ok(`WhatsApp opens a chat to 07822 002780 with the message started: "${text.split('\n')[0]}"`)
    : bad(`WhatsApp link wrong: ${wa}`);
  (await p.getAttribute('#cyg-xmas .cyg-xmas__wa', 'target')) === '_blank'
    ? ok('WhatsApp opens in a new tab, so the site stays open') : bad('WhatsApp link not target=_blank');
  const tels = await p.$$eval('#cyg-xmas .cyg-xmas__rota a', as => as.map(a => a.getAttribute('href')));
  JSON.stringify(tels) === JSON.stringify(['tel:+447554891670', 'tel:+447767078762', 'tel:+447740411976'])
    ? ok('all three on-call numbers are click-to-call') : bad(`tel links wrong: ${tels}`);
  await p.context().close();
}

/* ------------------------------------------------ closing */
console.log('\n\x1b[1mClosing and keyboard\x1b[0m');
{
  const p = await open(URL_APPR, '2026-12-26T12:00:00Z');
  (await p.evaluate(() => document.activeElement?.classList.contains('cyg-xmas__card')))
    ? ok('focus moves into the pop-up (the dialog itself, so no ring on open)') : bad('focus did not move into the pop-up');
  await p.keyboard.press('Tab');
  (await p.evaluate(() => document.activeElement?.classList.contains('cyg-xmas__x')))
    ? ok('first Tab lands on ×') : bad('first Tab did not land on ×');
  await p.evaluate(() => document.querySelector('#cyg-xmas .cyg-xmas__card').focus());
  await p.keyboard.press('Shift+Tab');
  (await p.evaluate(() => !!document.activeElement?.closest('#cyg-xmas')))
    ? ok('Shift+Tab from the dialog stays inside') : bad('Shift+Tab escaped the pop-up');
  (await p.evaluate(() => getComputedStyle(document.documentElement).overflow)) === 'hidden'
    ? ok('page behind does not scroll while it is open') : bad('page still scrolls behind');
  for (let i = 0; i < 12; i++) await p.keyboard.press('Tab');
  (await p.evaluate(() => !!document.activeElement?.closest('#cyg-xmas')))
    ? ok('Tab stays inside the pop-up') : bad('Tab escaped the pop-up');
  await p.click('#cyg-xmas .cyg-xmas__x');
  !(await shown(p)) ? ok('× closes it') : bad('× did not close');
  (await p.evaluate(() => getComputedStyle(document.documentElement).overflow)) !== 'hidden'
    ? ok('page scroll restored') : bad('page scroll still locked');
  await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(150);
  !(await shown(p)) ? ok('stays closed for the rest of the visit') : bad('came back on the next page');
  await p.context().close();
}
{
  const p = await open(URL_APPR, '2026-12-26T12:00:00Z');
  await p.keyboard.press('Escape');
  !(await shown(p)) ? ok('Esc closes it') : bad('Esc did not close');
  await p.context().close();
}
{
  const p = await open(URL_APPR, '2026-12-26T12:00:00Z');
  await p.mouse.click(8, 8);
  !(await shown(p)) ? ok('clicking outside closes it') : bad('backdrop click did not close');
  await p.context().close();
}
{
  const p = await open(URL_DRAFT + '?xmas-preview', '2026-12-17T12:00:00Z');
  await p.click('#cyg-xmas .cyg-xmas__x');
  await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(150);
  (await shown(p)) ? ok('preview ignores "already closed", so reviewers always see it')
                   : bad('preview stayed closed after reload');
  await p.context().close();
}

/* ------------------------------------------------ layout under a hostile theme */
console.log('\n\x1b[1mLayout (hostile theme CSS)\x1b[0m');
for (const [w, h] of [[320, 640], [375, 667], [414, 896], [768, 1024], [1280, 800], [1366, 768], [1920, 1080]]) {
  const p = await open(URL_DRAFT + '?xmas-preview=2026-12-26', '2026-12-17T12:00:00Z', w, h);
  const r = await p.evaluate(() => {
    const card = document.querySelector('#cyg-xmas .cyg-xmas__card').getBoundingClientRect();
    const x = document.querySelector('#cyg-xmas .cyg-xmas__x');
    const xs = getComputedStyle(x);
    const t = getComputedStyle(document.querySelector('#cyg-xmas .cyg-xmas__title'));
    const wide = [...document.querySelectorAll('#cyg-xmas .cyg-xmas__card *')]
      .filter(el => el.getBoundingClientRect().right > card.right + 0.5).map(el => el.className || el.tagName);
    return { cardL: card.left, cardR: card.right, cardT: card.top, cardB: card.bottom, vw: innerWidth, vh: innerHeight,
      xBg: xs.backgroundColor, xUpper: xs.textTransform, xW: x.getBoundingClientRect().width,
      titleUpper: t.textTransform, titleSize: t.fontSize, wide };
  });
  const fits = r.cardL >= 0 && r.cardR <= r.vw && r.cardT >= 0 && r.cardB <= r.vh;
  const clean = r.xUpper === 'none' && r.titleUpper === 'none' && r.xW <= 48 && !/255, 0, 0|238, 0, 0/.test(r.xBg);
  fits && clean && !r.wide.length
    ? ok(`${w}px: fits the screen, nothing overflows, theme styles kept out (title ${r.titleSize})`)
    : bad(`${w}px: fits=${fits} clean=${clean} overflow=${r.wide.join(',')} ${JSON.stringify(r)}`);
  if (w >= 1280) {
    // The poster is taller than a laptop screen: on desktop it is scaled to
    // fit (never below 80%), and only what is left over scrolls.
    await p.waitForTimeout(900);   // web fonts in, fit() re-run
    const s = await p.evaluate(() => { const c = document.querySelector('#cyg-xmas .cyg-xmas__card');
      const r = c.getBoundingClientRect(), wa = document.querySelector('#cyg-xmas .cyg-xmas__wa').getBoundingClientRect();
      return { zoom: +(c.style.zoom || 1), top: r.top, bottom: r.bottom, vh: innerHeight,
        scrolls: c.scrollHeight > c.clientHeight + 1, waBottom: wa.bottom,
        small: parseFloat(getComputedStyle(document.querySelector('#cyg-xmas .cyg-xmas__where')).fontSize) * +(c.style.zoom || 1) }; });
    const inView = s.top >= 0 && s.bottom <= s.vh + 0.5 && s.waBottom <= s.bottom;
    s.zoom >= 0.8 && s.small >= 11 && inView
      ? ok(`${w}×${h}: scaled to ${Math.round(s.zoom * 100)}%, ${s.scrolls ? 'rest scrolls' : 'nothing to scroll'}; WhatsApp in view; smallest text ${s.small.toFixed(1)}px`)
      : bad(`${w}×${h}: ${JSON.stringify(s)}`);
    if (w === 1920 && s.scrolls) bad('1920×1080: should fit without scrolling');
  }
  if (SHOTS) { await p.waitForTimeout(500); await p.screenshot({ path: `.verify/popup-${w}.png` }); }
  await p.context().close();
}

/* ------------------------------------------------ fonts */
// The live theme sets p{font-family:Poppins}; the hostile theme above does the
// same and worse to p and span. Every element must keep the poster's face.
console.log('\n\x1b[1mFonts (theme overrides kept out)\x1b[0m');
{
  const p = await open(URL_DRAFT + '?xmas-preview=2026-12-26', '2026-12-17T12:00:00Z');
  const want = { '.cyg-xmas__title':'Playfair', '.cyg-xmas__lead':'Playfair', '.cyg-xmas__text':'Montserrat',
    '.cyg-xmas__treatments span':'Montserrat', '.cyg-xmas__wa-main':'Montserrat', '.cyg-xmas__wa-num':'Playfair',
    '.cyg-xmas__note':'Montserrat', '.cyg-xmas__note strong':'Montserrat', '.cyg-xmas__h':'Playfair', '.cyg-xmas__hours':'Montserrat',
    '.cyg-xmas__hours strong':'Montserrat', '.cyg-xmas__when strong':'Playfair', '.cyg-xmas__where':'Montserrat',
    '.cyg-xmas__today':'Montserrat', '.cyg-xmas__rota a':'Playfair', '.cyg-xmas__sign span span':'Playfair' };
  const got = await p.evaluate(w => Object.entries(w).map(([sel, face]) => {
    const cs = getComputedStyle(document.querySelector('#cyg-xmas ' + sel));
    return [sel, face, cs.fontFamily.split(',')[0].replace(/"/g, ''), cs.color];
  }), want);
  const wrong = got.filter(([, face, fam]) => !fam.includes(face));
  wrong.length ? bad('theme font leaked in: ' + wrong.map(([s, f, g]) => `${s} is ${g}, want ${f}`).join('; '))
               : ok(`all ${got.length} text styles keep the poster's typefaces under a theme that restyles p and span`);
  const cyan = got.filter(([, , , c]) => c === 'rgb(0, 255, 255)');
  cyan.length ? bad('theme span colour leaked into: ' + cyan.map(x => x[0]).join(', ')) : ok('theme span colours kept out');
  await p.context().close();
}

/* ------------------------------------------------ contrast */
console.log('\n\x1b[1mContrast\x1b[0m');
{
  const p = await open(URL_DRAFT + '?xmas-preview=2026-12-26', '2026-12-17T12:00:00Z');
  const pairs = await p.evaluate(() => {
    const L = c => { const [r, g, b] = c.match(/\d+(\.\d+)?/g).slice(0, 3).map(Number).map(v => {
      v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
    const ratio = (a, b) => { const [x, y] = [L(a), L(b)].sort((m, n) => n - m); return (x + .05) / (y + .05); };
    const bg = el => { for (let n = el; n; n = n.parentElement) { const c = getComputedStyle(n).backgroundColor;
      if (!/rgba\(0, 0, 0, 0\)|transparent/.test(c)) return c; } return 'rgb(255,255,255)'; };
    return [['title', '.cyg-xmas__title'], ['body text', '.cyg-xmas__text'], ['note', '.cyg-xmas__note'],
            ['WhatsApp button', '.cyg-xmas__wa-main'], ['WhatsApp number', '.cyg-xmas__wa-num'], ['WhatsApp sub', '.cyg-xmas__wa-sub'],
            ['practice name', '.cyg-xmas__where'], ['phone number', '.cyg-xmas__rota a'],
            ['on-call label', '.cyg-xmas__today'], ['today row', 'li.is-today .cyg-xmas__where']]
      .map(([n, s]) => { const el = document.querySelector('#cyg-xmas ' + s); const cs = getComputedStyle(el);
        const size = parseFloat(cs.fontSize), large = size >= 24 || (size >= 18.66 && +cs.fontWeight >= 700);
        return [n, ratio(cs.color, bg(el)), large ? 3 : 4.5, size]; });
  });
  for (const [n, r, need, size] of pairs)
    r >= need ? ok(`${n.padEnd(16)} ${r.toFixed(2)}:1 (${size}px, needs ${need})`)
              : bad(`${n} ${r.toFixed(2)}:1 < ${need}`);
  await p.context().close();
}

await browser.close();
console.log(`\n\x1b[1m${fails ? '\x1b[31mFAIL' : '\x1b[32mPASS'}\x1b[0m — ${fails} failure(s)\n`);
process.exit(fails ? 1 : 0);
