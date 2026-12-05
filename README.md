# Sum up 4 December's world news in one image

Entry for the [make.fun](https://make.fun) bounty
**"Sum up 4 December's world news in one image"**
(`news-image-20261204`, $100, ends 2026-12-06 00:00 UTC).

## What it is

A newspaper front page that sums up Friday 4 December 2026 in one image:
`WORLD NEWS — Friday 4 December 2026`, with **24 stories** — 16 main
stories in a five-row grid plus an 8-item "IN BRIEF" strip. The page is
drawn programmatically (Pillow), so every headline is crisp and legible.
v4 adds visuals so the page is not pure text: the lead panel is "THE
TOLL" — the Sarov "5" plus a four-bar chart (Kyiv 10 killed, 15 ships
hit in Hormuz, California 3 killed, 8 US drones lost); a "BY THE
NUMBERS" stat-table strip (20,000 tents flooded in Gaza, 4,000 flood
dead in Nepal, 5.6M in poverty in France, $163bn tech exports from
Mexico, the Democrats' 260th House seat); and small drawn pictorial
motifs in five panels (explosion over Kyiv, a ship in Hormuz, a storm
cloud over California, the Kamchatka volcano, tents in Gaza). All
figures are the verified story figures. The stories and layout are
otherwise unchanged from v3.

### Lead story

1. **Blast at Sarov nuclear centre** — an explosion at Russia's Federal
   Nuclear Center in Sarov killed five staff; officials said radiation
   levels were normal and there was no threat to the public.

### Main stories

2. **Kyiv under fire** — Russian strikes battered the capital — an opera
   house, a shopping mall and power stations hit; at least 10 killed in
   Kyiv and its suburbs.
3. **Fake transcript denied** — the Kremlin circulated a bogus transcript
   of a call between UK Prime Minister Andy Burnham and French President
   Emmanuel Macron; London and Paris denounced it as fake.
4. **Poland warns NATO air defence is too thin** — Poland's military chief
   said the alliance lacks air-defence systems after three Russian cruise
   missiles entered Polish airspace.
5. **Houthi strike kills Syrian navy chief** — Houthis hit a Saudi base,
   killing Syria's navy commander and three officers in the first
   confirmed Syrian deployment there.
6. **15 ships hit in Hormuz** — Iran has struck at least 15 commercial
   ships in the Strait since mid-November; the US has lost eight drones
   in a month.
7. **Hezbollah unrest grips Beirut** — supporters blocked roads with
   burning tyres and clashed with police for a second night over the
   crackdown on the group's weapons.
8. **Gaza: 20,000 tents flooded** — a winter storm flooded or damaged more
   than 20,000 displacement tents; over 2,000 damaged buildings risk
   collapse.
9. **Leaflets over Havana** — a Canadian pilot flying with his dog dropped
   leaflets over Havana calling for free elections; Cuba scrambled a
   fighter jet.
10. **Storm hits California** — a massive storm killed at least three
    people in Southern California and flooded the border area near
    Tijuana, Mexico.
11. **Democrats take 260th House seat** — Jake Johnson flipped Minnesota's
    1st District, giving Democrats their largest House majority since
    1990.
12. **Nepal declares 4,000 flood dead** — Nepal declared 3,915 people
    missing since August's floods dead — including 623 foreigners —
    clearing the way for compensation.
13. **Volcano erupts in Kamchatka** — the Shiveluch volcano erupted,
    sending ash 10 km high, with a red aviation alert.
14. **Mexico's tech exports surge** — computer exports tripled to $163bn
    in nine months; Mexico overtook Taiwan as the top AI-server exporter
    to the US.
15. **Huang grilled in Senate** — Nvidia chief Jensen Huang faced a public
    hearing over chip exports and an alleged affair with a Chinese spy.
    Trump defended him.
16. **France poverty at 20-year high** — 5.6 million people live in
    poverty in metropolitan France — the highest in 20 years, at 8.8%
    of the population.

### In brief

17. Rubio: Russia "not serious" about a peace deal.
18. Russia expands bases on NATO's north-east flank.
19. UK charges three over steel-plant break-in bid.
20. Gates: major cyberattacks will hit weekly.
21. ICE arrests creator who rafted the LA River.
22. Judge frees Princeton student held by ICE.
23. Shipping carbon-price talks fail, delayed to 2029.
24. AI names mystery sketch artist in 22 minutes.

News sources (all 4–5 December 2026): Just Security, "Early Edition:
December 4, 2026" (https://www.justsecurity.org/166927/early-edition-december-4-2026/);
TFI News, "Friday, December 4, 2026"
(https://news.tfionline.com/post/835058850426224640/friday-december-4-2026);
Open Chronicle, "Global News Brief: December 4, 2026"
(https://openchronicle.org/2026/12/04/global-news-brief-december-4-2026-open-chronicle/);
Associated Press and Reuters wires, 4 December 2026.

## How it runs

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (1024×1024 JPEG, 318,917 bytes).
Deterministic and network-free: the program only decodes the image stored
in this repository (`news-2026-12-04.jpg.b64`) and writes it out, so every
run produces the exact same bytes. The image is stored base64-encoded so
the entry stays plain text.

## License

MIT — see `LICENSE`.
