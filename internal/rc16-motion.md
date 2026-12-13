# RC16: motion

Large corporate sites use motion to signal investment: a slow film behind the headline, diagrams that pulse, numbers
that count. Done well it is the same move as the 24-page publications: visible effort, no added meaning. This pass adds
six pieces of motion, each with a still form and none with a dependency.

| Piece | Where | What it does | What it says |
|---|---|---|---|
| Film | Homepage | 26.6 s muted loop: slow camera moves and dissolves across six credited photographs (interchange, pylons, rail yard, circuit board, control room, empty crane hall), cut by `source/tools/brand_film.py` | Nothing. It ends on the frame it began with |
| Live layer diagram | Homepage, HAVEN | Signals cross IF-S, IF-R, IF-C and IF-A to the application environment and come back; a status line counts round trips observed and changes recorded | Changes recorded: 0, indefinitely |
| Live control loop | HAVEN in practice | The pumping-station loop simulated in the page (same PI tuning, process, pulsation and load steps as the DHLAB-AR-001 Annex D figure), original and replacement transmitters side by side | The replacement moves the valve many times as far. Drawing: Unchanged |
| Odometer figures | Homepage, What we do | Whole numbers roll in when their band comes into view | "Systems replaced" spins through every digit, twice, and lands on 0 |
| Staged assessment | Configuration applicability | Five stages with a progress bar before the answer | For an unknown dimension: Not assigned, Not applicable, Recorded, then OE-X |
| Entrances, timeline, hovers | Every page; Our story | One orchestrated entrance on load; the milestones line draws as it is read; quiet hover states | — |

## Rules held

- **Self-contained.** Plain HTML, CSS and JavaScript served from `/assets/`; no libraries. The CSP needs no change
  (`media-src` falls back to `default-src 'self'`).
- **Reduced motion.** With `prefers-reduced-motion: reduce` nothing animates: CSS entrances are inside a
  `no-preference` query, and each script returns before starting. The film never loads; the diagram is the static
  figure; the loop draws one still window; the figures show their numbers; the assessment answers at once.
- **Pause.** The live diagram and the loop have visible pause controls. The film has none, by decision (WCAG
  2.2.2 asks for one on video longer than five seconds; reduced motion keeps it from loading at all). All three stop
  while off screen.
- **Weight.** The film loads only after the page, on screens at least 720 px wide (tablets and up), without a data saver: one MP4
  (H.264, 720p, 2.9 MB) that every current browser plays. Phones keep the photograph. A VP9 copy was tried and
  dropped: at the same budget it smeared the closing hold, so the loop point visibly jumped.
- **Seamless loop.** The film ends by dissolving back to its first frame, holds it for a quarter second and forces
  a keyframe there, so the frame it loops from matches the frame it loops to (and the photograph shown before it
  starts).
- **Credits.** The film's photographs are listed as used on the homepage (`FILM_SHOTS` in `source/rc16_motion.py`).
- **HAVEN is never defined.** New labels and captions pass `tests/check_haven.py`.
