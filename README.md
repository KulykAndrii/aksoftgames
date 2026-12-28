# A.K. Soft Games

The studio's site: https://kulykandrii.github.io/aksoftgames/ (GitHub Pages from `main`).

One page, `index.html`, with everything inline; `assets/` holds the game icons, short muted gameplay loops
(360 px wide, 8 s) with their posters, the favicon and the share image. A game played sideways gets a phone lying on
its side (`.phone.wide`, a 780×360 loop), as Shadow Walk's card has. When a game goes live in the App Store, swap its
"Coming soon" status for a store button like Space Adventure's.

Store buttons are App Store campaign links, so App Store Connect (App Analytics, Acquisition, Campaigns) counts the
downloads that came from the site: `https://apps.apple.com/app/apple-store/id<app id>?pt=128585058&ct=site&mt=8`
(`pt` is the studio's provider id, `ct` the source; in HTML the `&` is written `&amp;`). The same link with
`ct=youtube` or `ct=instagram` goes in those profiles (the studio left TikTok on 26.11.2026).

A game that is also on Google Play gets a second button, `.btn.play`, linking to its store page with
`&referrer=utm_source%3Dsite`, so the Play Console's acquisition report shows the site as the source.

The page speaks 14 languages. The English is `index.html` itself; the 13 others are `assets/i18n.js`, one entry per
`data-i18n` mark of the page (`data-i18n-html` for a line with markup in it, `data-i18n-of` for "{0} privacy"). The
picker in the bar keeps the visitor's choice in the browser; with none, the page follows the browser's own languages,
and Russian or Belarusian gives English (a studio rule). Google Play links get `&hl=` for the language; the App Store
follows the visitor's own settings. A new line of text needs its mark and its 13 translations, or it stays English.

The same page is the root of the domain, https://kulykandrii.github.io/ (repo `kulykandrii.github.io`, which also holds
`ads.txt` for AdSense). After a change to `index.html`, run `python3 ../kulykandrii.github.io/sync.py` and commit that
repo too, or the two pages drift apart.

Our own browsers are left out of the visit counts: open the site once with `?count=off` (`?count=on` undoes it). A new
web build in `play/` brings back the plain counter, so run `python3 nocount.py` after copying one in.
