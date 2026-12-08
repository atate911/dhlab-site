# RC13 copy pass

## Brief
- Make the public writing sound like a corporate marketing and design team wrote it: confident, plain, first person plural.
- Make it less stilted and less formulaic.
- Keep the premise intact: every page feels as if the real answer is one click away.

## What changed
- **Where the new copy lives:**
  - `source/rc13_copy.py` holds the new copy and is applied last, so earlier editorial modules are untouched and the pass can be reviewed or reverted on its own.
  - `SECTIONS` rewrites about 45 pages in full: all Company pages, the Technology landing, HAVEN, At a glance, Configurations, Interoperability, Roadmap, Limitations, the four family pages, all Applications pages, all Development pages except Validation, and the Resources and Perspectives landings.
  - `VARIANT_NOTES` replaces the repeated "Further interpretation: … See the X." closer on all eleven variant pages with a specific heading and sentence.
  - `FAQ` rewrites eight stiff answers.
  - `HERITAGE` trims and varies six of the longest heritage passages.
  - `DECKS` refreshes 21 page summaries.
- **Homepage (`source/rc10_home.py`):**
  - The hero line now poses the question the brand answers: "Since 1998, we've been working on one question: how do you change a complex system without starting over? HAVEN is our answer, now in its fourth generation."
  - The statement, figures, HAVEN copy, demo intro, heritage card and closing band were rewritten in the same voice.

## House voice
- "We" and "our engineers", active verbs, contractions where they read naturally.
- Mix short sentences with long ones. A two-word sentence is allowed ("Same foundation, different answers.").
- Ask a question when a reader would. Answer it in the next sentence, or one click later.
- Work links into the sentence. Don't end every section on a bare link.
- Avoid the stock shapes that made the earlier copy read as generated:
  - "X is not Y"
  - "Two X can … without …"
  - "does not establish"
  - "Consider …" or "Suppose …" as an opener
  - semicolon-chained parallel lists
- No claims of clients, results, metrics, certification or commercial offers.

## Deliberately unchanged
Standards (STD-210/310/410, STD-900), memoranda (IM-019, IM-027), archive records, the terminology register and the technical perspective essays keep their controlled, document-like register. That dryness is the genre, and it is part of the satire. Headings that carry photographs or FAQ answer links are kept so those still attach.

## Measured effect (all page text, RC12 to RC13)
| Pattern | RC12 | RC13 |
|---|---|---|
| Sections ending on a bare link | 45 | 19 |
| "distinguish(es)" | 31 | 12 |
| "Consider/Suppose" openers | 11 | 8 |
| "is not the same as / is not a" | 6 | 3 |

Most of what remains is in the controlled documents listed above.

## Middle rungs (RC13)
The suspicion curve needed odd moments on the main reading path, not only in the archive. Each rung reads as normal corporate copy on a first pass and turns circular on a second.

| Where | Rung |
|---|---|
| Homepage feature strip | The third item now asks "What does Data Haven Labs actually develop?" and links to the FAQ, where the answer defers. |
| HAVEN at a glance | "HAVEN in one sentence": the architecture the families express, and the families are its expressions. The one-sentence version with terminology "runs to twelve pages" (the real page count of AR-001). |
| Reference families | "Which family is the most advanced?": each one, at the distinction it was chosen to preserve. |
| HAVEN | "Is HAVEN installed?": to the extent that its relationships are realized. |
| RC-300 | "Can I see an RC-300?": only as a realization, which is why there's no photograph. |
| What we do | "What do these areas produce?": relationships, their representation, their participation… |

**Leadership page:** a Leadership page was built and then removed at the client's request. The site works better without one, so no names, offices or portraits are published.

**Code:** `RUNGS` in source/rc13_copy.py.
