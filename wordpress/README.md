# Christmas closure pop-up — cygnethousedentalstudio.co.uk

`christmas-closure-popup.html` is a site-wide pop-up for the practice's
Christmas closure. It is one self-contained snippet (HTML + CSS + JS): no
plugin of its own, no external fonts or scripts, nothing stored but a "closed
it already" flag for the visit.

It **shows itself on a timer**: from **3pm Wed 23 Dec 2026** (the practice's
last hour) until **9am Mon 4 Jan 2027** (reopening) — but only once
`approved` is switched to `true`. Until then the public never sees it; only
the preview link does.

What it does: enquiries go to WhatsApp 07822 002780 with a message already
started; the three on-call practices are click-to-call, and the one on call
today is highlighted automatically. It closes with ×, Esc or a click outside,
and stays closed for the rest of that visit. Two columns on laptops (so the
emergency numbers are never below the fold), one column on phones.

## Install (WordPress, ~10 minutes)

1. **Log in** to `https://cygnethousedentalstudio.co.uk/wp-admin`.
2. **Check for a snippets plugin first** — Plugins → Installed Plugins. If
   *WPCode* or *Code Snippets* is already there, use it. If the site runs
   Elementor Pro, *Elementor → Custom Code* (location `</body> - End`) works
   too. Otherwise: Plugins → Add New → search **WPCode** ("Insert Headers and
   Footers + Custom Code Snippets") → Install → Activate.
3. **Upload the new logo** — Media → Add New → upload the logo from the Slack
   thread → click it → **Copy URL to clipboard**.
4. **Add the snippet** — Code Snippets → **+ Add Snippet** → *Add Your Custom
   Code (New Snippet)* → Code Type **HTML Snippet**.
   - Title: `Christmas closure pop-up 2026`
   - Paste the **whole** of `christmas-closure-popup.html` into the code box.
   - In the `<script>` at the bottom, paste the logo URL between the quotes on
     the `logoUrl:` line. Leave `approved: false` as it is.
   - Insertion: **Auto Insert**, Location **Site Wide Footer**.
   - Switch the snippet to **Active** and **Save Snippet**.

   Active is safe: with `approved: false` the public sees nothing.
5. **Clear the cache** — the caching plugin (WP Rocket / LiteSpeed /
   SiteGround Optimizer…) and Cloudflare if used.
6. **Preview it on the live site**, on a laptop and a phone:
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

## Testing it here

`node tools/verify-popup.mjs --shots` checks the date window, the approval
switch, the preview link, the on-call highlight for every date, the WhatsApp
and phone links, keyboard and closing behaviour, layout at seven screen sizes
inside a deliberately hostile theme stylesheet, and text contrast.
