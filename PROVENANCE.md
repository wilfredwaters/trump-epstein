# Provenance

Where every input came from, how the output was made, and how to check it. Written December 22, 2026, from the Epstein files app's of December 18, 2026.

## Inputs

| File | What | Made or retrieved | SHA-256 |
|---|---|---|---|
| `data/events.csv` | 44 steps, 1991 – December 17, 2026, written by `tools/events.py`: date as precise as the source gives it, sources (title and link), media (YouTube ids, owners checked by oEmbed), the quote and who said it, and for flight steps a span of log dates. Every link was fetched on Dec 22, 2026; axios, jurist and nytimes refuse scripts (403), and one Washington Post link timed out | Dec 22, 2026 | `8019245c4e3d8ba6037bedfcb69f7d725e095e5b163a9c765ed9d3218de2c53c` |
| `data/flows.csv` | 3 lines: places, evidence tier, meaning, label | Dec 22, 2026 | `0fe114250df191d6f91c31c30ef97d726314358b5e14719096cc446ab545b10b` |
| `data/places.csv` | 34 places: 19 from the Epstein files app, 15 added and geocoded with Nominatim (OpenStreetMap); places the sources do not locate (the Stern studio) are approximate and the note says so | Dec 22, 2026 | `d4e80a10576d7deb15877e6828b27b5412f5c75a9ed33d88b410de54886bf2af` |
| `data/people.csv` | 15 people: role, what is on the record, the answer, and the step with the sources | Dec 22, 2026 | `b7055ddea44d7286a3a5cb3ecdab673bce97e349ebef88c734136e36918adfca` |
| `data/pageants.csv` | 56 pageants Trump owned: name, date (Miss USA by year only, as Wikipedia's edition tables give it), venue, city, country, coordinates (Nominatim) and whether placed at the venue, the town, or not at all (4) | Dec 22, 2026 | `ad57e561b66f5b543d236a9ed7ee3483a380845043d886772c9d7a8c755b75bd` |
| `data/jet.csv` | N550GP's 382 airborne position reports on the three campaign flights of August 10, 2024, plus each end's airport, from adsb.lol's daily archives (ODbL), releases `v2024.08.10-planes-readsb-prod-0` and `v2024.08.11-planes-readsb-prod-0`, file `traces/0f/trace_full_a7000f.json` (SHA-256 `bcee98c48db54405939fb9ae117ee9758ea08dd0935537ff62654a03c0d4f7fe` and `e5dbcc0304f88c70c1a371d91325425d1da3ca07b4c1f02359ba75831c35e12c`). Made by `tools/jet.py`. Longest gap: 19 minutes, Jackson Hole to Aspen | Dec 18, 2026 | `913541189d82a554f919147b0ccc32db66ed8b4708ab75808ecc8ca431a2481a` |
| `data/jet_airports.csv` | Those flights' four airports | Dec 18, 2026 | `373624dd56903c955493aa48346d159fdd8f02fab98413cdb7f639a53fb848d4` |
| `data/flights.csv` | 1,490 flights, one row each: date, aircraft, flight number, airports, and whether Epstein was listed (blank: no passenger list). Made by `tools/flights.py` from `flights.json` in github.com/valinux/flight-logs-explorer, commit fad8620 (no license stated; only facts are taken). `with` holds keys of `figures.csv`; every other passenger is dropped. Corrected from the scans: Ron Burkle is not on flight 139, and GVAL is GVAC, Cape Verde | Dec 18, 2026 | `730f8eab6f56c7eb072cbc1af8e46a14dcbf48f656049c74d974e711b8d3c143` |
| `data/figures.csv` | 26 people on the flights: 24 public figures by field, with role, their answer, what is reported after the 2008 conviction, sources, the spelling the transcription uses, and a portrait from Wikimedia Commons with its credit; and Maxwell and Giuffre | Dec 18, 2026 | `0a194af4f7f26be3d9c01021bcad554e8b71ee5b5c247d8a3863940d1c969944` |
| `data/scans.csv` | For each of their flights, the page of trial exhibit 662-RR and the hours the pilot logged, read by eye from the scans. The links open that page at archive.org (item `epstein-flight-logs-released-in-usa-vs-maxwell`, the same file). Hours not read for 16 of Virginia Giuffre's flights | Dec 18, 2026 | `74304e9a91398543f5274ba5e2dcc73e2cb1332e20dd6febebaaac99060ac783` |
| `data/flights_added.csv` | 26 flights missing from, or incomplete in, that transcription, each with its source: 25 read from the scanned logbook, most from before the transcription starts, and one (Luton to Edinburgh, September 1, 2006) from press reports only. Drawn in the steps about people, not counted in the 1,490 | Dec 18, 2026 | `ab63df9db9d01e8574b3eab900afd1599ffd49552fcb256934735595bfa2c0a0` |
| `data/airports.csv` | 176 airports from OurAirports (public domain); three placed by hand, listed in `tools/flights.py` | Dec 18, 2026 | `7015301f6e1056148eff38f0ead2fd40f5283a3e5892774aa98fd5ecc20117c1` |
| `data/overture.csv` | Overture Maps buildings, release `2026-11-18.0`, within about 250 m of 22 sites (see `tools/fetch_buildings.sql`); not the Palm Beach house (demolished 2021) or the stockade (located after the fetch) | Dec 18, 2026 | `1f903f301f210d025d97256da827a0f92d8cba5d54eaf6416ef3004fabdea8c6` |

Pictures are linked from Wikimedia Commons, not copied: Little Saint James (Navin75, CC BY-SA 2.0), 9 East 71st
Street (Jim.henderson, CC BY-SA 4.0), and the US Marshals Service booking photo of July 8, 2019 (public domain).
Portraits are in `figures.csv`. Credits are under each picture. The photograph of Prince Andrew, Virginia Giuffre and
Ghislaine Maxwell is under copyright, not freely licensed: it is linked, unedited, from Wikipedia, which shows it as fair use.
No freely licensed portrait was found for Thomas Pritzker or Ron Burkle.

## Checks on the flights

- A second transcription, github.com/colinB890/Epstein_Flights, has 1,508 flights and near-equal counts in every year.
  The two may share an origin, so this is a weak check. The scanned pages were compared only for the trips below.
- The log matches the trip to Africa in September 2002 that Bill Clinton's spokesman confirmed.
- Trips with their own step were read against the scanned pilot's logbook, trial exhibit 662-RR
  (https://www.epsteinarchive.org/docs/flight-logs/), pages 18, 24, 27, 37, 43, 45, 59, 62, 74, 78, 80, 93 to 96, 100, 105, 108 and 117. The other flights were not.
- Donald Trump's eight flights match ABC News's list of July 2025, leg by leg. The prosecutor's email dates eight to 1993–96;
  in the logbook seven fall in 1993–95 and the eighth is January 5, 1997.
- Larry Summers's flight of December 21, 2005 is past the end of that logbook: transcription and Harvard Crimson only.
- John Glenn: the logbook gives only the name. Law & Crime's identification and the 1992 donation were read in search results;
  the page itself refuses automated readers (403).
- Counts by person and by weekday are this map's own, from the transcription. A name in a log shows who the pilot wrote down.
- 11 flights use a code that matches no airport, or one that cannot be right (`UNPLACED`); they are counted, not drawn.
- Two flights of January 13, 2001 and 2002 share a number and route: one is probably a misdated copy. Both are kept.

## Checks on this story

- Trump's eight flights: read on the scanned log pages; they match ABC News's list and a federal prosecutor's email of January 2020.
- A flight's "days to the nearest pageant" counts only pageants with a known day (Miss Universe, Miss Teen USA, Miss USA 1997 and 2001).
- A step's "days to his nearest logged flight" counts from the first of the month or year when the source gives only that, and is marked ≈.
- Quotes are as the outlet named under each transcribed them. Stern transcripts are from CBS News and TheWrap (CNN's release); Roll Call's could not be read.
- YouTube owners checked by oEmbed. The View (2006) clip is a user upload of ABC's broadcast and is labeled so.
- People in this story's figures table other than Trump keep their rows only because the flight table references them; no step shows them.

## Sources that could not be read or confirmed

- The Guardian and inkl (refused automated readers): their facts are taken from search summaries, Wikipedia's citations and Mediaite, and attributed to the outlet that published them.
- A Variety link for the 2015 sale pointed to a different article: replaced by CNN Money and CBS News (CNN Money returned 503 to a script).
- Two AOL links returned 404: replaced by BuzzFeed News and theGrio (Katie Johnson's withdrawal) and Wikipedia (Ivanka Trump co-hosting at 15).
- Left out as unconfirmed: that Michael Moore's Fahrenheit 11/9 uses The View clip (the trailer shows his montage; the clip list was not confirmed), and a Substack claim about the Democrats' report.

## Steps

```
duckdb < tools/fetch_buildings.sql      # data/overture.csv (DuckDB; took 1 h 47 min on Dec 18, 2026)
python3 tools/flights.py flights.json airports.csv   # data/flights.csv, data/airports.csv, no passengers
python3 tools/events.py data/events.csv  # data/events.csv, the steps
python3 tools/build.py                   # data.js, with checks on places, dates, kinds, tiers and links
python3 tests/test_build.py              # the build refuses bad rows
```
