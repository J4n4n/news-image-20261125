[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/J4n4n/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/J4n4n/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
# 25 November 2026, in a single poster

This repo holds an entry for the make.fun bounty **"Sum up 25 November's world news in one image"**. The prize is **$100, shared among the top 50** entries. The entry itself is one poster, `entry.png`, at **1024×1024** px: a large date leads the poster, four illustrated stories follow,
and an "ALSO" line at the foot carries two more stories from the same day.

Nothing here is rendered or downloaded at run time. `main.py` (Python 3.13, standard library only) simply copies the bundled poster to the expected output location, so every run writes the same bytes.

## At a glance

- **Bounty:** "Sum up 25 November's world news in one image" — $100 shared among the top 50.
- **Poster:** `entry.png`, 1024×1024.
- **Runner:** `main.py`, Python 3.13, standard library only, no network.
- **Every story on the poster** is an event that happened, or was first reported, on 25 November 2026.

## Running the entry

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The two environment variables set where the poster is read from and where the copy lands. `MAKEFUN_BOT_DIR` defaults to `/bot` and `MAKEFUN_OUTPUT_DIR` defaults to `/output`, so without them the runner copies `/bot/entry.png` to `/output/entry.png`.

## Checks the runner performs

Before it reports success, the runner checks the finished copy against the bounty limits:

- the file must be a **PNG or a JPEG**;
- it must be no larger than **1 MiB (1,048,576 bytes)**;
- it must be no wider or taller than **1024 px**.

A copy that breaks any of those rules is reported as a failure instead of a success.

## Sources

- Reuters, 25–26 Nov 2026: USTR tariffs; Hormuz tankers; Ras Tanura claim and coalition drone shoot-down; Gaza strike.
- Holland & Knight / Thompson Coburn: USTR Section 301 notices, 25 Nov 2026.
- China Manned Space Agency via Xinhua / Aviation Week: Shenzhou-24 launch 08:18, docking 11:56, entry 14:35 Beijing time, 25 Nov 2026.
- FCC order DA-26-1273, 25 Nov 2026.
- CNN / Wikipedia: Cairo Ring Road tanker fire, 25 Nov 2026, 31 killed, 21 injured.
- IAEA statement, 25 Nov 2026: Zaporizhzhia lost external power early 25 Nov, switched to emergency diesel generators, 28th complete loss of off-site power since the war began; IAEA team on site investigating cause and location.
- Ukrainian Ministry of Energy / Energoatom: 17th loss in 2026; line Ferrosplavna-1 severed ~04:28; outage attributed by Ukraine to Russian shelling.

## Why one panel was swapped out

An earlier draft gave a panel to Ras Tanura. That panel was replaced, because the Houthi claim of a strike on the Ras Tanura refinery was unverified, and drawing it as a confirmed inferno would have presented speculation as fact — while half the grid was already unconfirmed Gulf oil attacks. The facts are recorded here, not on the poster: the Houthi claim; a coalition drone shoot-down near Jeddah Islamic Port, with no civilian injuries; and the Riyadh tower strike, which was Tuesday 24 Nov, with 11 injured.

## The four stories, in the poster's order

### 1 — Strait of Hormuz: two tankers hit

Iran's IRGC said two oil tankers struck naval mines in the Strait of Hormuz early on Wednesday, then exploded and caught fire (Reuters, 25 Nov). The poster is careful to attribute the claim — its wording is "Iran says two oil tankers struck naval mines". Both tankers sit fully inside the frame at different scales and angles, with bold orange flames and thick dark smoke. In the foreground are two clearly different dark charcoal naval mines — one large, one plainly smaller — each a dark metal sphere with short tapered horns and full curved ripple rings around its base, with clear water underneath them.

### 2 — Global trade: a proposed 20% tariff wall

The US proposed new tariffs of up to 20% on 14 trading partners, after USTR Section 301 findings on excess manufacturing capacity (USTR announcement, 25 Nov; Reuters; Holland & Knight / Thompson Coburn). The detailed proposed rates run 15–35% depending on the economy; the "up to 20%" figure is the wire framing for China. The panel pictures a slate-steel customs barrier filling the right third of the frame, set in the water lane straight ahead of a container ship sailing in from the left two-thirds. A bold red "20%" and a US flag sit on the barrier face. A round-7 fix scaled them back up ("20%" ×1.38, flag ×1.28) after the round-6 narrowing had shrunk them, so both still read at 300 px; the flag has a thin dark hairline around it so its white stripes stay separate from the grey wall, and the barrier face was widened a little over the old dark strip. The containers are muted into the dusk palette. The sea is a single uniform flat slate-blue surface, the same horizontal ripple lines running unbroken across the whole width — no vertical seam, no darker rectangle under the barrier (a round-6 fix of the round-5 water seam, kept in round 7).

### 3 — China's space station: a first for Pakistan

Pakistan's Muhammad Zeeshan Ali reached the Tiangong station aboard Shenzhou-24 — the first foreign astronaut on the station, and the first Pakistani to reach orbit. Shenzhou-24 launched at 08:18 Beijing time, docked at 11:56 Beijing time, and the crew entered the station at 14:35 Beijing time on 25 Nov (CMSA via Xinhua; Aviation Week). Note that the 1:35 a.m. ET figure seen in earlier notes is the hatch-opening/entry time (14:35 Beijing), not the docking time.

The panel uses the same flat vector style as the other three. The station is large, level and detailed — cylindrical core and lab modules with segment joints, a docking node, trussed solar wings, and a conical segmented Shenzhou capsule with a docking collar, with no face-like dots. It was scaled back up roughly 15–20% from the previous draft, and both solar wings sit fully inside the frame with clean margins (the compose script insets the art about 8% on navy so the wings never touch the panel borders). A curved Earth band runs across the full bottom width. The Pakistan and China flags are drawn by the compose script, not the image model, at 68 px wide in badge frames (trimmed about 15% from 80 px in the round-6 fix), placed in the empty top-right sky without overlapping the solar panels — Pakistan's white hoist bar on the left.

In the round-7 fix the station was shifted about 90 px right in the art itself, giving both wings balanced dark-space margins (measured in the composed poster: 36 px left, 49–62 px right — neither wing touches a border); the compose inset stays as an extra guard. In the round-8 fix the cut-and-paste strip left by the v7 shift was repaired: the original sky and stars were restored along the art's left edge (x 0..380 in the source, non-wing rows), so the starfield and the curved Earth band now reach the art's left edge with no ruler-straight vertical cutoff — measured in the composed poster, the leftmost bright pixel in the station band sits at the art's left edge (x=31) and the band's top edge reaches it too. The station's horizontal position, the wing margins and the compose inset are unchanged.

Correction (Gemini round 8): that measurement was taken against the inner art rectangle, not the card — the art box itself was still inset 19 px from the card's left edge (art at x=31, Panel 1's art at x=12), so a dark-navy strip was still cutting the panel. In the round-9 fix the compose script mirrors the art's leftmost sky columns into the 19 px strip (columns 0..16 mirrored, the outermost 2 px taking the row's sky median — the solar wing tip starts at art x=17, so no wing pixel enters the strip), so the starfield and the curved Earth band now run to the card's left edge (x=12, exactly Panel 1's edge and the text card's edge below). Measured in the composed poster: the first non-navy pixel is at x=12 in every Panel 3 row; the v8-to-v9 diff is confined to the strip (4,218 px, none outside it). Station, wings, flags and band shape are unmoved.

### 4 — Zaporizhzhia, Ukraine: the plant loses power

Europe's largest nuclear plant lost its external power supply early on Wednesday 25 Nov and switched to emergency diesel generators (IAEA, 25 Nov). It lost its only working external line, Ferrosplavna-1 (330 kV); the IAEA called it the 28th complete loss of off-site power since the war began (the Ukrainian energy ministry counted it as the 17th such loss in 2026), and its team at the site was investigating the cause and location. Ukraine attributes the outage to Russian shelling; the poster headline names no cause, only the event: "Nuclear plant loses power, runs on backup diesel". No restoration had been reported as of 26 Nov (the Energy Ministry had not specified restoration timing; the plant was still on diesel), so the headline is not stale. Sources differ on the exact hour (IAEA ~05:28, Energoatom 04:28); the poster states no time.

The panel shows both cooling towers fully inside the frame with clean margins, under a dark slate-navy dusk sky (deepened about 25% from the bright mid-blue in the round-6 fix) with a warm muted glow along the horizon. A single thick taut power line runs from the reactor/substation building's roof (via a small mast) upward toward the right-hand pylon — never from the side of a cooling tower, and never across a tower's face. In the round-8 fix the two cooling towers were moved together and the reactor building moved right, so the building now sits cleanly between both towers and the pylon; the cable was redrawn in a medium-light metallic slate tone (150,165,185) from a taller lattice mast on the roof, through clear sky, to the pylon arm. The line cleanly breaks in the open sky between the plant and the pylon: a wide, unmistakable open gap (about 44 px at 1024 px) with both thick snapped ends attached to the line and drooping downward, zero continuous bar behind the spark, zero floating disconnected stubs, and a crisp bright yellow-white lightning bolt at the break about 38 px tall at 1024 px (2× the round-7 bolt, about 11 px at 300 px), drawn in the art itself — the old orange starburst redrawn by the compose script was removed in round 7, since it misread as an explosion on the plant. The pylon silhouette is lightened to medium-light slate grey so it reads clearly against the dark navy sky at 300 px. No extra strands, no stray squiggle, no stray dots in the sky and no fire or smoke.

## The footer line

The footer reads "ALSO" with no colon, followed by two bulleted lines:

- The FCC cleared SpaceX's plan for up to 1M orbital data-center satellites ("Starmind", FCC order DA-26-1273, 25 Nov).
- A fuel tanker fire on Cairo's Ring Road at Warraq, Giza, killed 31 on Wednesday evening, 25 Nov.

The Gaza strike item from the previous draft was cut from the footer for coverage balance (accurate: an Israeli strike killed Mohammad Abuelouf, Hamas's internal security head for northern Gaza, with his wife and two children, Reuters 25 Nov), so the poster is not three Middle East military items.
