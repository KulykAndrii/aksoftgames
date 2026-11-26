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
