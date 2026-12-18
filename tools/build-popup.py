"""Builds wordpress/christmas-closure-popup.html: the approved poster as a live
pop-up, with the logo and pine sprigs embedded so nothing needs uploading.

    python3 tools/build-popup.py            (run from the repo root)

Images come from wordpress/assets/: the logo is Rose's new logo with its cream
background removed; the sprigs are cut from the poster."""
import base64, io, sys

ASSETS = sys.argv[1] if len(sys.argv) > 1 else 'wordpress/assets'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'wordpress/christmas-closure-popup.html'


def uri(name):
    with open(f'{ASSETS}/{name}', 'rb') as f:
        return 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()


LOGO, SPRIG_L, SPRIG_R = uri('popup-logo.webp'), uri('sprig-left.webp'), uri('sprig-right.webp')

HTML = r'''<!-- ==========================================================================
     Cygnet House Dental Studio — Christmas closure pop-up (2026/27)

     HOW TO INSTALL: paste this WHOLE file into WPCode as an "HTML Snippet",
     insert location "Site Wide Footer". The logo and decorations are built
     in, so there is nothing to upload.

     WHAT TO EDIT (all in CONFIG inside the <script> at the bottom):
       approved   false until the wording is approved. While false the pop-up
                  only appears in preview (see below) — never to the public.
       showFrom   3pm Wed 23 Dec 2026 — the practice's last hour.
       showUntil  9am Mon 4 Jan 2027 — the practice reopens.
     Wording, numbers and practice names are plain text in the HTML below.

     PREVIEW on the live site (works whatever the date or approval):
       https://cygnethousedentalstudio.co.uk/?xmas-preview
       https://cygnethousedentalstudio.co.uk/?xmas-preview=2026-12-26
       (a date also highlights whichever practice is on call that day)

     Both ends of the window are GMT, which is UK time in December/January.
     ========================================================================== -->
<div id="cyg-xmas" class="cyg-xmas" hidden>
  <div class="cyg-xmas__backdrop" data-cyg-close></div>
  <div class="cyg-xmas__card" role="dialog" aria-modal="true" aria-labelledby="cyg-xmas-title" tabindex="-1">
    <button type="button" class="cyg-xmas__x" data-cyg-close aria-label="Close">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
    </button>

    <div class="cyg-xmas__top">
      <img class="cyg-xmas__sprig cyg-xmas__sprig--l" src="__SPRIG_L__" alt="" aria-hidden="true">
      <img class="cyg-xmas__logo" src="__LOGO__" alt="Cygnet House Dental Studio" width="120" height="120">
      <img class="cyg-xmas__sprig cyg-xmas__sprig--r" src="__SPRIG_R__" alt="" aria-hidden="true">
    </div>
    <h2 class="cyg-xmas__title" id="cyg-xmas-title">Christmas at Cygnet House</h2>
    <p class="cyg-xmas__treatments"><span>Dental implants</span> <span><i aria-hidden="true">•</i> Composite bonding</span> <span><i aria-hidden="true">•</i> Invisalign</span></p>

    <p class="cyg-xmas__lead">Enquire while we&rsquo;re closed</p>
    <p class="cyg-xmas__text">Send your name and the treatment you&rsquo;re interested&nbsp;in. Our team will follow up with&nbsp;you.</p>
    <!-- Opens WhatsApp with a message already started. Number and message are
         in the two data- attributes; href is the fallback if JS is blocked. -->
    <a class="cyg-xmas__wa" href="https://wa.me/447822002780" target="_blank" rel="noopener"
       data-wa-number="447822002780"
       data-wa-text="Hi Cygnet House Dental Studio, I&rsquo;d like to book a free consultation.&#10;My name is: &#10;Treatment I&rsquo;m interested in: ">
      <span class="cyg-xmas__wa-main">WhatsApp us</span>
      <span class="cyg-xmas__wa-num">07822&nbsp;002780</span>
      <span class="cyg-xmas__wa-sub">For your FREE consultation</span>
    </a>
    <p class="cyg-xmas__note">Treatment enquiries only &mdash; <strong>not for emergencies</strong></p>

    <hr class="cyg-xmas__rule">
    <p class="cyg-xmas__h">Christmas opening hours</p>
    <p class="cyg-xmas__hours">Closing: <strong>3pm, Wednesday 23 December 2026</strong><br>Reopening: <strong>Monday 4 January 2027</strong></p>

    <hr class="cyg-xmas__rule">
    <p class="cyg-xmas__lead">Need urgent dental care?</p>
    <p class="cyg-xmas__text">Please call the on-call practice for your&nbsp;date:</p>
    <!-- data-from / data-to are UK dates, inclusive. The row for today gets an
         "On call today" label automatically. -->
    <ul class="cyg-xmas__rota">
      <li data-from="2026-12-24" data-to="2026-12-29">
        <span class="cyg-xmas__when"><strong>24&ndash;29 December</strong><span class="cyg-xmas__where">The Private Dental Centre</span></span>
        <a href="tel:+447554891670" aria-label="Call The Private Dental Centre on 07554 891670">07554&nbsp;891670</a>
      </li>
      <li data-from="2026-12-30" data-to="2027-01-01">
        <span class="cyg-xmas__when"><strong>30 December&ndash;1 January</strong><span class="cyg-xmas__where">Stressless Dental Centre</span></span>
        <a href="tel:+447767078762" aria-label="Call Stressless Dental Centre on 07767 078762">07767&nbsp;078762</a>
      </li>
      <li data-from="2027-01-02" data-to="2027-01-03">
        <span class="cyg-xmas__when"><strong>2&ndash;3 January</strong><span class="cyg-xmas__where">Broadbank Dental</span></span>
        <a href="tel:+447740411976" aria-label="Call Broadbank Dental on 07740 411976">07740&nbsp;411976</a>
      </li>
    </ul>

    <p class="cyg-xmas__sign"><span><span>Wishing you a merry Christmas</span> <span>&amp; a happy New Year</span></span></p>
  </div>
</div>

<style>
/* Everything is scoped to #cyg-xmas and sized in px, so the theme's own
   styles and root font size cannot reach in and rearrange it. Colours are
   sampled from the approved poster and the new logo. */
#cyg-xmas, #cyg-xmas *{box-sizing:border-box}
#cyg-xmas[hidden]{display:none !important}
#cyg-xmas{
  --cx-cream:#FDF8F0; --cx-ink:#1E1915; --cx-ink-2:#3A322C; --cx-rule:#97A092;
  --cx-sage:#7F9270; --cx-sage-hover:#738665; --cx-sage-deep:#5B6E50; --cx-tint:#F2F0E4;
  --cx-serif:"Playfair Display",Georgia,"Times New Roman",serif;
  --cx-sans:"Montserrat","Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;
  position:fixed; inset:0; z-index:2147483000;
  display:flex; align-items:center; justify-content:center; padding:12px;
}
#cyg-xmas h2, #cyg-xmas p, #cyg-xmas ul, #cyg-xmas li, #cyg-xmas hr, #cyg-xmas img{
  margin:0; padding:0; border:0; text-transform:none; letter-spacing:normal;
  text-shadow:none; background:none; float:none; box-shadow:none;
}
/* The live theme's CSS reset puts font-family:Poppins on almost every element
(div, p, span, ul, li…), which beats plain inheritance. Pin every element
inside the pop-up back to its own fonts; the class rules below then choose
serif or sans per element. */
#cyg-xmas *{font-family:inherit}
#cyg-xmas p, #cyg-xmas span, #cyg-xmas strong, #cyg-xmas i, #cyg-xmas ul, #cyg-xmas li, #cyg-xmas h2{font-weight:inherit; color:inherit}
#cyg-xmas strong{font-weight:700}
#cyg-xmas a, #cyg-xmas button{all:unset; box-sizing:border-box; cursor:pointer}
#cyg-xmas a:focus-visible, #cyg-xmas button:focus-visible{outline:3px solid var(--cx-ink); outline-offset:3px; border-radius:6px}

#cyg-xmas .cyg-xmas__backdrop{position:absolute; inset:0; background:rgba(30,25,21,.6)}
#cyg-xmas .cyg-xmas__card:focus{outline:none}
#cyg-xmas .cyg-xmas__card{
  position:relative; width:100%; max-width:600px; max-height:calc(100% - 8px);
  overflow-y:auto; overscroll-behavior:contain;
  background:var(--cx-cream); color:var(--cx-ink);
  border-radius:14px; box-shadow:0 24px 64px rgba(20,14,10,.4);
  padding:26px 38px 26px; text-align:center;
  font-family:var(--cx-sans); font-size:16px; line-height:1.5;
  /* Playfair's default figures are old-style (7s and 8s drop below the
     line). The poster uses full-height ones, which also read better as
     phone numbers; equal-width digits keep the rota's dividers aligned. */
  font-variant-numeric:lining-nums tabular-nums;
}
#cyg-xmas .cyg-xmas__x{
  position:absolute; top:10px; right:10px; z-index:2; width:40px; height:40px;
  display:flex; align-items:center; justify-content:center;
  border-radius:50%; color:var(--cx-ink); background:rgba(253,248,240,.92);
}
#cyg-xmas .cyg-xmas__x:hover{background:var(--cx-tint)}

#cyg-xmas .cyg-xmas__top{position:relative; height:118px; margin-bottom:6px}
#cyg-xmas .cyg-xmas__logo{display:block; width:118px; height:118px; margin:0 auto}
#cyg-xmas .cyg-xmas__sprig{position:absolute; top:6px; width:118px; height:auto; pointer-events:none}
#cyg-xmas .cyg-xmas__sprig--l{left:-14px}
#cyg-xmas .cyg-xmas__sprig--r{right:14px}

#cyg-xmas .cyg-xmas__title{
  font-family:var(--cx-serif); font-weight:400; font-size:42px; line-height:1.12; color:var(--cx-ink);
  padding-bottom:12px; margin-bottom:12px; border-bottom:1px solid var(--cx-rule); text-wrap:balance;
}
#cyg-xmas .cyg-xmas__treatments{font-weight:700; font-size:15px; letter-spacing:.02em; color:var(--cx-ink); margin-bottom:10px; text-wrap:balance}
#cyg-xmas .cyg-xmas__treatments > span{white-space:nowrap}
#cyg-xmas .cyg-xmas__treatments i{font-style:normal; padding:0 6px}
#cyg-xmas .cyg-xmas__lead{font-family:var(--cx-serif); font-style:italic; font-weight:400; font-size:40px; line-height:1.15; color:var(--cx-ink); margin-bottom:6px; text-wrap:balance}
#cyg-xmas .cyg-xmas__text{font-size:15px; letter-spacing:.03em; color:var(--cx-ink-2); margin-bottom:12px; text-wrap:balance}

#cyg-xmas .cyg-xmas__wa{
  display:flex; flex-direction:column; align-items:center; width:100%;
  padding:10px 18px 12px; background:var(--cx-sage); color:#fff; text-decoration:none;
  transition:background .15s;
}
#cyg-xmas .cyg-xmas__wa:hover{background:var(--cx-sage-hover)}
#cyg-xmas .cyg-xmas__wa-main, #cyg-xmas .cyg-xmas__wa-sub{font-family:var(--cx-sans); font-weight:700; font-size:22px; line-height:1.3}
#cyg-xmas .cyg-xmas__wa-num{font-family:var(--cx-serif); font-weight:700; font-size:46px; line-height:1.05; letter-spacing:.01em; margin:2px 0}
#cyg-xmas .cyg-xmas__note{font-size:14px; letter-spacing:.02em; color:var(--cx-ink-2); margin-top:8px}
#cyg-xmas .cyg-xmas__note strong{color:var(--cx-ink); white-space:nowrap}

#cyg-xmas .cyg-xmas__rule{height:1px; background:var(--cx-rule); margin:14px 0}
#cyg-xmas .cyg-xmas__h{font-family:var(--cx-serif); font-weight:400; font-size:32px; line-height:1.15; color:var(--cx-ink); margin-bottom:4px}
#cyg-xmas .cyg-xmas__hours{font-size:16px; line-height:1.45; color:var(--cx-ink-2)}
#cyg-xmas .cyg-xmas__hours strong{color:var(--cx-ink)}

#cyg-xmas .cyg-xmas__rota{list-style:none; text-align:left; margin-top:2px}
#cyg-xmas .cyg-xmas__rota li{display:grid; grid-template-columns:1fr auto; align-items:center; gap:4px 0; padding:8px 8px}
#cyg-xmas .cyg-xmas__rota li + li{border-top:1px solid var(--cx-rule)}
#cyg-xmas .cyg-xmas__rota li.is-today{background:var(--cx-tint); border-radius:8px}
#cyg-xmas .cyg-xmas__when{display:flex; flex-direction:column; padding-right:18px}
#cyg-xmas .cyg-xmas__when strong{font-family:var(--cx-serif); font-weight:700; font-size:21px; line-height:1.2; color:var(--cx-ink)}
#cyg-xmas .cyg-xmas__where{font-size:14px; letter-spacing:.02em; color:var(--cx-ink-2)}
#cyg-xmas .cyg-xmas__today{
  display:inline-block; align-self:flex-start; margin-top:4px; padding:2px 9px; border-radius:999px;
  background:var(--cx-sage-deep); color:#fff; font-size:12px; font-weight:700; line-height:1.4;
}
#cyg-xmas .cyg-xmas__rota a{
  font-family:var(--cx-serif); font-weight:700; font-size:28px; line-height:1.1; color:var(--cx-ink);
  white-space:nowrap; border-left:1px solid var(--cx-rule); padding:6px 0 6px 22px;
  text-decoration:underline; text-decoration-color:transparent; text-underline-offset:5px; transition:text-decoration-color .15s;
}
#cyg-xmas .cyg-xmas__rota a:hover{text-decoration-color:var(--cx-rule)}
#cyg-xmas .cyg-xmas__sign{
  display:flex; align-items:center; gap:14px; margin-top:12px;
  font-family:var(--cx-serif); font-style:italic; font-size:20px; line-height:1.3; color:var(--cx-ink);
}
#cyg-xmas .cyg-xmas__sign > span > span{white-space:nowrap}
#cyg-xmas .cyg-xmas__sign::before, #cyg-xmas .cyg-xmas__sign::after{content:""; flex:1; min-width:16px; height:1px; background:var(--cx-rule)}

@media (max-width:520px){
  #cyg-xmas .cyg-xmas__card{padding:20px 18px 22px}
  #cyg-xmas .cyg-xmas__top{height:84px}
  #cyg-xmas .cyg-xmas__logo{width:84px; height:84px}
  #cyg-xmas .cyg-xmas__sprig{width:76px; top:4px}
  #cyg-xmas .cyg-xmas__sprig--l{left:-8px}
  #cyg-xmas .cyg-xmas__sprig--r{right:30px}
  #cyg-xmas .cyg-xmas__title{font-size:31px}
  /* Bullets can't avoid starting or ending a wrapped line, so on phones the
     three treatments become small outlined labels that wrap cleanly. */
  #cyg-xmas .cyg-xmas__treatments{display:flex; flex-wrap:wrap; justify-content:center; gap:6px; font-size:13px}
  #cyg-xmas .cyg-xmas__treatments i{display:none}
  #cyg-xmas .cyg-xmas__treatments > span{border:1px solid var(--cx-rule); border-radius:999px; padding:2px 10px}
  #cyg-xmas .cyg-xmas__lead{font-size:30px}
  #cyg-xmas .cyg-xmas__wa-main, #cyg-xmas .cyg-xmas__wa-sub{font-size:19px}
  #cyg-xmas .cyg-xmas__wa-num{font-size:36px}
  #cyg-xmas .cyg-xmas__h{font-size:27px}
  #cyg-xmas .cyg-xmas__hours strong{display:block}
  #cyg-xmas .cyg-xmas__hours br{display:none}
  #cyg-xmas .cyg-xmas__rota li{grid-template-columns:1fr}
  #cyg-xmas .cyg-xmas__rota a{border-left:0; padding:4px 0 2px; font-size:26px; justify-self:start}
  #cyg-xmas .cyg-xmas__sign{font-size:18px; gap:10px}
}
@media (prefers-reduced-motion:no-preference){
  #cyg-xmas .cyg-xmas__backdrop{animation:cyg-xmas-fade .25s ease-out}
  #cyg-xmas .cyg-xmas__card{animation:cyg-xmas-rise .3s cubic-bezier(.2,.8,.2,1)}
  @keyframes cyg-xmas-fade{from{opacity:0}}
  @keyframes cyg-xmas-rise{from{opacity:0; transform:translateY(16px)}}
}
</style>

<!-- The attributes stop caching/optimisation plugins (WP Rocket, LiteSpeed,
     Autoptimize) from delaying this script until the visitor moves the mouse. -->
<script data-no-optimize="1" data-no-defer="1" data-cfasync="false" nowprocket>
(function () {
  var CONFIG = {
    approved:     true,                     // approved by the practice, 18 Dec 2026
    showFrom:     '2026-12-23T15:00:00Z',   // 3pm Wed 23 Dec (GMT = UK time)
    showUntil:    '2027-01-04T09:00:00Z',   // 9am Mon 4 Jan, practice reopens
    previewParam: 'xmas-preview'
  };
  /* The poster's typefaces. Requested only when the pop-up actually opens,
     so the rest of the year the site loads nothing extra. */
  var FONTS = 'https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&family=Playfair+Display:ital,wght@0,400;0,700;1,400&display=swap';

  var root = document.getElementById('cyg-xmas');
  if (!root) return;
  var card = root.querySelector('.cyg-xmas__card');

  var match = new RegExp('[?&]' + CONFIG.previewParam + '(?:=([^&]*))?(?:&|$)').exec(location.search);
  var preview = !!match;
  var KEY = 'cygXmasDismissed';
  var dismissed = false;
  try { dismissed = sessionStorage.getItem(KEY) === '1'; } catch (e) {}
  var now = Date.now();
  var inWindow = now >= Date.parse(CONFIG.showFrom) && now < Date.parse(CONFIG.showUntil);
  if (!preview && !(CONFIG.approved && inWindow && !dismissed)) return;

  if (!document.querySelector('link[data-cyg-xmas-fonts]')) {
    var fl = document.createElement('link');
    fl.rel = 'stylesheet'; fl.href = FONTS; fl.setAttribute('data-cyg-xmas-fonts', '');
    fl.onload = function () { if (document.fonts) document.fonts.ready.then(function () { fit(); }); };
    document.head.appendChild(fl);
  }

  root.querySelectorAll('[data-wa-number]').forEach(function (a) {
    a.href = 'https://wa.me/' + a.getAttribute('data-wa-number') +
             '?text=' + encodeURIComponent(a.getAttribute('data-wa-text') || '');
  });

  /* Highlight today's on-call practice. "Today" is the UK date, whatever the
     visitor's own time zone; a preview date (?xmas-preview=2026-12-26) stands
     in for it so each row can be checked before the day. */
  var today = (match && /^\d{4}-\d{2}-\d{2}$/.test(match[1] || '')) ? match[1] : null;
  if (!today) {
    try { today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/London' }).format(new Date()); }
    catch (e) { today = new Date().toISOString().slice(0, 10); }
  }
  root.querySelectorAll('.cyg-xmas__rota li').forEach(function (li) {
    if (today >= li.getAttribute('data-from') && today <= li.getAttribute('data-to')) {
      li.classList.add('is-today');
      var tag = document.createElement('span');
      tag.className = 'cyg-xmas__today';
      tag.textContent = 'On call today';
      li.querySelector('.cyg-xmas__when').appendChild(tag);
    }
  });

  /* The poster is portrait and a laptop screen is landscape. On desktop the
     card is scaled down to fit, keeping the design intact, but never below
     80% so the small print stays readable; whatever is left then scrolls.
     Phones keep the natural size and scroll, like the poster would. */
  var MIN_ZOOM = 0.8;
  function fit() {
    card.style.zoom = '';
    card.style.maxHeight = '';
    if (root.hidden || window.innerWidth < 700) return;
    var avail = root.clientHeight - 24;
    var need = card.scrollHeight;
    if (need <= avail) return;
    var z = Math.max(MIN_ZOOM, avail / need);
    card.style.zoom = z;
    card.style.maxHeight = (avail / z) + 'px';   // lengths on a zoomed element are scaled by it
  }

  var lastFocus = null, prevOverflow = '';
  function focusables() {
    return Array.prototype.slice.call(card.querySelectorAll('a[href], button'))
      .filter(function (el) { return el.offsetParent !== null; });
  }
  function onKey(e) {
    if (e.key === 'Escape') { close(); return; }
    if (e.key !== 'Tab') return;
    var f = focusables(); if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (document.activeElement === card) { e.preventDefault(); (e.shiftKey ? last : first).focus(); return; }
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
  function open() {
    lastFocus = document.activeElement;
    prevOverflow = document.documentElement.style.overflow;
    document.documentElement.style.overflow = 'hidden';
    root.hidden = false;
    document.addEventListener('keydown', onKey);
    card.focus();   // the dialog itself; the × ring appears only once someone tabs
    fit();
    window.addEventListener('resize', fit);
  }
  function close() {
    root.hidden = true;
    document.documentElement.style.overflow = prevOverflow;
    document.removeEventListener('keydown', onKey);
    window.removeEventListener('resize', fit);
    try { sessionStorage.setItem(KEY, '1'); } catch (e) {}   // once per visit
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  root.querySelectorAll('[data-cyg-close]').forEach(function (el) {
    el.addEventListener('click', close);
  });
  open();
})();
</script>
'''

HTML = HTML.replace('__LOGO__', LOGO).replace('__SPRIG_L__', SPRIG_L).replace('__SPRIG_R__', SPRIG_R)
with io.open(OUT, 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f'wrote {OUT}: {len(HTML)//1024} KB')
