# World news of Wednesday 25 November 2026, in one image

Entry for the make.fun bounty
["Sum up 25 November's world news in one image"](https://make.fun/bounty/news-image-20261125)
($100, top 50 share it).

`main.py` (Python 3.13, standard library only) copies the bundled poster
`entry.png` to `/output/entry.png`. No network; the output is a byte-for-byte
copy, so two runs write identical bytes.

## The image

A news-poster layout: the date in large type, then four illustrated stories,
plus an "ALSO" line of further stories of the day.

1. **Strait of Hormuz** — Iran's IRGC said two oil tankers struck naval
   mines, exploded and caught fire in the Strait of Hormuz early Wednesday
   (Reuters, 25 Nov). The poster attributes the claim ("Iran says two oil
   tankers struck naval mines") and shows two tankers, fully inside the
   frame at varied scales and angles, with bold orange flames and thick
   dark smoke, and two DISTINCT dark charcoal naval mines in the
   foreground — one large, one clearly smaller — each a dark metal sphere
   with short tapered horns and complete curved ripple rings around its
   base, with clear water below them.
2. **Global Trade** — The US proposed new tariffs of up to 20% on 14 trading
   partners after USTR Section 301 findings on excess manufacturing capacity
   (USTR announcement, 25 Nov; Reuters; Holland & Knight / Thompson Coburn).
   Detailed proposed rates run 15–35% by economy; "up to 20%" is the wire
   framing for China. The panel shows a slate-steel customs barrier
   occupying the right third of the frame, standing in the water lane
   directly ahead of the container ship, which sails toward it from the
   left two-thirds; the bold red "20%" and a US flag are mounted on the
   barrier face — scaled back up in the round-7 fix ("20%" ×1.38, flag
   ×1.28, after the round-6 narrowing had shrunk them) so both read at
   300px, the flag framed by a thin dark hairline so its white stripes
   separate from the grey wall, and the barrier face widened slightly
   over the old dark strip. The containers are muted into the dusk
   palette. The sea is one uniform flat slate-blue surface with the same
   horizontal ripple lines running seamlessly across the entire width —
   no vertical seam, no darker rectangle under the barrier (round-6 fix
   of the round-5 water seam, preserved in round 7).
3. **China's space station** — Pakistan's Muhammad Zeeshan Ali reached the
   Tiangong station aboard Shenzhou-24 — the first foreign astronaut on it,
   and the first Pakistani to reach orbit. Shenzhou-24 launched 08:18 Beijing
   time, docked 11:56 Beijing time, and the crew entered the station at
   14:35 Beijing time on 25 Nov (CMSA via Xinhua; Aviation Week). Note: the
   1:35 a.m. ET figure cited in earlier notes is the hatch-opening/entry
   time (14:35 Beijing), not the docking time. The panel is drawn in the
   same flat vector style as the other three; the station is large, level
   and detailed (cylindrical core/lab modules with segment joints, docking
   node, trussed solar wings, conical segmented Shenzhou capsule with a
   docking collar, no face-like dots), scaled back up ~15–20% from the
   previous draft, with both solar wings fully inside the frame with clean
   margins (the compose script insets the art ~8% on navy so the wings
   never touch the panel borders) and the curved Earth band across the
   full bottom width. The Pakistan and China flags are drawn by the
   compose script (not the image model) at 68px wide in badge frames
   (trimmed ~15% from 80px in the round-6 fix) in the empty top-right
   sky, with no overlap on the solar panels — Pakistan's white hoist bar
   on the left. In the round-7 fix the station was shifted ~90px right
   in the art itself so both wings have balanced dark-space margins
   (measured in the composed poster: 36px left, 49–62px right — neither
   wing touches a border); the compose inset remains as an extra guard.
   In the round-8 fix the v7 shift's cut-and-paste strip was repaired:
   the original sky and stars were restored along the art's left edge
   (x 0..380 in the source, non-wing rows), so the starfield and the
   curved Earth band now run to the art's left edge with no ruler-straight
   vertical cutoff — measured in the composed poster, the leftmost bright
   pixel in the station band is at the art's left edge (x=31) and the
   band's top edge reaches it too. The station's horizontal position,
   the wing margins and the compose inset are unchanged.
   CORRECTION (Gemini round 8): that measurement was against the INNER
   art rectangle, not the card — the art box itself was still inset 19px
   from the card's left edge (art at x=31, Panel 1's art at x=12), so a
   dark-navy strip still cut the panel. In the round-9 fix the compose
   script mirrors the art's leftmost sky columns into the 19px strip
   (columns 0..16 mirrored, outermost 2px take the row's sky median —
   the solar wing tip starts at art x=17, so no wing pixel enters the
   strip), so the starfield and the curved Earth band now run to the
   card's left edge (x=12, exactly Panel 1's edge and the text card's
   edge below). Measured in the composed poster: first non-navy pixel at
   x=12 in every Panel 3 row; the v8-to-v9 diff is confined to the strip
   (4,218 px, 0 outside it). Station, wings, flags and band shape are
   unmoved.
4. **Zaporizhzhia, Ukraine** — Europe's largest nuclear plant lost its
   external power supply early Wednesday 25 Nov and switched to emergency
   diesel generators (IAEA, 25 Nov). The plant lost its only working
   external line, Ferrosplavna-1 (330 kV); the IAEA called it the 28th
   complete loss of off-site power since the war began (the Ukrainian
   energy ministry counted it as the 17th such loss in 2026), and its team
   at the site was investigating the cause and location. Ukraine attributes
   the outage to Russian shelling; the poster headline names no cause, only
   the event ("Nuclear plant loses power, runs on backup diesel"). No
   restoration was reported as of 26 Nov (the Energy Ministry had not
   specified restoration timing; the plant was still on diesel), so the
   headline is not stale. Sources differ on the exact hour (IAEA ~05:28,
   Energoatom 04:28); the poster states no time. The panel shows both
   cooling towers fully inside the frame with clean margins under a dark
   slate-navy dusk sky (deepened ~25% from the bright mid-blue in the
   round-6 fix) with a warm muted glow along the horizon, and a single
   thick taut power line running from the reactor/substation building's
   roof (via a small mast) upward toward the right-hand pylon — never
   from the side of a cooling tower, and never across a tower's face.
   In the round-8 fix the two cooling towers were moved together and the
   reactor building moved right, so the building now sits cleanly between
   both towers and the pylon; the cable was redrawn in a medium-light
   metallic slate tone (150,165,185) from a taller lattice mast on the
   roof, through clear sky, to the pylon arm. The line cleanly breaks
   in the open sky between the plant and the pylon: a wide, unmistakable
   open gap (~44px at 1024px) with both thick snapped ends attached to
   the line and drooping downward, zero continuous bar behind the spark,
   zero floating disconnected stubs, and a crisp bright yellow-white
   lightning bolt at the break ~38px tall at 1024px (2x the round-7
   bolt, ~11px at 300px), drawn in the art itself — the old orange
   starburst redrawn by the compose script was removed in round 7, since
   it misread as an explosion on the plant. The pylon silhouette is
   lightened to medium-light slate grey so it reads clearly against
   the dark navy sky at 300px. No extra strands, no stray squiggle, no
   stray dots in the sky and no fire or smoke.
   This panel replaced the Ras Tanura panel from the previous draft: the
   Houthi claim of a strike on the Ras Tanura refinery was unverified, and
   illustrating it as a confirmed inferno would have asserted speculation
   as fact — while half the grid was already unconfirmed Gulf oil attacks.
   The Ras Tanura facts (Houthi claim, coalition drone shoot-down near
   Jeddah Islamic Port, no civilian injuries; Riyadh tower strike was
   Tuesday 24 Nov, 11 injured) are recorded here, not on the poster.

ALSO: the FCC cleared SpaceX's plan for up to 1M orbital data-center
satellites ("Starmind", FCC order DA-26-1273, 25 Nov); a fuel tanker fire
on Cairo's Ring Road at Warraq, Giza, killed 31 on Wednesday evening,
25 Nov. The Gaza strike item from the previous draft (accurate: an Israeli
strike killed Mohammad Abuelouf, Hamas's internal security head for
northern Gaza, with his wife and two children, Reuters 25 Nov) was cut
from the footer for coverage balance, so the poster is not three Middle
East military items. The footer now reads "ALSO" with no colon, followed
by the two bulleted lines.

## Sources

Reuters (25–26 Nov 2026: USTR tariffs; Hormuz tankers; Ras Tanura claim and
coalition drone shoot-down; Gaza strike), Holland & Knight / Thompson Coburn
(USTR Section 301 notices, 25 Nov 2026), China Manned Space Agency via
Xinhua / Aviation Week (Shenzhou-24 launch 08:18, docking 11:56, entry
14:35 Beijing time, 25 Nov 2026), FCC order DA-26-1273 (25 Nov 2026),
CNN / Wikipedia (Cairo Ring Road tanker fire, 25 Nov 2026, 31 killed,
21 injured), IAEA statement 25 Nov 2026 as reported by h.ua / finway /
particle.news (Zaporizhzhia lost external power early 25 Nov, switched to
emergency diesel generators, 28th complete loss of off-site power since the
war began; IAEA team on site investigating cause and location) and the
Ukrainian Ministry of Energy / Energoatom (17th loss in 2026; line
Ferrosplavna-1 severed ~04:28; outage attributed by Ukraine to Russian
shelling). All stories were events that happened or were first reported
on 25 November 2026.

## Run locally

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```
