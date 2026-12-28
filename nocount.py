#!/usr/bin/env python3
"""Let our own browsers opt out of the visit counter. Safe to run again, and needed after a new web build.

Open any studio page that has the plain counter with ?count=off once (?count=on undoes it)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLAG = 'localStorage.getItem("ak.nocount")'

# Pages with a plain <script> tag: replace it with a loader that also reads ?count=off / ?count=on.
TAG = re.compile(r"""<script defer src="https://static\.cloudflareinsights\.com/beacon\.min\.js" data-cf-beacon='(\{[^']*\})'></script>""")
LOADER = """<script>
    (function () {
      var off = false;
      try {
        var ask = new URLSearchParams(location.search).get("count");
        if (ask === "off") { localStorage.setItem("ak.nocount", "1"); alert("Visits from this browser are no longer counted."); }
        if (ask === "on") { localStorage.removeItem("ak.nocount"); alert("Visits from this browser are counted again."); }
        off = !!localStorage.getItem("ak.nocount");
      } catch (e) {}
      if (off) return;
      var beacon = document.createElement("script");
      beacon.defer = true;
      beacon.src = "https://static.cloudflareinsights.com/beacon.min.js";
      beacon.setAttribute("data-cf-beacon", '%s');
      document.body.appendChild(beacon);
    })();
  </script>"""

# Web game pages build the tag in script under `if (site) {`.
GAME = re.compile(r'if \(site\) \{(\s*var beacon = document\.createElement)')
GUARD = 'var nocount = false;\n  try { nocount = !!' + FLAG + '; } catch (e) {}\n  if (site && !nocount) {'

for page in sorted(HERE.rglob("*.html")):
    text = page.read_text(encoding="utf-8")
    if "cloudflareinsights" not in text:
        continue
    new = TAG.sub(lambda m: LOADER % m.group(1), text)
    new = GAME.sub(lambda m: GUARD + m.group(1), new)
    name = page.relative_to(HERE)
    if new != text:
        page.write_text(new, encoding="utf-8")
        print("patched", name)
    elif "ak.nocount" not in text:
        raise SystemExit(f"{name}: has the counter but no known form of it")
