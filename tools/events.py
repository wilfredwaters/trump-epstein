# Writes data/events.csv for the Trump app. Each step: id, date (for order), shown, kind, place, title, text, sources, media, also, logs, quote.
import csv, sys
S = lambda *p: ';; '.join(p)
LOGS = "Pilot's logbook, trial exhibit 662-RR|https://www.epsteinarchive.org/docs/flight-logs/"
ABC = "ABC News: Trump's flights in the logs (Jul 2025)|https://abcnews.com/US/times-trumps-appeared-epstein-files-doj-released/story?id=123848078"
NPR_DEC = "NPR (Dec 23, 2025)|https://npr.org/2025/12/23/nx-s1-5653302/more-epstein-files-released-trump-mentioned"
DENY = "Trump wrote in 2024 that he 'was never on Epstein's Plane'. He denies wrongdoing and has not been charged with any crime in connection with Epstein."
E = []
def ev(**k):
    k.setdefault('media',''); k.setdefault('also',''); k.setdefault('logs',''); k.setdefault('quote',''); k.setdefault('transcript','')
    E.append(k)

ev(id='lookyear', date='1991-09-04', shown='September 1991', kind='pageant', place='plaza', title='Look of the Year, 1991',
 text="Trump sponsors Look of the Year, a contest for young models run by his friend John Casablancas, founder of Elite Model Management. He opens the Plaza, his hotel, as its headquarters and is one of 10 judges, eight of them men; the broadcast introduces him as 'our host here at the Plaza since he owns the place'. By The Guardian's 2020 account, from dozens of contestants and unseen footage, he attends several events with the 58 contestants, some as young as 14, including a September 1 yacht party where older men danced pressed against the girls, and sits in the front row at the final with Ivanka, 9, on his knee. The winner, crowned September 4, is 18. The Guardian reports that Casablancas and men around him used the contest to pursue sexual relationships with teenage models; it reports no such allegation against Trump. Trump denies 'in the strongest possible terms' behaving inappropriately with any Look of the Year contestant, his representatives told The Guardian, and says he knew nothing at the time of any predatory environment. A 2019 lawsuit alleges that in 1990 Casablancas sent a 15-year-old to a casting where Epstein sexually assaulted her. Casablancas died in 2013.",
 sources=S("The Guardian (Mar 14, 2020)|https://www.theguardian.com/us-news/2020/mar/14/teen-models-powerful-men-when-donald-trump-hosted-look-of-the-year",
   "The New York Times (Aug 17, 1997)|https://www.nytimes.com/1997/08/17/style/her-cheekbones-high-or-her-name-trump.html",
   "Salon (Jul 21, 2025)|https://www.salon.com/2025/07/21/video-from-1991-shows-trump-at-teen-modeling-competition",
   "Wikipedia: Elite Model Look|https://en.wikipedia.org/wiki/Elite_Model_Look", "Wikipedia: John Casablancas|https://en.wikipedia.org/wiki/John_Casablancas"),
 media="video|KhYLbDbYWwg?start=780|Look of the Year 1991, the broadcast, from 13:00, where Trump is introduced as a judge and host. Uploaded by a YouTube user, not by Elite or the broadcaster.")

ev(id='lookyear92', date='1992-09-15', shown='September 1992', kind='pageant', place='plaza', title='Look of the Year, 1992',
 text="Trump hosts Look of the Year again; the contestants are introduced at the Plaza. On the broadcast's roll call, 14 of the 16 girls who give their age are under 18. In early September they board a chartered yacht, the Spirit of New York. Shawna Lee, a contestant from near Toronto (14 by The Guardian, 15 on the broadcast), tells The Guardian the girls were encouraged to parade downstairs one by one and dance for Trump, Casablancas and others; another, then 15, says an organizer told her she would be dropped from the contest if she refused to walk for them. The winner, Mariann Molski of Chicago, is announced as 14. A man who met a 15-year-old contestant that year later pleaded guilty to her statutory rape. Trump denies 'in the strongest possible terms' behaving inappropriately with any Look of the Year contestant, his representatives told The Guardian, and says he knew nothing at the time of any predatory environment.",
 sources=S("The Guardian (Mar 14, 2020)|https://www.theguardian.com/us-news/2020/mar/14/teen-models-powerful-men-when-donald-trump-hosted-look-of-the-year",
   "Wikipedia: Elite Model Look (1992 winner)|https://en.wikipedia.org/wiki/Elite_Model_Look"),
 media="video|sIq57XvxKfg?start=1955|Look of the Year 1992, the broadcast: the contestants introduce themselves with their ages, from 32:35; the winner is announced at 42:11. Uploaded by a YouTube user, not by Elite or Fox.",
 quote="This wasn't being judged or part of the competition – it was for their entertainment.|A contestant, 15 in 1992, to The Guardian, 2020")

ev(id='nbc1992', date='1992-11-01', shown='November 1992', kind='said', place='maralago', title='The party NBC filmed',
 text="NBC films a party at Mar-a-Lago for a talk-show profile of the newly divorced Trump. Epstein stands beside him as Buffalo Bills cheerleaders dance. Trump points out women and says something to Epstein that makes him double over laughing; the music drowns most of their talk. Other guests were there: Tom McMillen, then a congressman, arrived just behind Epstein and recalled couples and dates; 15 or 20 cheerleaders stayed in the house. NBC found the tape in its archive after Epstein's arrest in July 2019. Trump said then that he was 'not a fan' of Epstein.",
 sources=S("NBC News (Jul 17, 2019)|https://www.nbcnews.com/news/amp/ncna1030686", "The Week (Jul 17, 2019)|https://theweek.com/speedreads/853290/trump-jeffrey-epstein-seem-discuss-hot-women-1992-video-discovered-by-nbc", "The Washington Post / The Lily (Jul 2019)|https://www.washingtonpost.com/gender-identity/the-story-behind-the-video-showing-trump-and-jeffrey-epstein-partying-with-nfl-cheerleaders-in-the-90s/"),
 media="video|jA7M0aJ5ByE|NBC New York (July 2019): the 1992 footage.",
 quote="Look at her, back there. She's hot.|Trump to Epstein, Mar-a-Lago, November 1992, as reported from NBC's tape")

ev(id='et1992', date='1992-12-01', shown='1992', kind='said', place='trumptower', title='"Dating her in 10 years"',
 text="Filming an Entertainment Tonight Christmas segment in the Trump Tower atrium, Trump, 46, asks a young girl if she is going up the escalator. She says yes. He turns to the camera. The footage surfaced in October 2016, days after the Access Hollywood tape.",
 sources=S("CBS News (Oct 12, 2016)|https://www.cbsnews.com/news/more-unearthed-footage-trump-says-of-10-year-old-i-am-going-to-be-dating-her-in-10-years", "Entertainment Tonight (Oct 12, 2016)|https://etonline.com/node/68684"),
 media="video|GkItEz1cuqc?start=8|Entertainment Tonight's own footage, 1992, released October 2016.",
 quote="I am going to be dating her in 10 years. Can you believe it?|Trump, about a young girl, Trump Tower, 1992 (Entertainment Tonight footage, CBS News)")

ev(id='onlytwo', date='1993-01-01', shown='January 1993 (some reports: 1992)', kind='pageant', place='maralago', title='Just Trump and Epstein',
 text="George Houraney, who ran beauty and calendar contests, told The New York Times in 2019 that Trump asked him to stage a 'calendar girl' competition at Mar-a-Lago. Houraney and his partner Jill Harth ran the American Dream Calendar Girls pageant and met Trump about a partnership in December 1992; the Mar-a-Lago event followed the next month (Wikipedia, citing The Telegraph), though some reports date it 1992. Houraney flew in contestants; 28 were due at the first VIP party. When he asked Trump who else was coming, he says, the guest list was Trump and Epstein. He says he warned Trump about Epstein and that Trump did not care. The ages of the 28 were not reported. He later told Reuters that Epstein was a regular judge at their pageants and often sat beside Trump. It is the only party on record with Trump and Epstein as the only guests. No one else has confirmed the guest list; the White House did not answer the Times.",
 sources=S("VICE, on The New York Times interview (Jul 10, 2019)|https://www.vice.com/en/article/trump-and-jeffrey-epstein-once-partied-with-28-women-at-mar-a-lago",
   "The Week, on The New York Times report (Jul 10, 2019)|https://theweek.com/speedreads/851881/trump-reportedly-held-vip-party-that-just-jeffrey-epstein-28-women-providing-entertainment",
   "Raw Story, on a Reuters investigation|https://www.rawstory.com/trump-epstein-2678486319/",
   "Wikipedia: Relationship of Donald Trump and Jeffrey Epstein|https://en.wikipedia.org/wiki/Relationship_of_Donald_Trump_and_Jeffrey_Epstein"),
 media="video|8LZ2gMnHJ6U?start=165|MSNBC, All In (July 18, 2019): the New York Times report on the 1992 party and Houraney's warning. ;; page|https://en.wikipedia.org/wiki/Relationship_of_Donald_Trump_and_Jeffrey_Epstein#Early_years_(1980s%E2%80%931992)|Wikipedia: Houraney, Harth and the American Dream deal, with sources.",
 quote="Look, Donald, I know Jeff really well, I can't have him going after younger girls.|George Houraney, recalling 1992, to The New York Times, July 2019 (as quoted by VICE)")

ev(id='calendar', date='1993-01-01', shown='January 1993', kind='accused', place='maralago', title='Jill Harth',
 text="Jill Harth, Houraney's business partner, says that in January 1993, at Mar-a-Lago, Trump pushed her against a wall in his daughter Ivanka's bedroom and groped her. She sued in 1997 and dropped the claim when Houraney settled a separate business suit. She repeated the account to The New York Times in 2016. Trump denies it.",
 sources=S("The New York Times: Crossing the Line (May 14, 2016)|https://www.nytimes.com/2016/05/15/us/politics/donald-trump-women.html",
   "Wikipedia: Donald Trump sexual misconduct allegations|https://en.wikipedia.org/wiki/Donald_Trump_sexual_misconduct_allegations"),
 media="video|L22o-dZd0yI|Inside Edition (October 11, 2016): Jill Harth tells her account.")

ev(id='williams', date='1993-03-01', shown='Early 1993', kind='accused', place='trumptower', title='Stacey Williams',
 text="Stacey Williams, a model who dated Epstein, says that on a walk down Fifth Avenue he suggested they stop by to see Trump, who in his office pulled her to him and groped her while Epstein watched; back on the street, she says, Epstein was furious with her. She went public in October 2024. A friend says Williams told her about it in 2015. Williams has a postcard she says Trump later sent her. The Trump campaign denied her account. It is among those in the House Judiciary Democrats' report of October 2026.",
 sources=S("NPR (Oct 25, 2024)|https://www.npr.org/2024/10/25/g-s1-29963/stacey-williams-donald-trump-jeffrey-epstein", "NBC News (Oct 2024)|https://www.nbcnews.com/news/stacey-williams-goes-public-allegations-donald-trump-rcna177172", "Fortune (Oct 25, 2024)|https://fortune.com/2024/10/25/jeffrey-epstein-donald-trump-model-stacey-williams-kamala-harris1993-allegation/"),
 media="video|2KTdFycGxCE|CNN (October 2024): Williams tells her account.",
 quote="Trump pulled me into him and started groping me.|Stacey Williams, October 2024, on early 1993 (as reported by Fortune). Trump denies it.")

ev(id='fly93a', date='1993-04-23', shown='April 23 and 26, 1993', kind='travel', place='pbi', title='Teterboro to Palm Beach, and back',
 text="The pilot's logbook lists Trump with Epstein on N908JE from Teterboro, New Jersey, to Palm Beach on April 23, 1993, and back on April 26: the first two of eight flights the log lists him on, from 1993 to 1997. A federal prosecutor's email of January 2020, released in December 2025, counts the same flights. " + DENY,
 sources=S(LOGS, ABC, NPR_DEC), logs='1993-04-23..1993-04-26 +trump',
 media="video|tR2HfyCmVKA|CNN (August 12, 2025): the flight logs and the two men's ties. ;; image|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n17_w1200.jpg|The pilot's log, page 18 (trial exhibit 662-RR, United States v. Maxwell, via the Internet Archive): flights 310 and 311, April 23 and 26, 1993, Trump among the passengers.|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n17_w1200.jpg")

ev(id='fly93b', date='1993-10-11', shown='October 11 and 17, 1993', kind='travel', place='pbi', title='Two more, with Maxwell',
 text="Palm Beach to Teterboro on October 11, and again on October 17, 1993: the log lists Trump, Epstein and Ghislaine Maxwell on both. Maxwell was convicted in 2021 of helping Epstein recruit and abuse girls from 1994.",
 sources=S(LOGS, ABC), logs='1993-10-11..1993-10-17 +trump',
 media="image|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n23_w1200.jpg|The pilot's log, page 24 (trial exhibit 662-RR, United States v. Maxwell, via the Internet Archive): flights 409 and 413, October 11 and 17, 1993.|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n23_w1200.jpg")

ev(id='american', date='1993-11-01', shown='November 1993', kind='epjudge', place='atlanticcity', title='American Dream, 1993',
 text="Trump hosts the American Dream Calendar Girls pageant, Houraney and Harth's contest for wall-calendar models, at his Atlantic City casino and his Plaza Hotel in New York, and socializes with the contestants (Boston Globe). The House Judiciary Democrats' staff report of October 2026 describes it as a pageant 'for 16- to 22-year-olds', noting that some contestants were older, and gives its last day as November 20, 1993. Houraney told Reuters in November 2026 that Epstein was a regular member of the American Dream judging panel and often sat beside Trump. But in 2019 he told The New York Times he had 'pretty much had to ban Jeff from my events'; neither account says when Epstein judged, or how often. Houraney sued Trump in 1995 after the partnership collapsed; Trump settled in 1997, and told the Globe he only rented them a facility. Beatrice Keul, then 23, told PunchUp in 2026 that at the 1993 pageant Epstein and another man picked out contestants and invited them to Mar-a-Lago parties. So 16- and 17-year-olds could enter; how many did, and how many contestants there were, is not published. One contestant the report names, Terezie from Czechoslovakia, was 18; Harth's 1997 lawsuit, which called her 17, alleges Trump demanded access to her and called her a 'sex object'. The White House says Trump has been 'totally exonerated'.",
 sources=S("The Boston Globe (Apr 16, 2016; subscription)|https://www.bostonglobe.com/news/politics/2016/04/16/trump/P6jVWXAzaG12Ou5dPXYCDL/story.html",
   "The Times of Israel, reprinting Reuters (Nov 2026)|https://www.timesofisrael.com/why-jeffrey-epstein-loved-russia-women-oligarchs-and-a-shot-at-redemption/",
   "Slate, on The New York Times (Jul 2019)|https://slate.com/news-and-politics/2019/07/women-sent-mar-a-lago-vip-calendar-girl-party-trump-epstein.html",
   "The Daily Beast, on PunchUp (2026)|https://www.thedailybeast.com/beauty-queen-alleges-epstein-used-trump-pageants-to-recruit-women/",
   "Raw Story, on Reuters (Nov 2026)|https://www.rawstory.com/trump-epstein-2678486319/", "House Judiciary Democrats, staff report: Epstein and Trump (Oct 2026), pp. 10, 16–17|https://democrats-judiciary.house.gov/sites/evo-subsites/democrats-judiciary.house.gov/files/evo-media-document/2026-10.hjc-dems-staff-report-epstein-and-trump.pdf"),
 media="page|https://democrats-judiciary.house.gov/sites/evo-subsites/democrats-judiciary.house.gov/files/evo-media-document/2026-10.hjc-dems-staff-report-epstein-and-trump.pdf#page=19|House Judiciary Democrats' staff report (October 2026), page 16: the American Dream pageant, 'for 16- to 22-year-olds'. ;; video|gYpD60Oh2fg|Inside Edition (October 10, 2016): Jill Harth, who ran the pageant with Houraney.",
 quote="Epstein was a regular member of the judging panel and often sat beside Trump.|Reuters, paraphrasing George Houraney, November 2026")

ev(id='keul', date='1993-11-01', shown='November 1993', kind='accused', place='plaza', title='Beatrice Keul',
 text="Beatrice Keul, then 24, a former Miss Switzerland contestant, says that during a pageant bearing his name, the Donald J. Trump American Dream Pageant, Trump promised help with her education and immigration, then raped her in a suite at the Plaza. In 2024 she had described being kissed and groped; the rape allegation is in the House Judiciary Democrats' staff report of October 26, 2026. Most reports place it at the Plaza; some at a Trump hotel in Atlantic City. The White House denies it. No charge has been filed, and no court has heard it.",
 sources=S("Democracy Now (Oct 27, 2026)|https://www.democracynow.org/2026/10/27/headlines/house_judiciary_committee_releases_report_on_trumps_epstein_ties_with_new_assault_allegations", "Newsweek (Oct 2026)|https://www.newsweek.com/democrats-drop-major-report-on-trumps-alleged-ties-to-epstein-crimes-12620119", "Yahoo News (Oct 2026)|https://www.yahoo.com/news/us/articles/former-miss-switzerland-beatrice-keul-002405733.html"),
 media="video|smeyNGyVXLU|The Independent (October 27, 2026): the allegation in the Democrats' report. ;; video|kiBBX0OoKzQ?start=126|SRF, Swiss public radio (November 9, 2026): Keul interviewed, in German, from 2:06.",
 quote="None of these allegations are true.|The White House, on the House Judiciary Democrats' report, October 2026 (Newsweek)")

ev(id='fly94', date='1994-05-15', shown='May 15, 1994', kind='travel', place='dca', title='With Marla and Tiffany',
 text="Palm Beach to Washington, then on to Teterboro, on N988JE: the log lists Trump with his wife Marla Maples, their baby daughter Tiffany, and Epstein.",
 sources=S(LOGS, ABC), logs='1994-05-15..1994-05-15 +trump',
 media="image|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n26_w1200.jpg|The pilot's log, page 27 (trial exhibit 662-RR, United States v. Maxwell, via the Internet Archive): flights 516 and 517, May 15, 1994.|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n26_w1200.jpg")

ev(id='johnson', date='1994-06-01', shown='1994, as alleged; sued in 2016', kind='accused', place='townhouse', title='The "Katie Johnson" suit',
 text="In April 2016 a woman using the name Katie Johnson sues Trump and Epstein, alleging that they raped her at parties at Epstein's Manhattan house in 1994, when she was 13. A court in California dismisses the suit; refiled in New York as Jane Doe, it is withdrawn on November 4, 2016, after a press conference to reveal her identity is called off. Her lawyer, Lisa Bloom, said she had received threats. Her identity has never been confirmed, and no court heard any evidence. Trump denied the claims.",
 sources=S("BuzzFeed News (Nov 2016)|https://www.buzzfeednews.com/article/salvadorhernandez/woman-who-accused-trump-of-rape-when-she-was-13-withdraws-la", "theGrio (Nov 6, 2016)|https://thegrio.com/2016/11/06/woman-who-claimed-trump-raped-her-when-she-was-13-drops-lawsuit/", "Courthouse News|https://www.courthousenews.com/trump-rape-accuser-dismisses-new-york-case/", "Wikipedia: Donald Trump sexual misconduct allegations|https://en.wikipedia.org/wiki/Donald_Trump_sexual_misconduct_allegations"),
 media="video|tsRI38H6Xmg|CBS Los Angeles (November 2, 2016): the 'Katie Johnson' press conference is canceled.")

ev(id='jane', date='1994-12-01', shown='December 1994, as she testified', kind='network', place='maralago', title='"Jane", at 14',
 text="At Maxwell's trial in 2021, a woman testifying as 'Jane' says Epstein and Maxwell approached her at a Michigan summer camp in 1994, when she was 14, and abused her for years; the jury convicts Maxwell. Under cross-examination she agrees that Epstein took her to Mar-a-Lago and introduced her to Trump when she was 14, and that she later competed in his Miss Teen USA pageant, in 1998. She alleged no wrongdoing by Trump. Pressed on dates, she said: 'My timeline was wrong.' In 2025 she said she had competed in Trump's Miss Teen USA, in 1998.",
 sources=S("CNBC (Dec 1, 2021)|https://www.cnbc.com/2021/12/01/ghislaine-maxwell-trial-jeffrey-epstein-took-teen-girl-to-meet-trump-accuser-says.html", "Salon (Dec 2, 2021)|https://www.salon.com/2021/12/02/ghislaine-maxwell-trial-epstein-victim-testifies-he-introduced-her-to-at-14-years-old"),
 media="video|wBiHVnYjZ68|NBC News (December 2021): her testimony.")

ev(id='fly95', date='1995-08-13', shown='August 13, 1995', kind='travel', place='pbi', title='With his son Eric',
 text="Palm Beach to Teterboro: the log lists Trump with Epstein, Maxwell and his son Eric, then 11.",
 sources=S(LOGS, ABC), logs='1995-08-13..1995-08-13 +trump',
 media="image|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n36_w1200.jpg|The pilot's log, page 37 (trial exhibit 662-RR, United States v. Maxwell, via the Internet Archive): flight 741, August 13, 1995.|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n36_w1200.jpg")

ev(id='carroll', date='1996-01-01', shown='1995 or 1996', kind='court', place='bergdorf', title='E. Jean Carroll: found liable',
 text="E. Jean Carroll, a magazine writer, says Trump sexually assaulted her in a dressing room at Bergdorf Goodman, across the street from the Plaza. In May 2023 a federal civil jury in Manhattan finds him liable for sexual abuse and for defaming her, and awards $5 million; it did not find rape as New York law then defined it. A second jury awards $83.3 million for defamation in January 2024. The $5 million verdict stands: the Supreme Court declined his appeal. On December 16, 2026 it agreed to hear the government's appeal of the $83.3 million. Trump denies her account.",
 sources=S("AP (May 9, 2023)|https://www.youtube.com/watch?v=bWy2Dld9dZk", "Wikipedia: E. Jean Carroll v. Donald J. Trump|https://en.wikipedia.org/wiki/E._Jean_Carroll_v._Donald_J._Trump", "CNBC (Dec 16, 2026)|https://www.cnbc.com/2026/12/16/supreme-court-trump-carroll-appeal.html", "SCOTUSblog (Dec 2026)|https://www.scotusblog.com/2026/12/court-agrees-to-decide-whether-federal-government-may-take-president-trumps-place-in-and-dispose/"),
 media="video|bWy2Dld9dZk|AP Explains (May 9, 2023): the verdict.", also='pearl')

ev(id='bahamas96', date='1996-06-01', shown='1996', kind='epjudge', place='bahamas', title='American Dream, the Bahamas',
 text="Reuters places Houraney's account of Epstein judging beside Trump at this American Dream pageant in the Bahamas, which it calls a partnership between Trump and Houraney; the Boston Globe says that partnership had collapsed after 1993, and Houraney was suing Trump. Whether Trump or Epstein attended is not otherwise reported. Anna Malova, 22 when she was runner-up for Miss Russia in 1993, competed, by a photograph and two other models. In 1998 Jean-Luc Brunel brought her to his agency's New York office; in February 1999 flight records show her on Epstein's plane to Palm Beach. Malova did not answer Reuters. No one alleges a crime against her.",
 sources=S("The Times of Israel, reprinting Reuters (Nov 2026)|https://www.timesofisrael.com/why-jeffrey-epstein-loved-russia-women-oligarchs-and-a-shot-at-redemption/",
   "Raw Story, on Reuters (Nov 2026)|https://www.rawstory.com/trump-epstein-2678486319/",
   "The Boston Globe (Apr 16, 2016; subscription)|https://www.bostonglobe.com/news/politics/2016/04/16/trump/P6jVWXAzaG12Ou5dPXYCDL/story.html"),
 media="page|https://en.wikipedia.org/wiki/Relationship_of_Donald_Trump_and_Jeffrey_Epstein#Early_years_(1980s%E2%80%931992)|Wikipedia: how the Trump–Houraney partnership ended after the 1993 pageant, and Houraney's 1995 suit. No free, embeddable copy of the Reuters report exists.")

ev(id='buys', date='1996-10-24', shown='October 1996', kind='pageant', place='trumptower', title='He buys the pageants',
 text="Trump buys the Miss Universe Organization from ITT, with CBS as partner: Miss Universe and Miss USA, for women 18 and over, and Miss Teen USA, for girls 14 to 19 (Wikipedia). Judges are guests; as owner he attends. He owns it for 19 years, until 2015. The map now marks each of the 56 pageants he owned as it happens.",
 sources=S("Wikipedia: Miss Universe|https://en.wikipedia.org/wiki/Miss_Universe", "Wikipedia: Miss Teen USA|https://en.wikipedia.org/wiki/Miss_Teen_USA"),
 media="video|56lW8MJjHeQ|CBS This Morning (May 16, 1997): Trump, months after buying Miss Universe, with Miss Universe 1996, Alicia Machado.")

ev(id='fly97', date='1997-01-05', shown='January 5, 1997', kind='travel', place='pbi', title='The last logged flight',
 text="Palm Beach to Newark, with Epstein and Maxwell: the last of Trump's eight flights in the pilot's log. Four weeks later he holds his first Miss USA as owner.",
 sources=S(LOGS, ABC, NPR_DEC), logs='1997-01-05..1997-01-05 +trump',
 media="image|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n44_w1200.jpg|The pilot's log, page 45 (trial exhibit 662-RR, United States v. Maxwell, via the Internet Archive): flight 934, January 5, 1997, his last logged flight.|https://archive.org/download/epstein-flight-logs-released-in-usa-vs-maxwell/page/n44_w1200.jpg ;; video|WgkWsL84lnA|NBC News (December 23, 2025): the files show Trump's 1990s flights.")

ev(id='missusa97', date='1997-02-05', shown='February 5, 1997', kind='pageant', place='hirsch', title='His first Miss USA',
 text="Miss USA 1997, at the Hirsch Memorial Coliseum in Shreveport, Louisiana, 31 days after his last logged flight with Epstein. Temple Taggart, Miss Utah, later said Trump kissed her on the lips at a rehearsal after her father introduced them, and again in New York (The New York Times, May 2016; NBC News, October 2016). Trump denied it.",
 sources=S("NBC News (Oct 2016)|https://www.nbcnews.com/politics/2016-election/miss-usa-contestant-details-encounters-trump-n665521", "Wikipedia: Miss USA 1997|https://en.wikipedia.org/wiki/Miss_USA_1997"),
 media="video|D_dUOPlVUWE|NBC News (October 13, 2016): Temple Taggart McDowell, Miss Utah 1997, recounts the kiss.",
 quote="I don't even know who she is. ... I never kissed her. I emphatically deny this ridiculous claim.|Trump to NBC News, October 2016, on Temple Taggart")

ev(id='teen97', date='1997-08-20', shown='August 20, 1997', kind='pageant', place='spi', title='Miss Teen USA, South Padre Island',
 text="Miss Teen USA 1997, live from South Padre Island, Texas. Ivanka Trump, 15, co-hosts the broadcast. In 2016 four contestants told BuzzFeed News that Trump walked into their dressing room while they were changing, some of them 15; a fifth came forward later. Mariah Billado, Miss Vermont Teen USA, says she told Ivanka, who answered: 'Yeah, he does that.' BuzzFeed reached 49 of the 51 contestants: 11 did not recall it, and some doubted it could have happened. The Trump campaign did not answer; it later called such claims without merit.",
 sources=S("BuzzFeed News (Oct 12, 2016)|https://www.buzzfeednews.com/amphtml/kendalltaggart/teen-beauty-queens-say-trump-walked-in-on-them-changing", "PolitiFact (Oct 18, 2016)|https://politifact.com/article/2016/oct/18/allegations-about-donald-trump-and-miss-teen-usa-c/", "Wikipedia: Ivanka Trump|https://en.wikipedia.org/wiki/Ivanka_Trump"),
 media="video|mo2CGUZTUFY?start=95|Miss Teen USA 1997, the broadcast: Trump introduces Ivanka, 15, as co-host. Uploaded by a YouTube user, not by CBS or the pageant.",
 quote="I remember putting on my dress really quick because I was like, 'Oh my god, there's a man in here.'|Mariah Billado, Miss Vermont Teen USA 1997, to BuzzFeed News, 2016")

ev(id='jane98', date='1998-08-17', shown='August 17, 1998', kind='pageant', place='hirsch', title='Miss Teen USA, Shreveport',
 text="Miss Teen USA 1998, at the Hirsch Memorial Coliseum. 'Jane', who testified at Maxwell's trial that Epstein abused her from 1994, when she was 14, until about 2002, says she competed in this pageant of Trump's. She has said she met Trump with Epstein at Mar-a-Lago at 14; it is not known whether that came before or after the pageant. She has alleged no wrongdoing by Trump. No list of the 1998 contestants' ages is published.",
 sources=S("USA Today Network / Palm Beach Post (Jul 29, 2025)|https://www.aol.com/trump-met-teenage-epstein-victim-182140564.html",
   "Wikipedia: Miss Teen USA|https://en.wikipedia.org/wiki/Miss_Teen_USA"),
 media="video|kxURUuxMRs8|CBS Evening News (November 30, 2021): 'Jane' testifies at Maxwell's trial.")

ev(id='sullivan', date='2000-02-04', shown='February 4, 2000', kind='accused', place='grandpalace', title='Miss USA, Branson',
 text="Miss USA 2000, at the Grand Palace in Branson, Missouri. Bridget Sullivan, Miss New Hampshire USA, told BuzzFeed News in May 2016 that Trump walked through the contestants' dressing room while they were undressed. Contestants were 18 or older. The Trump campaign did not answer BuzzFeed.",
 sources=S("Salon (Oct 12, 2016)|https://www.salon.com/2016/10/12/former-miss-teen-usa-contestants-allege-donald-trump-walked-in-on-them-changing-outfits",
   "Time (Oct 2016)|https://time.com/4528075/donald-trump-miss-usa-naked/", "Wikipedia: Miss USA 2000|https://en.wikipedia.org/wiki/Miss_USA_2000"),
 media="video|4e1x1uOEYFk|Miss USA 2000, the broadcast from Branson. Uploaded by a YouTube user, not by CBS or the pageant.",
 quote="The time that he walked through the dressing rooms was really shocking. We were all naked.|Bridget Sullivan, Miss New Hampshire USA 2000, to BuzzFeed News, May 2016 (as quoted by Salon)")

ev(id='spa', date='2000-06-01', shown='2000', kind='network', place='maralago', title='Recruited at the spa',
 text="Virginia Roberts, 16, works at Mar-a-Lago's spa, where her father works. Maxwell recruits her there, she later said, and takes her to Epstein's house, where his abuse begins; she said he trafficked her to other men. In July 2025 Trump says Epstein 'stole' young women who worked at the spa, and that she was one. The White House says she said Trump did nothing wrong. Virginia Giuffre died in April 2025.",
 sources=S("PBS NewsHour (Jul 29, 2025)|https://www.pbs.org/newshour/politics/watch-trump-says-he-ended-friendship-with-epstein-because-he-stole-people-that-worked-for-me", "CBS News (Apr 2025)|https://www.cbsnews.com/news/virginia-giuffre-jeffrey-epstein-accuser-dies"),
 media="video|CZ-umQ115Vk|AP (July 29, 2025): Trump on the spa.", also='elbrillo',
 quote="He stole her.|Trump, on Air Force One, July 29, 2025, about Virginia Giuffre (AP)")

ev(id='dixon', date='2001-03-02', shown='March 2, 2001', kind='pageant', place='genesis', title='Miss USA, Gary',
 text="Miss USA 2001, at the Genesis Convention Center in Gary, Indiana. Tasha Dixon, Miss Arizona, then 18, told CBS2 in 2016 that during a rehearsal Trump walked into the dressing room while contestants were half-dressed. Another 2001 contestant told The Guardian that he barged in and stared; a third said he never did. The Trump campaign said the claims had no merit.",
 sources=S("CBS News (Oct 2016)|https://www.cbsnews.com/amp/news/former-miss-arizona-trump-came-strolling-right-in-to-miss-usa-dressing-room/", "Time (Oct 2016)|https://time.com/4528075/donald-trump-miss-usa-naked/"),
 media="video|dIO7w7ea0Pk|CBS News (October 2016): Tasha Dixon.",
 quote="He just came strolling right in.|Tasha Dixon, Miss Arizona USA 2001, to CBS2, October 2016")

ev(id='nymag', date='2002-10-28', shown='October 28, 2002', kind='said', place='trumptower', title='"Many of them are on the younger side"',
 text="New York magazine profiles Epstein, 'International Moneyman of Mystery'. Trump, asked about him, says this. The quote resurfaced after Epstein's arrest in 2019. Where Trump spoke is not reported; the map shows his office.",
 sources=S("New York magazine (Oct 28, 2002; metered paywall)|https://nymag.com/nymetro/news/people/n_7912/", "Snopes|https://www.snopes.com/fact-check/trump-epstein-terrific-guy/"),
 media="video|8LZ2gMnHJ6U?start=145|MSNBC, All In (July 18, 2019): the 2002 New York magazine quote, read on air.",
 quote="I've known Jeff for fifteen years. Terrific guy. He's a lot of fun to be with. It is even said that he likes beautiful women as much as I do, and many of them are on the younger side.|Trump to New York magazine, 2002")

ev(id='birthday', date='2003-01-20', shown='January 2003', kind='said', place='townhouse', title='The birthday letter',
 text="For Epstein's 50th birthday, Maxwell gathers letters from his friends into an album. One page bears Trump's name and signature: typed lines inside a hand-drawn outline of a woman's body. The Wall Street Journal reports it in July 2025; Trump denies writing it and sues. In September 2025 the House Oversight Committee publishes the page, from Epstein's estate. In October 2026 a judge dismisses Trump's suit for good: he had not shown the paper acted with actual malice. The court did not decide who wrote the letter.",
 sources=S("Axios (Jul 18, 2025)|https://www.axios.com/2025/07/18/wall-street-journal-trump-epstein-letter", "CNBC (Oct 31, 2026)|https://www.cnbc.com/amp/2026/10/31/trump-murdoch-wsj-epstein-defamation-lawsuit-dismissed.html", "Variety (2026)|https://variety.com/2026/digital/news/judge-dismisses-trump-defamation-lawsuit-wsj-epstein-1236720273/"),
 media="image|media/birthday-letter-HOUSE_OVERSIGHT_000165.jpg|The page bearing Trump's name, page 165 of the birthday book the Epstein estate gave the House Oversight Committee (Bates number HOUSE_OVERSIGHT_000165), released September 8, 2025; scan from the committee's release, as published by PBS NewsHour. Trump denies writing it; the White House said he did not draw the picture or sign it.|media/birthday-letter-HOUSE_OVERSIGHT_000165.jpg ;; video|lY_A9skZHRI|CBS, Face the Nation (September 2025): the album.", also='miamicourt',
 quote="Happy Birthday — and may every day be another wonderful secret.|Last line of the letter bearing Trump's name, 2003 (Wall Street Journal; House Oversight Committee). Trump denies writing it.")

ev(id='odell04', date='2004-04-12', shown='April 12, 2004', kind='pageant', place='kodak', title="Billy Bush and Nancy O'Dell host Miss USA",
 text="Billy Bush and Nancy O'Dell, co-hosts of NBC's Access Hollywood, present Miss USA together at the Kodak Theatre in Los Angeles. The pageants air on NBC, which co-owns them with Trump. Wikipedia's edition pages list Bush as host of Miss USA and Miss Universe in 2003, 2004, 2005 and 2009, and O'Dell as host of Miss USA 2004 to 2007 and Miss Universe 2005 and 2006; neither hosted Miss Teen USA in the years with published hosts. In the 2005 Access Hollywood tape, Trump tells Bush he tried and failed to seduce O'Dell, then married. The Daily Beast recounted in 2016 a 2007 TMZ report that Trump tried to have her replaced as Miss USA host while she was pregnant. O'Dell said in 2016 she was saddened by the tape.",
 sources=S("Wikipedia: Miss USA 2004|https://en.wikipedia.org/wiki/Miss_USA_2004", "Wikipedia: Miss USA (hosts)|https://en.wikipedia.org/wiki/Miss_USA", "The Daily Beast (Oct 8, 2016)|https://www.thedailybeast.com/donald-trump-tried-to-fire-nancy-odell-after-she-rejected-his-sexual-advances/", "CBS News (Oct 9, 2016)|https://www.cbsnews.com/news/nancy-odell-im-saddened-by-donald-trumps-lewd-comments-access-hollywood/"),
 media="video|MVD4Ewhwtis|ABC News (October 11, 2016): Nancy O'Dell responds to the tape.",
 quote="I moved on her, and I failed. I'll admit it.|Trump to Billy Bush, 2005, about Nancy O'Dell (Access Hollywood tape, The Washington Post)")

ev(id='stern2004', date='2004-09-01', shown='2004', kind='said', place='stern', title='Ivanka, on Stern',
 text="On Howard Stern's radio show Trump calls his daughter Ivanka, then 22 or 23, beautiful. Stern asks if he can call her 'a piece of ass'. CNN released the tapes in October 2016; most outlets date the exchange to 2004, one to 2006. In a 2006 show, asked whether she had breast implants, Trump says she has 'always been very voluptuous'.",
 sources=S("Fortune (Oct 9, 2016)|https://fortune.com/2016/10/09/trump-howard-stern-tapes/", "TheWrap (Oct 8, 2016)|https://www.thewrap.com/donald-trump-okd-howard-stern-to-call-ivanka-a-piece-of-ass/", "CBS News (Oct 2016)|https://cbsnews.com/news/ivanka-trump-liked-a-tweet-about-donald-trump-howard-stern-piece-of-ass"),
 media="video|kikTv0I8XVw?start=4|CNN Business (October 8, 2016): the 2004 exchange, from CNN's release of the Stern tapes. Explicit language. ;; video|DsOVVqubBus?start=33|CNN, Erin Burnett OutFront (October 11, 2016): the 2004 and 2006 comments, from 0:33.",
 quote="STERN: Can I say this? A piece of ass. TRUMP: Yeah.|The Howard Stern Show, 2004, on Ivanka Trump (transcript: TheWrap, from CNN's release)")

ev(id='maison', date='2004-11-15', shown='November 15, 2004', kind='property', place='maison', title='Trump outbids Epstein',
 text="Trump and Epstein, friends since the late 1980s, both want Maison de l'Amitié, an oceanfront estate sold by a bankruptcy court. Trump wins at $41.35 million. The two fall out around this time. Trump has given other reasons: that Epstein 'stole' spa workers, and that he banned him from Mar-a-Lago.",
 sources=S("Wikipedia: Maison de L'Amitié|https://en.wikipedia.org/wiki/Maison_de_L%27Amiti%C3%A9", "Wikipedia: Relationship of Donald Trump and Jeffrey Epstein|https://en.wikipedia.org/wiki/Relationship_of_Donald_Trump_and_Jeffrey_Epstein"),
 also='elbrillo maralago',
 media="video|Qt_DYx4px9w|Kendra Todd, who ran the house's renovation and sale for Trump (June 2024): inside Maison de L'Amitié. Her own channel.")

ev(id='stern2005', date='2005-04-11', shown='2005', kind='said', place='stern', title='Backstage at his pageants',
 text="Trump tells Stern he goes backstage before his pageants while contestants are dressing, and that as owner he is 'inspecting it'. Fact-checkers note he was speaking of Miss USA and Miss Universe, whose contestants are adults, not Miss Teen USA. Sources date the show to April or December 2005.",
 sources=S("CBS News (Oct 13, 2016)|https://www.cbsnews.com/news/more-unearthed-footage-trump-says-of-10-year-old-i-am-going-to-be-dating-her-in-10-years", "PolitiFact|https://www.politifact.com/factchecks/2020/sep/25/viral-image/no-president-trump-didnt-say-about-miss-teen-usa-p/"),
 media="video|kikTv0I8XVw?start=100|CNN Business (October 8, 2016): the backstage passage, from 1:40. CNN's clip does not date it. Explicit language.",
 quote="I'll go backstage before a show and everyone's getting dressed and ready and everything else. ... And so I sort of get away with things like that.|Trump on The Howard Stern Show, 2005 (CBS News)")

ev(id='access', date='2005-09-01', shown='September 2005', kind='said', place='nbcburbank', title='The Access Hollywood tape',
 text="On a bus at the NBC lot in Burbank, with Access Hollywood host Billy Bush and a microphone live, Trump describes trying to seduce a married woman and says he kisses women without waiting. The Washington Post publishes the tape on October 7, 2016. Trump apologizes and calls it 'locker room talk'. The married woman he describes is Nancy O'Dell, Bush's co-host and that year's Miss USA host (Daily Beast). Bush told Rob Lowe's podcast in 2025 that he called his producer the day of filming: 'He is going after Nancy.'",
 sources=S("The Washington Post (Oct 7, 2016)|https://www.washingtonpost.com/politics/trump-recorded-having-extremely-lewd-conversation-about-women-in-2005/2016/10/07/3b9ce776-8cb4-11e6-bf8a-3d26847eeed4_story.html", "CBS News (Oct 2016)|https://www.youtube.com/watch?v=wFEqVARTYkY", "The Daily Beast (Oct 8, 2016)|https://www.thedailybeast.com/donald-trump-tried-to-fire-nancy-odell-after-she-rejected-his-sexual-advances/", "The Hollywood Reporter (Jul 10, 2025)|https://www.hollywoodreporter.com/tv/tv-news/donald-trump-access-hollywood-tape-billy-bush-rob-lowe-1236310589/"),
 media="video|fYqKx1GuZGg?start=28|NBC News (October 2016): the tape. Explicit language.",
 quote="And when you're a star, they let you do it. You can do anything. ... Grab 'em by the pussy. You can do anything.|Trump to Billy Bush, 2005 (The Washington Post)")

ev(id='holvey', date='2006-03-01', shown='March 2006', kind='accused', place='trumptower', title='Samantha Holvey',
 text="Samantha Holvey, Miss North Carolina USA, 20, told CNN in 2016 that at an event in New York the month before the Miss USA pageant (Baltimore, April 21, 2006) Trump looked over each contestant, then walked with Melania Trump toward the dressing room where others were getting ready. She later placed it at Trump Tower. Jessica Boyington, Miss New Jersey USA that year, disputes it: she says contestants were told in advance he would come in to greet them. The White House denies all such allegations.",
 sources=S("CNN (Oct 13, 2016)|https://amp.cnn.com/cnn/2016/10/13/politics/donald-trump-miss-usa-contestant",
   "Democracy Now (Dec 12, 2017)|https://www.democracynow.org/2017/12/12/meet_the_miss_usa_contestant_accusing",
   "NBC10 Philadelphia: Jessica Boyington|https://www.nbcphiladelphia.com/news/local/miss-usa-pageant-experiences-with-trump_philadelphia/35845/?amp=1"),
 media="video|KiDDGFzzD-4|CNN (December 11, 2017): Samantha Holvey tells her account.",
 quote="He would step in front of each girl and look you over from head to toe like we were just meat, we were just sexual objects, that we were not people.|Samantha Holvey, Miss North Carolina USA 2006, to CNN, October 2016")

ev(id='view', date='2006-03-06', shown='March 6, 2006', kind='said', place='abc66', title='On The View, beside her',
 text="Trump and Ivanka, 24, appear together on ABC's The View to promote The Apprentice. Asked how he would feel if she posed for Playboy, he says she has a very nice figure, then adds this, with her sitting beside him. A Trump representative later told the AP he \"was absolutely joking\", making fun of his tendency to date younger women (as quoted by Snopes).",
 sources=S("Snopes: confirms The View remark (the page itself checks a different claim)|https://www.snopes.com/fact-check/trump-attracted-daughter-wife/", "Salon (Mar 23, 2018)|https://www.salon.com/2018/03/23/donald-trumps-creepy-comments-about-daughter-ivanka-a-history"),
 media="video|MjVvZhExf70?start=60|The View, March 6, 2006: ABC's broadcast, uploaded by a YouTube user, not by ABC.",
 quote="If Ivanka weren't my daughter, perhaps I'd be dating her.|Trump on ABC's The View, March 6, 2006, with Ivanka beside him")

ev(id='wendy', date='2013-02-27', shown='February 27, 2013', kind='said', place='chelsea', title='"Sex", on Wendy Williams',
 text="On The Wendy Williams Show, with Trump and Ivanka as guests, Williams asks her what she and her father most have in common. 'Either real estate or golf,' she says. Trump says he was going to say something else. Williams calls the moment 'Hulk Hogan creepy'. Transcripts differ on his second clause.",
 sources=S("Mediaite (2025)|https://www.mediaite.com/media/news/thats-hulk-hogan-creepy-trump-stuns-host-with-ivanka-sex-crack-in-resurfaced-video/", "The Forward|https://forward.com/schmooze/357185/7-creepy-things-donald-trump-has-said-about-ivanka"),
 media="video|0tZfh01q4Qo?start=1726|The Wendy Williams Show, February 27, 2013, the show's own upload, from 28:46.",
 quote="Well, I was going to say sex, but I can't relate that to her.|Trump on The Wendy Williams Show, February 27, 2013, with Ivanka beside him (Mediaite)")

ev(id='sold', date='2015-09-14', shown='September 14, 2015', kind='pageant', place='trumptower', title='He sells the pageants',
 text="After NBC drops the pageants over his campaign launch remarks about Mexicans, Trump buys out NBC's half and sells the Miss Universe Organization to WME/IMG. In 19 years he owned 56 pageants, held in 12 countries: 18 Miss Universe, 19 Miss USA, 19 Miss Teen USA. Every one is on the map. Contestants' ages: Miss USA and Miss Universe require 18 or older. Wikipedia lists Miss Teen USA ages for five of his years: 33 of 51 were under 18 in 2007, 18 in 2009, 28 in 2011, 31 in 2014 and 18 in 2015 (35 to 65 percent; no trend). Across his three pageants those years, 128 of 847 contestants were children, about one in seven. For his other 14 Miss Teen USA years no ages are published. Where the record places Trump himself: Look of the Year 1991 and 1992, whose contestants were mostly 14 to 19 (no full list of ages); Miss Teen USA 1997, all 14 to 19, some 15 (no full list); and Miss USA events in 1997, 2000, 2001 and 2006, all adults. Epstein is on record as a judge only at American Dream pageants, by Houraney's account: 1993, which Trump hosted, and 1996, which Reuters calls Trump's and the Boston Globe's account suggests was not. That is 1 or 2 of the 59 or 60 contests Trump judged, hosted or owned: 2 to 3 percent. For the rest the record does not say either way. 'Jane', an Epstein victim since 14, competed in Miss Teen USA 1998.",
 sources=S("CNN Money (Sep 14, 2015)|https://money.cnn.com/2015/09/14/investing/trump-to-sell-miss-universe/", "CBS News (Sep 2015)|https://www.cbsnews.com/news/wme-img-buys-miss-universe-from-donald-trump", "Wikipedia: Miss Universe|https://en.wikipedia.org/wiki/Miss_Universe"),
 media="video|qN5JzluVKuk|Financial Times (September 15, 2015): Trump sells Miss Universe.")

ev(id='moore', date='2018-09-06', shown='September 2018', kind='press', place='toronto', title='Fahrenheit 11/9',
 text="Michael Moore's documentary Fahrenheit 11/9 premieres at the Toronto International Film Festival. One sequence strings together Trump's remarks about Ivanka on camera and photographs of the two. Reviewers split: The Week says the montage erases Moore's own part in Trump's rise; Truthdig says Moore unfairly speculates about the relationship.",
 sources=S("The Week (2018)|https://theweek.com/articles/796513/empty-rage-michael-moores-fahrenheit-119", "Truthdig (2018)|https://www.truthdig.com/articles/michael-moore-attempts-another-election-intervention-with-fahrenheit-11-9/", "Popculture (Sep 9, 2018)|https://popculture.com/2018/09/09/michael-moore-questions-president-trump-past-comments-daughter-ivanka-tiff-2018/"),
 media="watch|https://www.youtube.com/watch?v=xk2nNiFBp5s&t=1253s|Fahrenheit 11/9, the full film, from 20:53: Moore asks how well we knew Trump, then the Ivanka sequence (about 21:17 to 23:00). Uploaded by a YouTube user, not by the film's makers. Opinion, not a source for this map. ;; video|fnQ8VU0uQXI|Fahrenheit 11/9, official trailer (Madman Films); it does not include the Ivanka sequence.")

ev(id='notafan', date='2019-07-09', shown='July 9, 2019', kind='said', place='whitehouse', title='"Not a fan"',
 text="Three days after Epstein's arrest at Teterboro on federal sex-trafficking charges, Trump says in the Oval Office that they fell out long ago and that he has not spoken to him in 15 years. Epstein dies in jail on August 10.",
 sources=S("CNBC (Jul 9, 2019)|https://www.cnbc.com/2019/07/09/trump-not-a-fan-of-jeffrey-epstein-accused-sex-trafficker.html", "NBC News (Jul 2019)|https://www.nbcnews.com/politics/donald-trump/trump-defends-embattled-acosta-says-he-had-falling-out-jeffrey-n1027861"),
 media="video|yN2MNCdRGd4?start=92|Associated Press (July 9, 2019): Trump in the Oval Office, from 1:32.",
 quote="I was not a fan of his. That I can tell you.|Trump, Oval Office, July 9, 2019 (CNBC)", also='teterboro mcc')

ev(id='wishwell', date='2020-07-21', shown='July 21, 2020', kind='said', place='whitehouse', title='"I just wish her well"',
 text="Maxwell was arrested on July 2, charged with grooming girls for Epstein. Asked at a briefing whether she might name powerful men, Trump says he has met her numerous times and wishes her well.",
 sources=S("NBC News (Jul 21, 2020)|https://www.youtube.com/watch?v=jC2jsRrzCrs", "Wikipedia: Ghislaine Maxwell|https://en.wikipedia.org/wiki/Ghislaine_Maxwell"),
 media="video|jC2jsRrzCrs?start=12|NBC News (July 21, 2020).",
 quote="I just wish her well, frankly.|Trump, White House briefing, July 21, 2020, on Ghislaine Maxwell")

ev(id='brunelarrest', date='2020-12-16', shown='December 16, 2020', kind='network', place='cdg', title='Brunel arrested',
 text="Jean-Luc Brunel, the French model agent who ran Karin Models and, with up to $1 million from Epstein, MC2 in New York and Miami, is arrested at Charles de Gaulle airport as he boards a flight to Dakar. Paris prosecutors suspect him of rape and sexual assault of minors and of organizing the travel and housing of young women for Epstein. Flight logs list him on 25 of Epstein's trips, 1998 to 2005; he visited Epstein in jail at least 70 times in 2008–09. Virginia Giuffre said Epstein boasted of sleeping with 'over 1,000 of Brunel's girls'. He denied the charges. No tie between Brunel and Trump is on the record.",
 sources=S("ABC7 (Feb 2022)|https://abc7.com/post/jeffrey-epstein-jean-luc-brunel-news-friend-found-dead/11580698/", "Wikipedia: Jean-Luc Brunel|https://en.wikipedia.org/wiki/Jean-Luc_Brunel"),
 media="video|_GwGza-GBOM|Al Jazeera English, Fault Lines (December 2026): Brunel and the modeling pipeline around Epstein.")

ev(id='convicted', date='2021-12-29', shown='December 29, 2021', kind='network', place='sdny', title='Maxwell convicted',
 text="A jury in Manhattan convicts Maxwell of sex trafficking a minor and four other counts: helping Epstein recruit, groom and abuse girls from 1994 to 2004. Those years take in Trump's logged flights with them, his first pageants, and Giuffre's recruitment at his spa. She is sentenced to 20 years.",
 sources=S("Wikipedia: Ghislaine Maxwell|https://en.wikipedia.org/wiki/Ghislaine_Maxwell", "CNBC (Dec 1, 2021)|https://www.cnbc.com/2021/12/01/ghislaine-maxwell-trial-jeffrey-epstein-took-teen-girl-to-meet-trump-accuser-says.html"),
 media="video|JjjnC4krkXA|ABC News, Good Morning America (December 30, 2021): the verdict.")

ev(id='brunel', date='2022-02-19', shown='February 19, 2022', kind='network', place='sante', title='Brunel dies in a Paris jail',
 text="Brunel is found hanged in his cell at La Santé prison in Paris, before any trial. An inquiry rules it suicide. His lawyers said his decision 'was not guided by guilt, but by a sense of injustice'. Virginia Giuffre, through her lawyer, called it devastating that he would not be tried.",
 sources=S("The Irish Times (Feb 19, 2022)|https://www.irishtimes.com/news/world/europe/agent-linked-to-epstein-found-dead-in-paris-cell-1.4807315", "ABC7 (Feb 2022)|https://abc7.com/post/jeffrey-epstein-jean-luc-brunel-news-friend-found-dead/11580698/"),
 media="video|5GfmHmKUcHk|NBC News (February 2022).")

ev(id='jet', date='2024-08-10', shown='August 10, 2024', kind='travel', place='bzn', title="On Epstein's old jet",
 text="Trump's own plane has a mechanical problem on the way to a rally in Bozeman, Montana. His campaign charters a Gulfstream, N550GP, and he flies on it to fundraisers in Jackson Hole and Aspen, then to Denver. The Miami Herald traces it to Epstein, whose companies owned it, as N212JE, until 2021. The campaign says it did not know. The tracks come from the plane's own position reports.",
 sources=S("adsb.lol position archive (Aug 10, 2024)|https://github.com/adsblol/globe_history_2024/releases/tag/v2024.08.10-planes-readsb-prod-0", "Lead Stories (Aug 2024)|https://leadstories.com/hoax-alert/2024/08/fact-check-trump-did-fly-on-plane-previously-owned-by-epstein.html", "Snopes (Aug 2024)|https://www.snopes.com/fact-check/trump-campaign-jeffrey-epstein-plane/"),
 logs='jet',
 media="video|4kJ9QoG2wzk|The Independent (August 12, 2024): Trump flies on the jet Epstein once owned.")

ev(id='bryan', date='2025-08-01', shown='August 1, 2025', kind='network', place='bryan', title='Maxwell moved to a camp',
 text="A week after Deputy Attorney General Todd Blanche questions Maxwell over two days at a Tallahassee courthouse, the Bureau of Prisons moves her to Federal Prison Camp Bryan, Texas, a minimum-security camp. It gives no reason. Asked days before about a pardon, Trump said he had not thought about it.",
 sources=S("NPR (Aug 1, 2025)|https://www.npr.org/2025/08/01/g-s1-80655/ghislaine-maxwell-epstein-prison-transfer", "NBC News (Jul 2025)|https://www.nbcnews.com/politics/white-house/trump-says-hasnt-considered-pardoning-ghislaine-maxwell-allowed-rcna221080"),
 also='tallahassee', quote="I'm allowed to do it, but it's something I have not thought about.|Trump, July 25, 2025, asked about pardoning Maxwell (NBC News)",
 media="video|VLBje7Fiwv4|CNN (August 1, 2025): Maxwell moved to a prison camp in Texas.")

ev(id='emails', date='2025-11-12', shown='November 12, 2025', kind='files', place='capitol', title='"The dog that hasn\'t barked"',
 text="House Oversight Democrats release emails from Epstein's estate. In 2011 Epstein writes to Maxwell that a victim 'spent hours at my house' with Trump. In 2019 he writes to the author Michael Wolff that Trump 'knew about the girls' and asked Maxwell to stop. What he meant is unclear. The White House says the victim was Virginia Giuffre, who said Trump did nothing wrong, and calls the release a smear. Household staff said under oath that Trump visited but they saw nothing improper.",
 sources=S("PBS NewsHour (Nov 12, 2025)|https://www.pbs.org/newshour/politics/read-jeffrey-epsteins-newly-released-emails-about-trump", "Axios (Nov 12, 2025)|https://www.axios.com/2025/11/12/epstein-emails-trump-house-oversight-ghislaine", "House Oversight Democrats (Nov 12, 2025)|https://oversightdemocrats.house.gov/news/press-releases/house-oversight-committee-releases-jeffrey-epstein-email-correspondence-raising", "House Oversight Democrats: the three emails (PDF)|https://oversightdemocrats.house.gov/imo/media/doc/3-emails_redacted.pdf"),
 media="image|media/epstein-email-2011-04-02-oversight.jpg|Epstein to Maxwell, April 2, 2011: 'that dog that hasn\'t barked is trump'. The victim\'s name is redacted by the committee. House Oversight Democrats\' release of November 12, 2025, page 1.|media/epstein-email-2011-04-02-oversight.jpg ;; video|gsoBt3jiacc|CBC News (November 2025).", also='townhouse',
 quote="I want you to realize that that dog that hasn't barked is trump.|Epstein to Maxwell, email, 2011 (PBS NewsHour)")

ev(id='act', date='2025-11-19', shown='November 19, 2025', kind='files', place='capitol', title='Congress orders the files out',
 text="The House passes the Epstein Files Transparency Act 427 to 1; the Senate agrees by unanimous consent. President Trump, who had opposed it, signs it on November 19. The Justice Department has 30 days to publish its Epstein files.",
 sources=S("NPR (Nov 18, 2025)|https://www.npr.org/2025/11/18/nx-s1-5611438/epstein-files-bill-house-vote", "JURIST (Nov 2025)|https://www.jurist.org/news/2025/11/trump-signs-epstein-files-transparency-act-into-law/"),
 media="video|Bg4_hXwJRN0|CNN (November 19, 2025): Trump signs the bill.")

ev(id='nyt', date='2025-12-18', shown='December 18, 2025', kind='press', place='nyt', title='"Don\'s best friend"',
 text="The New York Times, from more than 30 former Epstein employees, court records and new documents, reports that Epstein was Trump's most reliable companion at parties from the late 1980s to the mid-2000s, and that the two bonded over pursuing women. At least six women were introduced to Trump by Epstein or Maxwell, one a minor at the time. None accuses Trump of misconduct, and the Times found no evidence implicating him in Epstein's abuse of minors. The White House calls it recycled, false allegations.",
 sources=S("The New York Times, via Boston.com (Dec 21, 2025)|https://www.boston.com/news/national-news/2025/12/21/dons-best-friend-how-epstein-and-trump-bonded-over-the-pursuit-of-women/", "Dawn (Dec 2025)|https://www.dawn.com/news/1962038"),
 media="video|UCi3EEVyCGs|MSNBC (December 18, 2025): Nicholas Confessore of The New York Times on the report.")

ev(id='prosecutor', date='2025-12-23', shown='December 23, 2025', kind='files', place='doj', title="A prosecutor's email",
 text="Among newly released files is a January 2020 email in which a federal prosecutor writes that flight records show Trump was a passenger on at least eight flights on Epstein's jet between 1993 and 1996, with Maxwell on at least four. The email alleges no crime. " + DENY,
 sources=S(NPR_DEC, "The Irish Times (Dec 23, 2025)|https://www.irishtimes.com/world/us/2025/12/23/epstein-files-new-tranche-released-by-us-justice-department-with-more-references-to-trump"),
 media="video|Bv0Os7ywaYM|Reuters (December 23, 2025): the prosecutor's email on Trump's flights.")

ev(id='siebold', date='2025-12-24', shown='December 2025', kind='press', place='trumptower', title='Steve Siebold: "the smoking gun"',
 text="Steve Siebold, an author and professional speaker on wealth and mental toughness (How Rich People Think; 177 Mental Toughness Secrets of the World Class), posts a TikTok (December 24, 2025) saying the 'smoking gun' on Trump and Epstein lies in Miss USA and Miss Teen USA. He says he was a judge at those pageants and coached dozens of winners and runners-up in public speaking. He tells reporters to 'start with' Billy Bush and Nancy O'Dell, who co-hosted Miss USA and Miss Universe broadcasts in the 2000s (Wikipedia lists Bush for Miss USA 2003–05 and 2009, O'Dell for Miss USA 2004–07 and Miss Universe 2005–06); he accuses neither of anything. He gives no events, dates or specifics, says he will not comment further, and warns that 'these people are dangerous'. No record found here confirms that he judged either pageant. He alleges no specific act. The map shows it at Trump Tower; the video gives no place.",
 sources=S("Raw Story (Dec 26, 2025)|https://www.rawstory.com/jeffrey-epstein-2674830077",
   "TikTok: @speakerstevesiebold|https://www.tiktok.com/@speakerstevesiebold/video/7587471680574950711",
   "TrumpFile on X (Dec 26, 2025)|https://twitter.com/TrumpFile/status/2004494905893351737",
   "CNBC: Steve Siebold, contributor profile|https://www.cnbc.com/steve-siebold/", "Porchlight Books: Steve Siebold|https://www.porchlightbooks.com/pages/author/Steve_Siebold-12008041", "Wikipedia: Miss USA (hosts)|https://en.wikipedia.org/wiki/Miss_USA"),
 media="tiktok|7587471680574950711|Steve Siebold on TikTok, December 2025 (his own account)|https://www.tiktok.com/@speakerstevesiebold/video/7587471680574950711",
 quote="The smoking gun is Miss USA and Miss Teen USA, the pageants which Donald Trump owned for years. Now, how do I know? Because I was one of the judges in these pageants.|Steve Siebold, TikTok, December 2025 (transcribed by Raw Story)",
 transcript="Full transcript, made here by speech recognition (faster-whisper, small.en model) from the video downloaded on December 22, 2026, and checked against Raw Story's quotes, which match. Punctuation and line breaks are ours; seconds are approximate. ;; [0:00] When it comes to Donald Trump and Jeffrey Epstein, the media is missing the smoking gun. Now, I've sat on this information for years, and I really didn't want to get into this, because this is not in my job description, and it's very dangerous to come out with this publicly. ;; [0:17] The smoking gun is Miss USA and Miss Teen USA, the pageants which Donald Trump owned for years. Now, how do I know? Because I was one of the judges in these pageants. I trained dozens and dozens of the winners and the runners-up in public speaking to promote their platform. ;; [0:37] This is all I'm gonna say about this. If you're in the media and you're looking for information, start with Billy Bush. Billy Bush hosted the Miss USA, Miss Teen USA multiple times. Nancy O'Dell is another one. And then go down the rabbit hole from there. There are people that know a lot more than those two, but start there. They're celebrities. Start there, go down the rabbit hole. ;; [1:02] And I think what you're gonna find is gonna be very, very upsetting. Don't call me. I'm not gonna comment. I'm not going on TV and talking about this. This is very dangerous to sit on. If you decide to pursue this in the media, be very, very careful. These people are dangerous.")

ev(id='memos', date='2026-03-06', shown='March 2026', kind='accused', place='doj', title='The FBI memos',
 text="The Justice Department posts three FBI memos missing from its release: interviews in 2019 with a woman who said Epstein brought her to New York or New Jersey and introduced her to Trump in about 1984, when she was about 13, and that Trump abused her. The memos give no evidence for it, and it did not appear in the FBI's other records of her case. The department says nothing was withheld. The White House calls them 'completely baseless accusations'. No charge has been brought.",
 sources=S("RNZ (Mar 7, 2026)|https://www.rnz.co.nz/news/world/588866/justice-department-posts-fbi-interview-memos-related-to-trump-sex-abuse-allegation", "Yahoo News (Mar 2026)|https://www.yahoo.com/news/articles/justice-department-posts-fbi-interviews-222648910.html"),
 media="video|BoXbvjpyR0E|CNN (March 7, 2026): the FBI memos released.")

ev(id='judiciary', date='2026-10-26', shown='October 26, 2026', kind='accused', place='capitol', title='The Democrats\' report',
 text="House Judiciary Democrats publish a staff report on Trump and Epstein: the accounts of 11 women, five of whom say Trump raped or sexually assaulted them, among them Beatrice Keul and Stacey Williams. It accuses the Justice Department of hiding records; it asks for a special counsel. It is a minority staff report, not a finding of the committee or of a court. The White House says none of it is true; the Justice Department calls it an effort to mislead.",
 sources=S("Newsweek (Oct 2026)|https://www.newsweek.com/democrats-drop-major-report-on-trumps-alleged-ties-to-epstein-crimes-12620119", "Democracy Now (Oct 27, 2026)|https://www.democracynow.org/2026/10/27/headlines/house_judiciary_committee_releases_report_on_trumps_epstein_ties_with_new_assault_allegations", "MindSite News (Nov 2, 2026)|https://mindsitenews.org/2026/11/02/trump-accused-of-rape-and-participating-in-epsteins-abuse-network-in-new-report-by-house-democrats/"),
 media="page|https://democrats-judiciary.house.gov/sites/evo-subsites/democrats-judiciary.house.gov/files/evo-media-document/2026-10.hjc-dems-staff-report-epstein-and-trump.pdf|House Judiciary Democrats' staff report, Epstein and Trump (October 2026). ;; video|smeyNGyVXLU|The Independent (October 27, 2026): the report's account from Beatrice Keul.",
 quote="None of these allegations are true.|The White House, October 2026 (Newsweek)")

ev(id='scotus', date='2026-12-16', shown='December 16, 2026', kind='court', place='scotus', title='Carroll at the Supreme Court',
 text="The Supreme Court agrees to hear the Justice Department's bid to stand in for Trump as defendant in Carroll's second defamation case, on the ground that he spoke as president; the $83.3 million award hangs on it. It sets aside his own immunity petition for now. The $5 million verdict for sexual abuse is final, and paid.",
 sources=S("CNBC (Dec 16, 2026)|https://www.cnbc.com/2026/12/16/supreme-court-trump-carroll-appeal.html", "SCOTUSblog (Dec 2026)|https://www.scotusblog.com/2026/12/court-agrees-to-decide-whether-federal-government-may-take-president-trumps-place-in-and-dispose/"), also='pearl',
 media="video|_e8pwsOqYrA|ABC7 New York (December 16, 2026): the Supreme Court takes Trump's appeal.")

ev(id='override', date='2026-12-17', shown='December 17, 2026', kind='files', place='capitol', title='Congress overrides a veto',
 text="President Trump vetoes a second Epstein files law, meant to force out more of the files. On December 17 the House overrides him 415 to 5 and the Senate 98 to 1. Attorney General Blanche says the department will challenge parts of the law in court.",
 sources=S("CNBC (Dec 17, 2026)|https://www.cnbc.com/2026/12/17/trump-vetoes-epstein-files-bill.html"),
 media="video|K3at7uMetOY?start=24|Jimmy Kimmel Live, December 17, 2026. Comedy and opinion, not a source for this map.")

cols = ['id','date','shown','kind','place','title','text','sources','media','also','logs','quote','transcript']
with open(sys.argv[1], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(E)
print(len(E), 'steps')
