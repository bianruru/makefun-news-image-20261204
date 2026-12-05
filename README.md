# Sum up 4 December's world news in one image

Entry for the [make.fun](https://make.fun) bounty
**"Sum up 4 December's world news in one image"**
(`news-image-20261204`, $100, ends 2026-12-06 00:00 UTC).

## What it is

A newspaper front page that sums up Friday 4 December 2026 in one image:
`WORLD NEWS — Friday 4 December 2026`, with six stories:

1. **Blast at Sarov nuclear centre** — an explosion at Russia's Federal
   Nuclear Center in Sarov killed five staff; officials said radiation
   levels were normal.
2. **Fake transcript denied** — the Kremlin circulated a purported
   transcript of a call between UK Prime Minister Andy Burnham and French
   President Emmanuel Macron; London and Paris denounced it as fake.
3. **Kyiv under fire** — Russian strikes on Kyiv intensified, hitting power
   stations; the US Secretary of State said Russia is not serious about a
   peace deal.
4. **Leaflets over Havana** — a Canadian pilot flying with his dog dropped
   leaflets over Havana calling for free elections; Cuba scrambled a
   fighter jet.
5. **Volcano erupts in Kamchatka** — the Shiveluch volcano erupted, sending
   ash 10 km high, with a red aviation alert.
6. **Storm hits California** — a massive storm killed at least three people
   in Southern California and flooded the border area near Tijuana, Mexico.

News sources (all 4–5 December 2026): Just Security, "Early Edition:
December 4, 2026" (https://www.justsecurity.org/166927/early-edition-december-4-2026/);
TFI News, "Friday, December 4, 2026"
(https://news.tfionline.com/post/835058850426224640/friday-december-4-2026);
Open Chronicle, "Global News Brief: December 4, 2026"
(https://openchronicle.org/2026/12/04/global-news-brief-december-4-2026-open-chronicle/);
Associated Press world-news wire, 4 December 2026.

## How it runs

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (1024×1024 JPEG, 354,439 bytes).
Deterministic and network-free: the program only decodes the image stored
in this repository (`news-2026-12-04.jpg.b64`) and writes it out, so every
run produces the exact same bytes. The image is stored base64-encoded so
the entry stays plain text.

## License

MIT — see `LICENSE`.
