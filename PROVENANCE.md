# Provenance

Where every input came from, how the output was made, and how to check it. Written December 22, 2026, from the Epstein files app's of December 18, 2026.

## Inputs

| File | What | Made or retrieved | SHA-256 |
|---|---|---|---|
| `data/events.csv` | 58 steps, 1991 – December 17, 2026, written by `tools/events.py`: date as precise as the source gives it, sources (title and link), media (YouTube ids, owners checked by oEmbed), the quote and who said it, and for flight steps a span of log dates. Every link was fetched on Dec 22, 2026 and its page title compared with its label; axios, jurist, nytimes, CBS News and theGrio refuse scripts, and Washington Post links timed out | Dec 22, 2026 | `08a5a5bab79a6a40202b40c2453ab03523ebbfa1ea6b5f76edfa65ec13e9bf4f` |
| `data/flows.csv` | 3 lines: places, evidence tier, meaning, label | Dec 22, 2026 | `0fe114250df191d6f91c31c30ef97d726314358b5e14719096cc446ab545b10b` |
| `data/places.csv` | 40 places: 19 from the Epstein files app, 21 added and geocoded with Nominatim (OpenStreetMap); places the sources do not locate (the Stern studio, the Atlantic City casino) are approximate and the note says so | Dec 22, 2026 | `48e4dc5b476b7c96cf79b4abd901322db02194bf91b711d3d9f4dbcffc4e4ee0` |
| `data/people.csv` | 18 people: role, what is on the record, the answer, and the step with the sources | Dec 22, 2026 | `8ef46b7ccc2ca09a6ba64d7ea5bd4d829b55ecaba7bdd2a7f3b32d64610fa4f8` |
| `data/pageants.csv` | 56 pageants Trump owned: name, day, venue, city, country, coordinates, placement, contestants and contestants under 18. Days and venues from each edition's Wikipedia page or the Miss Teen USA editions table (merged cells read by hand); venues geocoded with Nominatim. Under 18: counted from the age column of Wikipedia's contestant tables, which exists for Miss Teen USA 2007, 2009, 2011, 2014 and 2015 only (blank otherwise); Miss USA and Miss Universe are 0 by their 18-or-older rule, confirmed where tables list ages (Miss USA 2000, 2008–15; Miss Universe 1998, 1999, 2010). Miss USA contestants: 51 (one per state and DC) | Dec 22, 2026 | `613af7670159eaed7b80b94e5b608070bbb86ebcb6d93d187055e13e6a25a365` |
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

- Stern players (Dec 22, 2026): CNN Business's upload "Donald Trump's crude talk on The Howard Stern Show" (kikTv0I8XVw, Oct 8, 2016) and CNN's Feyerick report (DsOVVqubBus, Oct 11, 2016). Start times set from YouTube's captions and a faster-whisper transcript: the 2004 exchange at 0:04, the backstage passage at 1:40, the 2004 and 2006 Ivanka comments at 0:33 of the report.
- Fahrenheit 11/9: both official trailers transcribed; neither has the Ivanka sequence, and no clip of it from the film's makers or distributors was found, so no start time is set.
- Birthday letter image: `media/birthday-letter-HOUSE_OVERSIGHT_000165.jpg`, page 165 of the committee's 238-page release of the birthday book ("Request No. 1", as PBS NewsHour hosts it), rendered at 200 dpi from the 300 dpi bitonal scan. SHA-256 b1411386401ebeedf53578f87fa1392197ee93a75324ce3975b2441ac29448c6.
- Media on every step (Dec 22, 2026): YouTube owners checked by oEmbed; quote videos start where the quote is spoken, found in YouTube's captions (Wendy Williams 28:46, ET 0:08, The View 1:00, Access Hollywood 0:28, AP 'not a fan' 1:32, 'wish her well' 0:12). Flight-log pages shown from the Internet Archive's page images. Frames (`page`) used only where the site allows framing: the House Judiciary report PDF, New York magazine, The Boston Globe. Broadcasts uploaded by YouTube users (Look of the Year 1991, Miss Teen USA 1997, Miss USA 2000, The View 2006) are labeled as such.
- Fahrenheit 11/9: no licensed full film on YouTube. Wil chose a user upload (xk2nNiFBp5s) from 20:53; its captions confirm the Ivanka sequence at about 21:17–23:00. Its uploader blocks embedding, as do the other full uploads checked (DcgEG8XdiX4, JEjU-X57Wrc, 3LSnahdInnQ, jqhdUvRXKuo), so it opens on YouTube.
- Bush and O'Dell hosting years: read from each Miss USA and Miss Universe edition page's presenters field, 2003–09.
- American Dream 1993 ages: no contestant count or ages are published. The House Judiciary Democrats' staff report (October 2026, p. 16, note 48) gives the eligible range as 16 to 22, with some contestants older; the chart shows the eligible ages, not contestants.
- Child and adult bars: drawn from `data/pageants.csv`; striped where no ages are published.

- Trump's eight flights: read on the scanned log pages; they match ABC News's list and a federal prosecutor's email of January 2020.
- A flight's "days to the nearest pageant" counts only pageants with a known day (Miss Universe, Miss Teen USA, Miss USA 1997 and 2001).
- A step's "days to his nearest logged flight" counts from the first of the month or year when the source gives only that, and is marked ≈.
- Quotes are as the outlet named under each transcribed them. Stern transcripts are from CBS News and TheWrap (CNN's release); Roll Call's could not be read.
- YouTube owners checked by oEmbed. The View (2006) clip is a user upload of ABC's broadcast and is labeled so.
- People in this story's figures table other than Trump keep their rows only because the flight table references them; no step shows them.

- Epstein as a judge: only George Houraney's account to Reuters (Nov 2026), read through The Times of Israel's reprint and Raw Story; Reuters itself was not read. Reuters ties it to the 1996 American Dream pageant in the Bahamas and calls that a Trump–Houraney partnership; the Boston Globe (2016) says the partnership collapsed after the 1993 pageant. In 2019 Houraney told The New York Times he had 'pretty much had to ban Jeff from my events' (via Slate). Houraney sued Trump (1995; settled 1997). '2 to 3 percent' is 1 or 2 of 59 or 60 contests (Look of the Year 1991 and 1992, American Dream 1993 and perhaps 1996, 56 owned pageants).
- The party with only Trump and Epstein as guests rests on Houraney's account; its date is 1992 in some reports and January 1993 in Wikipedia (citing The Telegraph). The app uses January 1993 and shows both.

- Steve Siebold's TikTok: date and title from TikTok's page data (posted December 24, 2025, 81 seconds); TikTok publishes no captions for it. The transcript was made from the video, downloaded with yt-dlp on December 22, 2026 (5.2 MB; not kept in the repo), by faster-whisper's small.en model run locally, and checked against Raw Story's quotes, which match. Billy Bush and Nancy O'Dell's hosting years are from the Miss USA editions' Wikipedia pages. His claim to have judged Miss USA or Miss Teen USA was not confirmed by any source found. TikTok's embedded player would not play it, so the app links out.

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

- No paywalled embeds (Wil, Dec 23, 2026). The Boston Globe and New York magazine iframes were replaced: the 1993 party and 2002 quote steps play MSNBC All In (July 18, 2019) at 2:45 and 2:25; the 1993 party and Bahamas steps embed Wikipedia's account of the Houraney partnership. Reuters' pageant-judge report has no free embeddable copy (Times of Israel and Raw Story refuse framing); it stays linked in the sources.

- Look of the Year split into 1991 and 1992 stops (Wil, Dec 23, 2026: a stop for each contest with children that Trump attended). Sources: The Guardian, Mar 14, 2020, read through its Reader Supported News reprint because the Guardian refuses scripted fetches; and the 1992 broadcast (YouTube sIq57XvxKfg, a user upload), whose captions give 16 contestants' self-stated ages, 14 under 18, and announce the winner as 14.
- Trump's attendance at Miss Teen USA 1999–2015 was searched: captions of 21 uploaded broadcasts (1998–2015), Wikipedia's edition pages, KSLA's Shreveport archive and news search. None places him in the room; the 2013 host says 'if Donald Trump was here in the room'. Getty's photo captions could not be read (403). So no stops were added for those years.
- Email image: `media/epstein-email-2011-04-02-oversight.jpg`, page 1 of House Oversight Democrats' `3-emails_redacted.pdf` (SHA-256 2f9271261f62214cf04bd2c93f22aaf6e41f0bee38a5b1fa852ad7c0ee8034fe), rendered at 200 dpi and cropped. Image SHA-256 8935393286952c8343485c8bb3b35d6931753cc851d50d6b5d1efedc5d677b97. The victim's name is redacted in the original.

- Article frames (`read`, Wil, Dec 23, 2026): 43 stops show the most authoritative free text coverage that allows framing, below the sources. Each link was checked for status, framing headers (X-Frame-Options, frame-ancestors) and page title. Order of preference: NPR, CBS News, ABC News, then others. NYT and WSJ refuse framing (NYT sends X-Frame-Options: DENY), so gift links cannot be framed; Boston.com's NYT reprint now carries a subscription offer and was not used. AP, Reuters, BBC, PBS, NBC News and CNBC also refuse framing. No free, frameable coverage was found for: Look of the Year 1992, the 1993 Mar-a-Lago party, American Dream 1993 and 1996, the 1996 purchase, Teen USA 1998, Wendy Williams, Fahrenheit 11/9, Brunel's arrest, Siebold.
- Siebold's card shows his transcript first and open, then the TikTok, then his background (`lead='transcript'`, Wil, Dec 23, 2026).
- Gift links: made by Wil from his own NYT and WSJ accounts; they may lapse. First: the NYT investigation of Dec 18, 2025 ("Don's best friend" stop); the NYT and the WSJ on the veto override, Dec 17, 2026; the WSJ on the files' account of getting Trump's birthday letter, and on the dismissal of Trump's suit against its publisher; the WSJ on the incident behind Epstein's Mar-a-Lago spa ban (spa stop); the WSJ on the Supreme Court declining Trump's appeal of the Carroll sex-abuse verdict (Carroll stop); the NYT of Aug 17, 1997, on Ivanka Trump's modeling start (Look of the Year 1991 stop); the NYT of May 15, 2016, on Trump's conduct with women, with Harth and Taggart (Harth and Miss USA 1997 stops).
- Gift links, second batch (Dec 23, 2026): 18 more, made by Wil for the articles in `gift-links-todo.md`, found through Wikipedia's citations. 23 stops now carry 29 gift links.
- Miss Teen USA stops for 2007, 2009, 2011, 2014 and 2015 (Wil, Dec 23, 2026): the five Trump-owned years whose contestant ages are published (Wikipedia's contestant tables; counts match `data/pageants.csv`). Places: Pasadena Civic Auditorium and Atlantis Paradise Island, coordinates as in `data/pageants.csv`. Broadcast lines from YouTube captions (2009, 2011) or a faster-whisper machine transcript (2007 opening, 2015). Winners' ages: Fox News (2007, 2015), the Miss Universe Organization's PR Newswire releases (2011, 2014, 2015), Wikipedia (2009). Attendance: no record found places Trump at any of the five; captions of the 2009, 2011 and 2014 broadcasts and the first ten minutes of 2007 and 2015 were searched. The other 12 Trump-owned Miss Teen USA years stay as map dots only: no published ages.
- Gift links shown as article cards (Wil, Dec 23, 2026): masthead, date, the article's own headline, a FREE badge; placed under the step text, oldest first. Headlines and WSJ dates read from each article page in Wil's Chrome, one page about every 30 seconds (Dec 23, 2026); 12 labels that were descriptions were replaced with the real headlines. WSJ dates are the publication time converted to US Eastern.
- Siebold video copy (Wil, Dec 23, 2026): `media/siebold-tiktok-2025-12.mp4`, downloaded with yt-dlp from his TikTok post 7587471680574950711 (@speakerstevesiebold), TikTok's H.264 720p rendition with AAC sound, 81.5 s, 6.7 MB, SHA-256 d5296efe3d4a0907c8d37cd00d948e3d33af65ec08175c9968b1004a7c964208. Audio checked against the card's transcript. It plays in the card only when tapped; a link to the original stays under it. Hosting a copy republishes his video: Wil to decide before publishing.
- Pageant spine (Wil, Dec 23, 2026): retitled "Trump, Epstein and the Teen Pageants". The story is built around 10 chapters, the contests on record with girls in them or open to girls under 18 that Trump judged, hosted or owned: Look of the Year 1991 and 1992; American Dream 1993 (open to 16- to 22-year-olds, House Judiciary Democrats' report); Miss Teen USA 1997, 1998, 2007, 2009, 2011, 2014, 2015. American Dream 1996 is not a chapter: no ages or age rules are published for it. Every other step carries a "Pageant thread" line: a link stated on its own card where the record ties it to a chapter, otherwise the time since the last chapter. The narration follows the same chapters.
- Opening video (Wil, Dec 23, 2026, overriding the no-autoplay rule for this one video): Siebold's TikTok plays muted on the opening screen, with captions, `media/siebold-tiktok-2025-12.vtt`: the card's checked transcript, timed with faster-whisper word timestamps (224 of 225 words matched). Sound comes on with a tap; the story starts when the video ends.
- Ending, chapter bar, pageant dots (Wil, Dec 23, 2026): the closing summary returns to Siebold's video and states what the record shows, each point from the steps' own sources; Trump is on site at 4 of the 10 chapters (Look of the Year 1991, 1992; American Dream 1993, where he socialized with contestants, Boston Globe; Miss Teen USA 1997). The current chapter stays at the top of the right panel on every step. Pageant dots are amber where girls under 18 compete (bright where the count is published), pink where all are adults; hovering shows every pageant at that spot, latest first, those with children highlighted with their bar. Still frame `media/siebold-tiktok-2025-12.jpg`: the video's frame at 1 s.
- Miss Teen USA 2007 and 2009 broadcasts: YouTube refuses them in an embedded player ("This video is unavailable", checked in Chrome Dec 23, 2026), so they open on YouTube; 2011, 2014 and 2015 play in the card. The closing card has no video (Wil, Dec 23, 2026). The narration's ending follows the closing card's five points.
- Video audit (Dec 23, 2026): all 50 YouTube videos loaded in the app page in Chrome through YouTube's player API (muted autoplay, error events). 48 play. Two return error 150 (the uploader blocks embedding) and now open on YouTube: Look of the Year 1992 (sIq57XvxKfg, at 32:35) and Miss USA 2000 (4e1x1uOEYFk).

- 2026-12-23: End view reframed on the contests with children on record (Plaza 1992, Pasadena 2007, Atlantis 2009–15), with a card at each giving the share under 18. Places with no published ages get no card. Chapter dropdown in the panel bar; chapter list on the opening screen.
- 2026-12-23: media/truth-2024-01-09.png is a screenshot of https://truthsocial.com/@realDonaldTrump/posts/111727606183781019 (shown as Jan 09, 2024, 8:19 PM; archive https://archive.ph/FK5Va), taken in Chrome. media/truth-2024-01-09-hl.png is the same with "I was never on Epstein's Plane" highlighted; the app shows it, labeled "highlight added", with a pointer to the plane on Trump's logged flights. Splash chapter entries styled as links.
- 2026-12-23: Keul stop rewritten from PunchUp (Tom Latchem, June 29, 2026; archive.ph/t3pc0): her age set to 23 (her account there; was 24). Map quote: her line to NZZ as quoted by PunchUp. Narration step 11 updated.
- 2026-12-23: bryan stop: "I just wish her well" (July 21, 2020) as map quote; whistleblower reports of concierge-style treatment at FPC Bryan (NBC News, Fox News, late 2025). End cards labelled as children per contest.

## Miss Teen USA ages, 14 more years (December 23, 2026)

- `data/teen_state_ages.csv`: for 1997–2006, 2008, 2010, 2012 and 2013, when Wikipedia has no national contestant table with ages, each of the 51 state "Miss <State> Teen USA" Wikipedia pages was read for the titleholder's age at the national pageant (the pages' Age column, footnoted "Age at the time of the Miss Teen USA pageant"). One row per state per year, with the page URL. `?` = age blank; `a/b` = two titleholders listed that year.
- Counting rule: blank ages and years with two titleholders of differing ages (one under 18, one not) are left out; the denominator is the contestants with a listed age.
- Result: 520 of 943 Miss Teen USA contestants with listed ages were under 18 across the 19 years (five years from the national tables, 14 from the state pages). Youngest 14: Nevada 1998, Idaho 2000, Kentucky 2012.
- Limits: Wikipedia, not official records; ages are as the state pages give them. Each new stop shows the state-by-state list with links under "How this count was made".
- Gathered with seven web-fetch passes; one pass skipped 2005 for nine states and was re-fetched.
- New stops: teen99, teen00–teen06, teen08, teen10, teen12, teen13; new places palmsprings and rivercenter (coordinates as in pageants.csv).
