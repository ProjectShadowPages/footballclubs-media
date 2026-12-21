# Run log – Football Clubs of the World

| Date | What | Result |
|---|---|---|
| 2026-12-04 | Week 1 (07.–13.12.) scheduled in Metricool brand 8567668: 7 clubs × 5 posts (YouTube Short ~16:30, Bluesky images ~18:00, Pinterest image ~19:00, Bluesky video ~20:00, Pinterest video ~21:00, ±12 min) | 35/35 scheduled, status PENDING; Pinterest board 275915983360228453; final check by independent agent passed after fixes |

## 04.12.2026 – week 2 scheduled
- 35 posts (7 clubs × YouTube Short, Bluesky image, Pinterest image, Bluesky video, Pinterest video) in Metricool brand 8567668, all PENDING.
- 14.12 Barça Femení · 15.12 Kashima Antlers · 16.12 KÍ Klaksvík · 17.12 Ajax · 18.12 FC United of Manchester · 19.12 Auckland City · 20.12 FC Vaduz.
- Times ~16:30 / 18:00 / 19:00 / 20:00 / 21:00, day offsets [4,-6,9,-3,11,-7,2] min. Payloads built with make_calls.py from texts-week2.md.
- Excluded after checks: Celtic (betting shirt sponsor), Hashtag United (betting-group kit sponsor 2026-27), Detroit City FC (casino sleeve sponsor).
- Three independent check rounds before scheduling.

## 06.12.2026 – visual variety
- New variety.py: per item background (blur / split / panel), alignment, header side, slide order, fact order, pace, camera motion, transitions, story label, tagline, music start. Styles rotate in schedule order (tools/assign_styles.py), written as "style" into each JSON.
- Photo strips cropped from the upper part with zoom so foreground spectators are cut (Boca 1953 photo).
- All 14 Shorts of weeks 1–2 re-rendered as *-short-v3.mp4; the 14 YouTube posts in Metricool now use them (Bluesky/Pinterest videos and images unchanged).

## 17.12.2026 – week 3 scheduled (automatic weekly run)
- Range: last scheduled day was 20.12., planned 21.–27.12.
- 35 posts (7 clubs × YouTube Short, Bluesky image, Pinterest image, Bluesky video, Pinterest video) in Metricool brand 8567668, all PENDING (5 per day verified).
- 21.12 Al Ahly (Egypt) · 22.12 Bodø/Glimt (Norway) · 23.12 Kansas City Current (USA, women) · 24.12 Sheffield FC (England) · 25.12 Pohang Steelers (South Korea) · 26.12 Wrexham (Wales) · 27.12 Central Coast Mariners (Australia).
- Music: own-music only (07-rock, 05-upbeat, 01-warm, 06-piano, 08-hardrock, 07-rock, 05-upbeat; no track on two consecutive days). Payloads: calls-2026-12-21.json from texts-week3.md.
- Excluded after sponsor checks: Mohun Bagan (1XBAT, 1xBet surrogate), Independiente del Valle (1xBet), Seattle Sounders (casino sleeve). OL Lyonnes skipped (OL men's Winamax, women's kit unclear). No South American club this week (all checked candidates had betting sponsors or unclear status).
- Independent check (sub-agent): no replacement needed, no betting sponsors. Fixes applied: Bodø/Glimt 5 titles since 2020 (also won 2026), Sheffield FC "recognised by FIFA as the oldest club still playing football", Wrexham "regarded as the oldest club in Wales". Credits of KC/Pohang/Wrexham photos verified via Commons API in this run.
- Commons API was rate-limited (429) several times; GitHub Pages URL not reachable from this sandbox, but Metricool imported all media without errors.
- 17.12.2026 (Lars): alt texts added to the 28 Bluesky/Pinterest posts of 21.–27.12. via updateScheduledPost; Metricool also accepts alt text on video posts. All 35 still PENDING.

- 2026-12-21 | Write test from a scheduled task (Lars 21.12.2026): push OK, nothing posted or scheduled
