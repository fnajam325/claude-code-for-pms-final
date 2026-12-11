# Team events hype video: source

45 s, 1920x1080, 30 fps. Opens the stakeholder review for the Airbnb Corporate Team Event Booking PRD.

| Time | Scene | On screen | PRD source |
| :- | :- | :- | :- |
| 0-6 s | Hook | 7 in 10 companies take their team offsite every year. Their planners can't book it on Airbnb. | Market size (70%+ host an annual retreat) |
| 6-13 s | Problem | Not the homes, the workflow: receipts finance rejects, not in Navan, no hold during approval | Problem, blocker 1 |
| 13-19 s | Proof | NPS +8 for EAs vs +58 for all guests | Market size |
| 19-26 s | Why now | $31.8B today to $73.7B by 2034 (bars to scale); competitors racing to own the workflow | Market size; Why important |
| 26-31 s | Asset | 700,000 companies already on Airbnb for Work | Market size |
| 31-39 s | Proposal | One invoice; 48-hour hold; email approval; Certified hosts committed to zero cancellations; Navan | Key new capabilities |
| 39-45 s | Payoff | ~$2.0B bookings, ~$268M revenue, 18 months, labelled PRD estimate; "The homes are there. Let's build the workflow." | GBV opportunity model |

Music is synthesized by `music.py` (120 BPM; drums from 6 s, risers into 31 s and 39 s). Swap in licensed music for anything external.

Re-render: `python3 music.py music.wav`, `node render.js "$PWD/scenes.html" "$PWD/video-only.mp4"`, then mux with ffmpeg (`-c:v copy -c:a aac -shortest`).
