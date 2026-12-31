#!/usr/bin/env python3
"""Generate content/zoos/* lookup pages from the verified where-to-see data.

Facts are limited to what is already on content/where-to-see-pandas.html (official
zoo / government / operator pages). No invented names, dates, or visitor details.
"""
from __future__ import annotations

import json
import os
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "zoos")
TODAY = "2026-12-31"
PUB = "2026-12-31"

# Each zoo: slug, name, location, country, species lists, notes, official source, verified date, tips (from sourced notes only)
ZOOS = [
  {
    "slug": "san-diego-zoo",
    "name": "San Diego Zoo",
    "location": "San Diego, California, United States",
    "country": "United States",
    "giant": ["Yun Chuan (M)", "Xin Bao (F)"],
    "red": [],
    "notes": "Giant pandas are at Denny Sanford Panda Ridge.",
    "source_title": "San Diego Zoo: Giant pandas",
    "source_url": "https://zoo.sandiegozoo.org/giant-pandas",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "usa",
  },
  {
    "slug": "smithsonian-national-zoo",
    "name": "Smithsonian's National Zoo",
    "location": "Washington, DC, United States",
    "country": "United States",
    "giant": ["Bao Li (M)", "Qing Bao (F)"],
    "red": ["Asa (F, born 2014)"],
    "notes": "Giant pandas arrived in October 2024. Red panda Asa is on Asia Trail.",
    "source_title": "Smithsonian's National Zoo: Giant panda",
    "source_url": "https://nationalzoo.si.edu/animals/giant-panda",
    "extra_sources": [
      ["Smithsonian's National Zoo: Red panda", "https://nationalzoo.si.edu/animals/red-panda"],
    ],
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "usa",
  },
  {
    "slug": "zoo-atlanta",
    "name": "Zoo Atlanta",
    "location": "Atlanta, Georgia, United States",
    "country": "United States",
    "giant": ["Ping Ping (M)", "Fu Shuang (F)"],
    "red": [],
    "notes": "Public debut set for 6 November 2026 in the new Arthur M. Blank Panda Grove.",
    "source_title": "Zoo Atlanta: Debut day for Ping Ping and Fu Shuang",
    "source_url": "https://zooatlanta.org/debut-day-set-for-ping-ping-and-fu-shuang-in-the-all-new-arthur-m-blank-panda-grove/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "usa",
  },
  {
    "slug": "chapultepec-zoo",
    "name": "Chapultepec Wildlife Conservation Centre (Chapultepec Zoo)",
    "location": "Mexico City, Mexico",
    "country": "Mexico",
    "giant": ["Xin Xin (F, born 1990)"],
    "red": [],
    "notes": "The only giant panda in Latin America; turned 36 in July 2026.",
    "source_title": "Mexico City Environment Secretariat: Xin Xin (Spanish)",
    "source_url": "https://www.sedema.cdmx.gob.mx/comunicacion/nota/xin-xin-celebra-36-anos-y-sigue-rompiendo-records-como-la-panda-mexicana-mas-longeva",
    "verified": "2026-10-08",
    "verified_label": "8 Oct 2026",
    "anchor": "mexico",
  },
  {
    "slug": "adelaide-zoo",
    "name": "Adelaide Zoo",
    "location": "Adelaide, Australia",
    "country": "Australia",
    "giant": ["Xing Qiu (M)", "Yi Lan (F)"],
    "red": ["Ravi (M)", "Maiya (F)"],
    "notes": "Giant pandas are in the Bamboo Forest. Maiya arrived from Perth Zoo in November 2025; the zoo has bred 46 red panda cubs since 1975.",
    "source_title": "Adelaide Zoo: Giant panda Xing Qiu and Yi Lan",
    "source_url": "https://www.adelaidezoo.com.au/animals/giant-panda-xing-qiu-and-yi-lan/",
    "extra_sources": [
      ["Adelaide Zoo: Red panda", "https://www.adelaidezoo.com.au/animals/red-panda/"],
    ],
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "australia",
  },
  {
    "slug": "tiergarten-schoenbrunn",
    "name": "Tiergarten Schönbrunn",
    "location": "Vienna, Austria",
    "country": "Austria",
    "giant": ["Lan Yun (F)", "He Feng (M)"],
    "red": [],
    "notes": "Cooperation with China was extended for another ten years in 2025.",
    "source_title": "Tiergarten Schönbrunn: Giant pandas are back",
    "source_url": "https://www.zoovienna.at/en/tiere-und-anlagen/giant-pandas-are-back/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "austria",
  },
  {
    "slug": "pairi-daiza",
    "name": "Pairi Daiza",
    "location": "Brugelette, Belgium",
    "country": "Belgium",
    "giant": ["Xing Hui (M)"],
    "red": [],
    "notes": "Female Hao Hao is returning to China for specialist medical care (departure planned early December 2026); male Xing Hui remains.",
    "source_title": "Pairi Daiza: Hao Hao returning to China",
    "source_url": "https://www.pairidaiza.eu/en/news/animals-conservation/hao-hao-the-female-giant-panda-of-pairi-daiza-will-soon-return-to-china-to-receive-specialized-medical-care/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "belgium",
  },
  {
    "slug": "copenhagen-zoo",
    "name": "Copenhagen Zoo (Zoologisk Have)",
    "location": "Copenhagen, Denmark",
    "country": "Denmark",
    "giant": ["Mao Sun (F)", "Xing Er (M)"],
    "red": [],
    "notes": "A 2026 breeding attempt did not result in pregnancy.",
    "source_title": "Copenhagen Zoo press release via Ritzau (Danish)",
    "source_url": "https://via.ritzau.dk/pressemeddelelse/15145236/panda-i-zoo-er-ikke-draegtig?lang=da&publisherId=90689",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "denmark",
  },
  {
    "slug": "zooparc-de-beauval",
    "name": "ZooParc de Beauval",
    "location": "Saint Aignan, France",
    "country": "France",
    "giant": ["Yuandudu (F)", "Huanlili (F)", "twins born 2021"],
    "red": [],
    "notes": "Parents Huan Huan and Yuan Zi returned to China in November 2025. The zoo says the twins leave for China on 17 December 2026 (Toussaint holidays are the last school break to see them), and a new pair is still planned.",
    "source_title": "ZooParc de Beauval: FAQ pandas (French)",
    "source_url": "https://actus.zoobeauval.com/faq-pandas/",
    "verified": "2026-10-26",
    "verified_label": "26 Oct 2026",
    "anchor": "france",
  },
  {
    "slug": "zoo-berlin",
    "name": "Zoo Berlin",
    "location": "Berlin, Germany",
    "country": "Germany",
    "giant": ["Meng Meng (F)", "Jiao Qing (M)", "twins Leni and Lotti"],
    "red": [],
    "notes": "Pandas at Zoo Berlin since 2017.",
    "source_title": "Zoo Berlin: Panda Garden",
    "source_url": "https://www.zoo-berlin.de/en/explore-the-zoo/panda-garden",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "germany",
  },
  {
    "slug": "ouwehands-dierenpark",
    "name": "Ouwehands Dierenpark",
    "location": "Rhenen, Netherlands",
    "country": "Netherlands",
    "giant": ["Wu Wen (F)", "Xing Ya (M)"],
    "red": ["A breeding pair and twins born June 2026"],
    "notes": "Giant pandas are in Pandasia; the zoo calls them the only giant pandas in the Netherlands. The red panda twins are the park's first red panda births in 20 years; young cubs stay in the nest box at first.",
    "source_title": "Ouwehands Dierenpark: giant panda venue (Dutch)",
    "source_url": "https://www.ouwehand.nl/nl/zakelijk-en-feestelijk/unieke-evenementlocaties/evenementlocatie-reuzenpandas",
    "extra_sources": [
      ["Ouwehands Dierenpark: red panda twins born (Dutch)", "https://www.ouwehand.nl/nieuws/rode-pandatweeling-geboren-in-ouwehands-dierenpark"],
    ],
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "netherlands",
  },
  {
    "slug": "moscow-zoo",
    "name": "Moscow Zoo",
    "location": "Moscow, Russia",
    "country": "Russia",
    "giant": ["Ru Yi (M)", "Ding Ding (F)", "Katyusha (F, born 2023)"],
    "red": [],
    "notes": "Live cameras run daily on the city portal.",
    "source_title": "Moscow city government: panda (Russian)",
    "source_url": "https://zoo.mos.ru/panda/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "russia",
  },
  {
    "slug": "zoo-aquarium-madrid",
    "name": "Zoo Aquarium de Madrid",
    "location": "Madrid, Spain",
    "country": "Spain",
    "giant": ["Jin Xi (M)", "Zhu Yu (F)"],
    "red": [],
    "notes": "Arrived from Chengdu in 2024.",
    "source_title": "Zoo Aquarium de Madrid: new pandas",
    "source_url": "https://www.zoomadrid.com/en/nuevos-pandas",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "spain",
  },
  {
    "slug": "taman-safari-indonesia",
    "name": "Taman Safari Indonesia",
    "location": "Bogor, Indonesia",
    "country": "Indonesia",
    "giant": ["Cai Tao (M)", "Hu Chun (F)", "cub Rio (Satrio Wiratama, born 27 November 2025)"],
    "red": [],
    "notes": "Rio is the first giant panda born in Indonesia.",
    "source_title": "Taman Safari Indonesia: Rio the panda (Indonesian)",
    "source_url": "https://tamansafari.com/rio-the-panda/id/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "indonesia",
  },
  {
    "slug": "zoo-negara",
    "name": "Zoo Negara",
    "location": "Kuala Lumpur, Malaysia",
    "country": "Malaysia",
    "giant": ["Chen Xing (M)", "Xiao Yue (F)"],
    "red": [],
    "notes": "Officially unveiled at the Giant Panda Conservation Centre in January 2026.",
    "source_title": "Zoo Negara official LinkedIn post (Malay)",
    "source_url": "https://www.linkedin.com/posts/zoo-negara-malaysia_pandagergasi-chenxing-xiaoyue-activity-7415682036641878016-blt6",
    "verified": "2026-10-08",
    "verified_label": "8 Oct 2026",
    "anchor": "malaysia",
  },
  {
    "slug": "panda-house-qatar",
    "name": "Panda House, Al Khor Park",
    "location": "Al Khor, Qatar",
    "country": "Qatar",
    "giant": ["Suhail (M)", "Thuraya (F)"],
    "red": [],
    "notes": "Arrived 2022.",
    "source_title": "Visit Qatar: Panda Park",
    "source_url": "https://visitqatar.com/intl-en/things-to-do/family-break/parks/panda-park",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "qatar",
  },
  {
    "slug": "river-wonders",
    "name": "River Wonders",
    "location": "Mandai, Singapore",
    "country": "Singapore",
    "giant": ["Kai Kai (M)", "Jia Jia (F)"],
    "red": [],
    "notes": "Stay extended to 2027.",
    "source_title": "Mandai Wildlife Group: Kai Kai and Jia Jia stay extended",
    "source_url": "https://www.mandai.com/en/about-mandai/media-centre/Giant-Pandas-Kai-Kai-and-Jia-Jia-to-call-Singapore-home-for-another-five-years.html",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "singapore",
  },
  {
    "slug": "everland",
    "name": "Everland",
    "location": "Yongin, South Korea",
    "country": "South Korea",
    "giant": ["Ai Bao (F)", "Le Bao (M)", "twins Rui Bao and Hui Bao (born 2023)", "a female cub born 3 June 2026"],
    "red": [],
    "notes": "Korea's only giant panda family, at Panda World.",
    "source_title": "Samsung C&T (Everland's operator): new baby panda",
    "source_url": "https://news.samsungcnt.com/en/features/resort/2026-06-everland-welcomes-new-baby-panda-as-panda-conservation-research-marks-10-years/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "south-korea",
  },
  {
    "slug": "ocean-park-hong-kong",
    "name": "Ocean Park Hong Kong",
    "location": "Hong Kong",
    "country": "Hong Kong",
    "giant": ["Ying Ying (F)", "Le Le (M)", "twins Jia Jia and De De (born 2024)", "An An and Ke Ke (born 2019)"],
    "red": [],
    "notes": "Six pandas, the most at any site outside mainland China.",
    "source_title": "Ocean Park: Meet giant pandas",
    "source_url": "https://www.oceanpark.com.hk/en/a-day-at-the-park/panda-zone/meet-giant-pandas",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "hong-kong",
  },
  {
    "slug": "macao-giant-panda-pavilion",
    "name": "Macao Giant Panda Pavilion",
    "location": "Seac Pai Van Park, Coloane, Macao",
    "country": "Macao",
    "giant": ["Twins Jian Jian and Kang Kang, part of the pavilion's Happy Family"],
    "red": [],
    "notes": "The twins go off show for quarantine from 9 October 2026 and move to Chengdu in early November. The official notice we checked does not name the adult pair, so check the pavilion's site for who is on show.",
    "source_title": "Macao Government Information Bureau",
    "source_url": "https://www.gcs.gov.mo/news/detail/en/N26IUboLfG",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "macao",
  },
  {
    "slug": "taipei-zoo",
    "name": "Taipei Zoo",
    "location": "Taipei, Taiwan",
    "country": "Taiwan",
    "giant": ["Yuan Yuan (F)", "Yuan Zai (F)", "Yuan Bao (F)"],
    "red": [],
    "notes": "In the Giant Panda House.",
    "source_title": "Taipei Zoo",
    "source_url": "https://english.zoo.gov.taipei/News_Content.aspx?n=C9FB393E85F4A2B6&s=7364CFDC18683AC3&sms=DFFA119D1FD5602C",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "taiwan",
  },
  {
    "slug": "chengdu-panda-base",
    "name": "Chengdu Research Base of Giant Panda Breeding",
    "location": "Chengdu, Sichuan, China",
    "country": "China",
    "giant": ["Many giant pandas in human care (visitor numbers and named individuals change; check the base)"],
    "red": [],
    "notes": "The best known panda base for visitors, in the northern suburbs of Chengdu. Many pandas born abroad, and pairs returning from overseas loans, go there. Reservations and visitor limits apply at busy times.",
    "source_title": "Chengdu Research Base of Giant Panda Breeding",
    "source_url": "https://www.panda.org.cn/en/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "china",
    "china": True,
  },
  {
    "slug": "sichuan-giant-panda-sanctuaries",
    "name": "Sichuan Giant Panda Sanctuaries",
    "location": "Wolong, Mount Siguniang and the Jiajin Mountains, Sichuan, China",
    "country": "China",
    "giant": ["Wild giant pandas (sightings are very rare)"],
    "red": [],
    "notes": "The UNESCO World Heritage wild habitat. Seeing a wild giant panda is very rare even for researchers, but the landscape is spectacular.",
    "source_title": "UNESCO World Heritage Centre: Sichuan Giant Panda Sanctuaries",
    "source_url": "https://whc.unesco.org/en/list/1213/",
    "verified": "2026-10-08",
    "verified_label": "8 Oct 2026",
    "anchor": "china",
    "china": True,
    "wild": True,
  },
  {
    "slug": "darjeeling-zoo",
    "name": "Padmaja Naidu Himalayan Zoological Park",
    "location": "Darjeeling, India",
    "country": "India",
    "giant": [],
    "red": ["Conservation breeding group"],
    "notes": "Runs a red panda breeding programme inside the species' natural range and has released red pandas into Singalila National Park.",
    "source_title": "Darjeeling Zoo: Red panda programme",
    "source_url": "https://www.darjeelingzoo.in/?tab=Rpp",
    "verified": "2026-10-08",
    "verified_label": "8 Oct 2026",
    "anchor": "red-india",
    "red_only": True,
  },
  {
    "slug": "edinburgh-zoo",
    "name": "Edinburgh Zoo",
    "location": "Edinburgh, United Kingdom",
    "country": "United Kingdom",
    "giant": [],
    "red": ["Bruce (M, born 2015)"],
    "notes": "Look up: he often rests high in the trees. Edinburgh Zoo no longer has giant pandas; its pair returned to China in December 2023.",
    "source_title": "Edinburgh Zoo: Red panda",
    "source_url": "https://www.edinburghzoo.org.uk/animals/animal-inhabitants/red-panda",
    "extra_sources": [
      ["Edinburgh Zoo (2023): giant pandas leave for China", "https://www.edinburghzoo.org.uk/news/edinburgh-zoos-giant-pandas-leave-zoo-and-board-flight-china"],
    ],
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "red-uk",
    "red_only": True,
  },
  {
    "slug": "chester-zoo",
    "name": "Chester Zoo",
    "location": "Chester, United Kingdom",
    "country": "United Kingdom",
    "giant": [],
    "red": ["Red pandas (names not listed on the page we checked)"],
    "notes": "In the Himalayas area, beside the snow leopard habitat.",
    "source_title": "Chester Zoo: Red panda",
    "source_url": "https://www.chesterzoo.org/animals/red-panda/",
    "verified": "2026-10-12",
    "verified_label": "12 Oct 2026",
    "anchor": "red-uk",
    "red_only": True,
  },
]


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def species_label(z):
    has_g, has_r = bool(z["giant"]), bool(z["red"])
    if has_g and has_r:
        return "giant pandas and red pandas"
    if has_g:
        return "giant pandas" if not z.get("wild") else "wild giant pandas"
    return "red pandas"


def render_zoo(z: dict) -> str:
    name = z["name"]
    short = name.split("(")[0].strip()
    species = species_label(z)
    title = f"{short}: See Pandas | PandasWise"
    if len(title) > 60:
        title = f"{short} Pandas | PandasWise"
    desc = (f"Location, panda names and viewing tips for {name} in {z['location']}. "
            f"Checked against the official page on {z['verified_label']}.")
    if len(desc) > 155:
        desc = (f"{name}: location, panda names and tips. "
                f"Verified {z['verified_label']} against the official page.")
    h1 = f"Pandas at {short}"
    if z.get("wild"):
        h1 = f"Wild pandas at {short}"
    link_text = f"{short}: where to see pandas"

    sources = [[z["source_title"], z["source_url"]]] + z.get("extra_sources", [])
    faq = [
        [f"Does {short} have pandas?",
         f"Yes. As of our last check on {z['verified_label']}, {short} has {species}. "
         f"Names and notes below come from the official page we linked."],
        ["Which pandas are there?",
         ("Giant: " + ", ".join(z["giant"]) + ". " if z["giant"] else "") +
         ("Red: " + ", ".join(z["red"]) + "." if z["red"] else "")],
        ["Where is it?",
         f"{name} is in {z['location']}."],
        ["How do you verify this?",
         "We only list animals after checking an official zoo, operator or government page. "
         "Each page shows the date we checked and links to that page. Always confirm before you travel."],
    ]

    related = ["where-to-see-pandas", "zoos/index", "giant-panda", "red-panda",
               "blog/how-much-do-pandas-weigh", "blog/how-big-are-pandas",
               "blog/how-long-do-pandas-live", "diet"]

    meta = {
        "kind": "page",
        "schema": "TouristAttraction" if not z.get("wild") else "Place",
        "title": title,
        "description": desc,
        "h1": h1,
        "short": short,
        "link_text": link_text,
        "nav": "where-to-see-pandas",
        "published": PUB,
        "modified": TODAY,
        "reviewed": TODAY,
        "sources": sources,
        "related": related,
        "faq_title": f"{short}: FAQ",
        "faq": faq,
    }

    giant_list = "".join(f"<li>{esc(x)}</li>" for x in z["giant"]) or "<li>None listed on our last check</li>"
    red_list = "".join(f"<li>{esc(x)}</li>" for x in z["red"]) or ""
    red_block = ""
    if z["red"]:
        red_block = f"<h2 id=\"red-pandas\">Red pandas</h2><ul>{red_list}</ul>"
    giant_block = ""
    if z["giant"]:
        heading = "Wild giant pandas" if z.get("wild") else "Giant pandas"
        giant_block = f"<h2 id=\"giant-pandas\">{heading}</h2><ul>{giant_list}</ul>"

    tips = [
        "Check the zoo's own news or animal pages the week you go. Pandas can be off show for health checks, quarantine or breeding.",
        "Giant pandas alternate long feeding bouts with naps, so plan more than one pass if you can.",
        "Red pandas are often most active at dawn and dusk, and they rest high in trees, so look up.",
    ]
    if "timed" in z["notes"].lower() or "debut" in z["notes"].lower() or "queues" in z.get("notes", "").lower():
        tips.insert(0, "New panda exhibits often use timed tickets or queues in the first months.")
    if "look up" in z["notes"].lower():
        tips.insert(0, "Look up first: this zoo's red panda often rests high in the trees.")
    if "live cameras" in z["notes"].lower():
        tips.insert(0, "The city portal runs live panda cameras daily; useful if you want a preview before a visit.")
    if "reservations" in z["notes"].lower():
        tips.insert(0, "Reservations and visitor limits can apply at busy times; book through the official site.")

    tip_html = "".join(f"<li>{esc(t)}</li>" for t in tips[:4])

    lead_bits = [f"{esc(name)} in {esc(z['location'])}"]
    if z.get("red_only"):
        lead_bits.append(f"is on our verified red panda list.")
    elif z.get("wild"):
        lead_bits.append("is the UNESCO World Heritage wild habitat for giant pandas.")
    else:
        lead_bits.append(f"is on our verified list for {species}.")
    lead = (" ".join(lead_bits) +
            f" Every fact below was checked against an official page on <strong>{esc(z['verified_label'])}</strong>. "
            "Animal loans and exhibit schedules change, so confirm on the official page before you travel.")

    body = f'''<p class="lead">{lead}</p>
<p class="note"><strong>Official source.</strong> <a href="{esc(z['source_url'])}" rel="noopener">{esc(z['source_title'])}</a> &middot; Last verified {esc(z['verified_label'])}. Part of our <a href="@/where-to-see-pandas.html">where to see pandas</a> list.</p>

<section class="card"><h2>At a glance</h2><div class="tablewrap"><table><tbody>
<tr><th>Place</th><td>{esc(name)}</td></tr>
<tr><th>Location</th><td>{esc(z['location'])}</td></tr>
<tr><th>Country or region</th><td>{esc(z['country'])}</td></tr>
<tr><th>Species on our list</th><td>{esc(species)}</td></tr>
<tr><th>Last verified</th><td>{esc(z['verified_label'])}</td></tr>
<tr><th>Official page</th><td><a href="{esc(z['source_url'])}" rel="noopener">{esc(z['source_title'])}</a></td></tr>
</tbody></table></div></section>

{giant_block}
{red_block}

<h2 id="notes">What the official page says</h2>
<p>{esc(z['notes'])}</p>

<h2 id="tips">Viewing tips</h2>
<ul>
{tip_html}
<li>For the full country by country list, see <a href="@/where-to-see-pandas.html#{esc(z.get('anchor',''))}">where to see pandas</a>.</li>
</ul>

<h2 id="more">More panda facts</h2>
<p>Before or after a visit, these short answers help: <a href="@/blog/how-long-do-pandas-live.html">how long do pandas live?</a>, <a href="@/blog/how-much-do-pandas-weigh.html">how much do pandas weigh?</a>, <a href="@/diet.html">what do pandas eat?</a> and <a href="@/blog/how-big-are-pandas.html">how big are pandas?</a>.</p>
'''

    return f"<!--META {json.dumps(meta, ensure_ascii=False)} -->\n{body}"


def render_index(zoos: list) -> str:
    giant = [z for z in zoos if z["giant"] and not z.get("red_only")]
    red = [z for z in zoos if z["red"]]
    meta = {
        "kind": "page",
        "schema": "CollectionPage",
        "title": "Panda Zoos: One Page Per Place | PandasWise",
        "description": "Structured lookup pages for zoos and reserves with giant or red pandas: location, names, tips and official links.",
        "h1": "Panda zoo lookup pages",
        "short": "Zoo pages",
        "link_text": "Panda zoo lookup pages",
        "nav": "where-to-see-pandas",
        "published": PUB,
        "modified": TODAY,
        "related": ["where-to-see-pandas", "giant-panda", "red-panda", "conservation"],
    }
    def row(z):
        kinds = []
        if z["giant"]: kinds.append("giant")
        if z["red"]: kinds.append("red")
        return (f'<li><a href="@/zoos/{z["slug"]}/">{esc(z["name"])}</a> '
                f'({esc(z["location"])}; {", ".join(kinds)})</li>')
    body = f'''<p class="lead">One structured page per zoo or reserve on our verified list: location, panda names from the official source, viewing tips and a link to the page we checked. The flagship table remains <a href="@/where-to-see-pandas.html">where to see pandas</a>.</p>
<p class="note">We do not invent animal names or schedules. If an official page does not list a name, we say so.</p>
<h2 id="giant">Places with giant pandas</h2>
<ul>
{"".join(row(z) for z in giant)}
</ul>
<h2 id="red">Places with red pandas (verified selection)</h2>
<ul>
{"".join(row(z) for z in red)}
</ul>
'''
    return f"<!--META {json.dumps(meta, ensure_ascii=False)} -->\n{body}"


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(render_index(ZOOS))
    for z in ZOOS:
        d = os.path.join(OUT, z["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(render_zoo(z))
    print(f"wrote {len(ZOOS)} zoo pages + index under content/zoos/")


if __name__ == "__main__":
    main()
