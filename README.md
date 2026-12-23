# Trump, Epstein and the Teen Pageants

Donald Trump's eight logged flights with Jeffrey Epstein (April 1993 – January 1997), set against the model contest he
judged (Look of the Year, 1991–92) and the 56 Miss Universe, Miss USA and Miss Teen USA pageants he owned (October
1996 – September 2015); his remarks on tape about women, girls and his daughter; the women who accuse him, with his
denials; the one jury finding (E. Jean Carroll); and what happened to Epstein's circle (Maxwell, Brunel, Casablancas).
On a 3D globe and a timeline, 58 steps, every one with its sources and, where found, a news video. Play the story and
a narrator (synthetic voice) reads each step; pause stops her, and browsing steps by hand is silent. The map's basemap
button (under the down arrow) switches between free basemaps; Esri World Topographic is the default.

Each step's quote shows on the map with its attribution (in the card on phones). The gold circle at Mar-a-Lago counts
Trump's logged flights; pink dots mark each pageant as it is held. Steps of 1991–98 give the days to his nearest
logged flight.

An allegation is not a finding. Trump denies every allegation here and has not been charged with any crime in
connection with Epstein. Accusers are named only where they went public under their own names.

The page engine, flight logs (`data/flights.csv`, `data/scans.csv`, `data/figures.csv`) and jet tracks come from the
Epstein files app (`Told in 1996`); see `PROVENANCE.md`.

Open `index.html` through a local server: `python3 -m http.server 8765 --bind 127.0.0.1`.
Data: `tools/events.py` writes `data/events.csv`; edit the other `data/*.csv`, then `python3 tools/build.py`.
Narration: edit `narration/narration.md` (one `## <step id>` section each), then `python3 tools/narrate.py`
(macOS `say`, voice Ava (Premium)) to remake changed clips in `media/narration/` and `narration.js`.
Tests: `python3 tests/test_build.py`. Phone layout check: `tests/phone.html#<step id>`.

Content warning: sexual abuse, including of minors; suicide.
