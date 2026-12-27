"""Builds index.html from FACTS and DAYS below. Edit the words here, then run: python3 build.py"""
import json, html
C = json.load(open("credits.json"))
E = html.escape
URL = "https://bylerent-bot.github.io/cascais-2027/"
D = "?check_in=2027-02-20&check_out=2027-02-27&adults=8&children=2"
AIR = "https://www.airbnb.com/rooms/"
FLY = "https://www.google.com/travel/flights?q=Flights%20from%20{}%20to%20LIS%20on%202027-02-19%20through%202027-02-27&curr=USD"
PENA = "https://www.parquesdesintra.pt/en/parks-monuments/park-and-national-palace-of-pena/"
REG = "https://www.regaleira.pt/en/destaques/2025-entrance-fees-2026/"
SEA = "https://tickets.oceanario.pt/en"
WIKI = "https://en.wikipedia.org/wiki/"
def a(t, u): return f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>'
FACTS = [
 ("House", a("Villa in Estoril", AIR + "29212767" + D) + "<br>6 bedrooms, each with its own bath, pool, $4,645. A 20-minute walk down to the beach, 6 minutes by car to Cascais."),
 ("Closer in", a("House in Cascais", AIR + "1143203478801611610" + D) + "<br>5 bedrooms, 5 baths, pool, 10-minute walk to the old center, $4,180"),
 ("Flights", a("Norfolk", FLY.format("ORF")) + " $873, " + a("Richmond", FLY.format("RIC")) + " $873, " + a("Austin", FLY.format("AUS")) + " $898<br>One stop each way. Everyone can meet at Washington Dulles and take the same flight to Lisbon."),
 ("Airport", "Lisbon, about 30 minutes away"),
 ("Driving", "One van and one car, for the day trips and getting into Cascais."),
 ("Weather", "Highs around 60°, with some rain likely. Too cold to swim."),
]
# day, date, title, line (may hold links), [(photo, label, link)]
DAYS = [
 ("Fri", "Feb 19", "Fly overnight", "Leave late afternoon or evening.", []),
 ("Sat", "Feb 20", "Arrive in Cascais", "Land around 10:20 AM. Lunch in the old center, an easy afternoon and an early dinner.", [("square", "The main square", WIKI + "Cascais")]),
 ("Sun", "Feb 21", "Old center and the beach", "Walk the lanes, the small beaches and the seafront path past the lighthouse to the cliffs at " + a("Boca do Inferno", WIKI + "Boca_do_Inferno") + ".", [("beach", "Town beach", WIKI + "Cascais"), ("street", "The old center", WIKI + "Cascais")]),
 ("Mon", "Feb 22", "Sintra", "Palaces in the hills, about 20 minutes away. Pena Palace (€20, ages 6 to 17 €18), lunch in town, then the gardens and spiral well at Regaleira (€20, ages 6 to 17 €15, 5 and under free). Steep in places. Book both ahead.", [("pena", "Pena Palace", PENA), ("well", "The well at Regaleira", REG)]),
 ("Tue", "Feb 23", "Golf or a free day", a("Oitavos Dunes", "https://oitavosdunes.com/course-overview/") + " is 18 holes by the ocean, under 10 minutes away. Golf guides list about €125 to €180 for 2026. For everyone else, the beaches and the seafront.", [("bay", "Cascais bay", WIKI + "Cascais")]),
 ("Wed", "Feb 24", "Lisbon", "About 20 minutes to the riverfront: the Jerónimos Monastery (€18) and Belém Tower (€15), both free for 12 and under. Then the old city and its yellow trams.", [("tower", "Belém Tower", WIKI + "Bel%C3%A9m_Tower"), ("abbey", "Jerónimos Monastery", WIKI + "Jer%C3%B3nimos_Monastery"), ("tram", "Lisbon's trams", WIKI + "Trams_in_Lisbon")]),
 ("Thu", "Feb 25", "Lisbon aquarium, or a free day", "One of Europe's largest aquariums, about 35 minutes away. From €27, or €34.90 with the cable car along the river.", [("aquarium", "Lisbon aquarium", SEA), ("river", "The aquarium from above", SEA)]),
 ("Fri", "Feb 26", "The edge of Europe", "Cabo da Roca, the westernmost point of mainland Europe, about 20 minutes away. Then the wide beach at Guincho and a last dinner in Cascais.", [("roca", "Cabo da Roca", WIKI + "Cabo_da_Roca"), ("guincho", "Guincho beach", WIKI + "Praia_do_Guincho")]),
 ("Sat", "Feb 27", "Fly home", "Late-morning or midday flights from Lisbon, home that evening.", []),
]
def shot(p, label, link):
    return f'<a class="shot" href="{E(link)}" target="_blank" rel="noopener"><img src="img/{p}.jpg" alt="{E(label)}" width="960" height="640" loading="lazy"><span>{E(label)}</span></a>'
days = "".join(
 f'<section class="day"><p class="date"><b>{d}</b> {dt}</p><div><h2>{E(t)}</h2>' + (f"<p>{l}</p>" if l else "")
 + (f'<div class="shots n{len(ph)}">' + "".join(shot(*x) for x in ph) + "</div>" if ph else "") + "</div></section>"
 for d, dt, t, l, ph in DAYS)
facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in FACTS)
used = ["hero"] + [x[0] for d in DAYS for x in d[4]]
cred = "".join(f'<li>{a(C[k]["by"], C[k]["page"])}, {E(C[k]["lic"])}</li>' for k in used)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Cascais, February 2027</title>
<meta property="og:title" content="Cascais, February 19 to 27"><meta property="og:description" content="A week in a beach town near Lisbon"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{--ink:#1d2a30;--soft:#586870;--line:#d5dcdf;--red:#94402f;--bg:#f5f7f7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
a{{color:var(--red)}}img{{display:block;width:100%;height:auto}}p{{margin:0}}
main,.head{{max-width:760px;margin:0 auto;padding:0 20px}}
.hero{{height:min(42vh,440px);object-fit:cover;object-position:50% 40%}}
.head{{padding-top:22px;padding-bottom:6px}}h1{{font-size:clamp(30px,8vw,44px);line-height:1.08;letter-spacing:-.02em;margin:0 0 6px}}
.head p,.day p{{color:var(--soft)}}
dl{{margin:20px 0 8px;border-top:1px solid var(--line)}}dl div{{display:grid;grid-template-columns:92px 1fr;padding:12px 0;border-bottom:1px solid var(--line)}}
dt{{color:var(--soft)}}dd{{margin:0}}dd a{{font-weight:600}}
.day{{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:24px 0;border-bottom:1px solid var(--line)}}
.day .date{{font-size:15px;line-height:1.3;padding-top:3px}}.date b{{display:block;color:var(--red);font-size:17px}}
h2{{font-size:21px;line-height:1.2;margin:0 0 3px}}
.shots{{display:grid;gap:10px;margin-top:12px}}.n2,.n4{{grid-template-columns:1fr 1fr}}.n3{{grid-template-columns:1fr 1fr}}.n3 .shot:first-child{{grid-column:1/-1}}
.shot{{display:block;text-decoration:none;font-weight:600;font-size:15px;line-height:1.25}}.shot img{{border-radius:8px;aspect-ratio:3/2;object-fit:cover}}.shot span{{display:block;padding:7px 0 2px;text-decoration:underline;text-underline-offset:3px}}
a:focus-visible{{outline:3px solid var(--red);outline-offset:3px}}
details{{padding:22px 0 40px;color:var(--soft);font-size:14px}}summary{{cursor:pointer;padding:6px 0}}ul{{padding-left:18px}}
</style></head><body>
<img class="hero" src="img/hero.jpg" alt="The lighthouse and the water at Cascais" width="960" height="640">
<div class="head"><h1>Cascais, Portugal</h1><p>A beach town near Lisbon. February 19 to 27, 2027. Nothing is booked yet.</p><dl>{facts}</dl></div>
<main>{days}<details><summary>Photo credits</summary><p>Prices checked December 27, 2026. Photos are from Wikimedia Commons, cropped to fit.</p><ul>{cred}</ul></details></main></body></html>'''
open("index.html", "w").write(page)
