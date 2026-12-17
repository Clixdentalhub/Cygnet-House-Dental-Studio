# Christmas closure pop-up — cygnethousedentalstudio.co.uk

`christmas-closure-popup.html` is a site-wide pop-up for the practice's
Christmas closure: the approved poster, rebuilt as a live pop-up so the
WhatsApp and phone numbers can be tapped. It is one self-contained snippet
(HTML + CSS + JS) with the new logo and the poster's pine sprigs embedded, so
there is nothing to upload. The poster's typefaces (Playfair Display,
Montserrat) load from Google Fonts only when the pop-up actually opens; the
only thing stored is a "closed it already" flag for the visit.

It **shows itself on a timer**: from **3pm Wed 23 Dec 2026** (the practice's
last hour) until **9am Mon 4 Jan 2027** (reopening) — but only once
`approved` is switched to `true`. Until then the public never sees it; only
the preview link does.

What it does: enquiries go to WhatsApp 07822 002780 with a message already
started; the three on-call practices are click-to-call, and the one on call
today is highlighted automatically. It closes with ×, Esc or a click outside,
and stays closed for the rest of that visit. It keeps the poster's portrait
layout: on a laptop it is scaled down to fit the screen (never below 80%, so
the small print stays readable) and whatever is left scrolls; on a phone it
is full size and scrolls, like the poster would.

## Install (WordPress, ~10 minutes)

1. **Log in** to `https://cygnethousedentalstudio.co.uk/wp-admin`.
2. **Check for a snippets plugin first** — Plugins → Installed Plugins. If
   *WPCode* or *Code Snippets* is already there, use it. If the site runs
   Elementor Pro, *Elementor → Custom Code* (location `</body> - End`) works
   too. Otherwise: Plugins → Add New → search **WPCode** ("Insert Headers and
   Footers + Custom Code Snippets") → Install → Activate.
3. **Add the snippet** — Code Snippets → **+ Add Snippet** → *Add Your Custom
   Code (New Snippet)* → Code Type **HTML Snippet**.
   - Title: `Christmas closure pop-up 2026`
   - Paste the **whole** of `christmas-closure-popup.html` into the code box.
     Leave `approved: false` as it is.
   - Insertion: **Auto Insert**, Location **Site Wide Footer**.
   - Switch the snippet to **Active** and **Save Snippet**.

   Active is safe: with `approved: false` the public sees nothing.
4. **Clear the cache** — the caching plugin (WP Rocket / LiteSpeed /
   SiteGround Optimizer…) and Cloudflare if used.
5. **Preview it on the live site**, on a laptop and a phone:
   - `https://cygnethousedentalstudio.co.uk/?xmas-preview`
   - `https://cygnethousedentalstudio.co.uk/?xmas-preview=2026-12-31` — a date
     also shows which practice will be highlighted as on call that day.

   Check: WhatsApp opens a chat to 07822 002780 with the message started; each
   on-call number opens the dialler; ×, Esc and clicking outside close it.
   Send Rose the preview link for approval.

## When Rose approves

Edit the snippet → change `approved:     false` to `approved:     true` →
**Update** → clear the cache. It then appears on its own at 3pm on 23 Dec and
disappears at 9am on 4 Jan. Wording changes are plain text in the HTML part of
the snippet — edit, Update, clear the cache.

If approval doesn't come by 23 Dec, nothing goes live: the safe default.

## After 4 January

It hides itself at 9am. Deactivate or delete the snippet whenever convenient.

## If it doesn't appear in preview

- Cache not cleared, or a CDN serving an old page — clear both.
- A "delay JavaScript" optimisation holding the script back: the script tag
  already carries the opt-out attributes for WP Rocket, LiteSpeed and
  Autoptimize; if another optimiser is in use, exclude this snippet there.
- The snippet saved as PHP or text instead of **HTML Snippet**.

## Rebuilding it

The snippet is generated: edit `tools/build-popup.py`, then run
`python3 tools/build-popup.py` from the repo root. Its images live in
`wordpress/assets/` (the logo with its cream background removed, and the two
sprigs cut from the poster). The full-size logo files, transparent and on
cream, are in `brand/`.

## Testing it here

`node tools/verify-popup.mjs --shots` checks the date window, the approval
switch, the preview link, the on-call highlight for every date, the WhatsApp
and phone links, keyboard and closing behaviour, the fit-to-screen scaling, layout at seven
screen sizes
inside a deliberately hostile theme stylesheet, and text contrast.
