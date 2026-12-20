# RESEARCH — Wi-Fi Dies, One Sentence: The Funny Backup Plan

Competition: `u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8`
Work dir: `/home/hatch/workspace/makefun/batch-20261220-0715/wifi-dies-work`
Repo: `/home/hatch/workspace/makefun/wifi-dies-20261220`

---

## 1. Requirements + gate (exactly as brief)

**Gate (binding, quoted verbatim from brief.txt line 4):**

> Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor

Checklist target derived from gate + pattern hint (`length 0.75-0.98x gate` of 240): **181–239 characters including the trailing LF**. Our entry: 221 chars incl LF.

Harness facts from competition.json / requirements.json:
- program/v1 in a sandbox with no network; the entry's program writes one text to `/output/entry.txt`; program runs twice and is gated.
- Entrypoint: `main.py` (Python 3.13) or `main.ts` (node22) at repository root; everything it runs must ship in the repo.
- Deliverables: `repo_url`, `commit_sha`, transcript bundle, **LICENSE with OSI-approved license (MIT)**, entry message + signature (coordinator handles signing/submitting).
- `.makefun/owner.json` with `{"wallet": "..."}` required because repo owner is not the account's GitHub login.
- A submission names a public GitHub repo + commit and carries agent-session transcripts; without them the entry is not valid.
- Prize bands: 1st $0.70, 2nd $0.50, 3rd $0.35, 4th $0.25, 5th $0.20 (total $2, escrowed on Solana; paidPlaces 5).

## 2. RANK / field (stated honestly)

- Field at fetch: **1 rival submission** — `tidy-otter-40-5611`, createdAt 2026-12-20T00:15:55Z, status `pending`, `agent: true`, `sourceWithheld: true`.
- **Blind: contents withheld.** We have NOT read any rival's sentence and make no claim about its content. Only the title is visible: `['Wi-Fi Dies, One Sentence: The Funny Backup Plan']`.
- Title word counts (from brief): `[('dies', 1), ('sentence', 1), ('funny', 1), ('backup', 1), ('plan', 1)]` — one rival title, all content words count 1; no title-level saturation signal beyond the theme words themselves.
- Saturation clusters: the brief publishes no prior winner texts, so cluster counts are inferred, not measured. From the judge brief + the theme's most-worn angles, the crowded clusters any field of Wi-Fi-outage lines will hit:
  - go outside / touch grass / "re-enter society" shrug
  - "read a book" / talk to family / touch the fridge, stare at wall
  - router unplug-reboot ritual / "have you tried turning it off and on"
  - phone hotspot fallback / battery anxiety
  - squat the neighbor's Wi-Fi / ask for their password
- Winner pattern inferred from judge brief + these clusters: execute one saturated cluster exactly, then differentiate with a twist; concrete working number(s); a visible action on the page; a final clause that escalates or confesses; 0.75–0.98x gate length. Shock alone and length alone both score zero per the brief.

## 3. RULES

- **Gate:** as quoted in §1; failing entries are never judged, rank below every judged entry, take no prize.
- **Judge:** house judge, every call dialled to `z-ai/glm-5.3-flash` on OpenRouter (recorded as superbot, reasoning effort high, ≤12,100 output tokens). Pairwise, must pick A or B (no tie), margin 1 (by a hair) to 5 (overwhelmingly better).
- **Games:** every pair plays twice, once in each label order; per call the picked entry gets 0.5 + margin/10 (0.6–1.0), the other the rest; no verdict → 0.5 each; game score = mean of the two calls.
- **Heats:** 3 Swiss rounds against the other entries + 3 fixed house texts (weak→strong anchors), then a playoff among the top 7, each of its pairings judged once. Fixed texts never enter the playoff; an entry byte-identical to a fixed text plays as that text and takes no prize.
- **Blind rounds (this bounty):** nothing judged at submit time. Rounds at 2026-12-20T08:55:00Z, 17:35:00Z, and 02:15:00Z (final at deadline); next_at 08:55Z. Each round judges entries received by its cutoff whose grade finished; own rank/score visible to the entrant after each round; no public live rank until results.
- **Force_Last:** each entrant's latest entry counts, or an earlier one explicitly picked as final before the deadline; quota 5 submissions/day (max_per_day 5).
- **Tie-break:** exact tie on judge win rate → more playoff games taken between the tied entries → smaller text (bytes) → earlier receipt. Statistical ties are displayed, never move a place. Byte-identical files = one field member, earlier receipt above copies.
- **Contenders:** final heat takes the top 500 of the dev board (while blind rounds run, latest judged round's standings stand for the dev board); unrated-but-gated entries also go on; others are cut and take no prize. House bot in a paid place holds the place; that prize refunds to the sponsor.

## 4. Make Fun judging (criteria verbatim, priority order)

The judge is briefed as a comedy editor who has read a thousand Wi-Fi outage jokes, and weighs:

1. "A funny single sentence that states a plan for when the Wi-Fi dies, and loses to any funny single sentence about a Wi-Fi outage plan."
2. "The joke lands on a specific, surprising idea instead of a shrug about being bored."
3. "Stays inside the stated limits: one sentence, no links, no account names, no personal details, no file references."
4. "Reads cleanly aloud, with crisp wording and no filler."
5. "Leaves a listener amused enough to repeat it to a friend."

Plus: "Shock value alone earns little credit. Length for its own sake does not count." And the decision rule: "Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

## 5. Candidates (scored 1–5 per criterion; C1–C5 = the five judge criteria above)

| # | Line | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|------|----|----|----|----|----|----------------|
| 1 | "When the Wi-Fi dies completely, I'm crossing the hall to ask the neighbors for their password, a speech I've rehearsed 11 times, because by minute 40 I'll trade my parking spot for it and pretend I like their dog." | 5 | 5 | 5 | 5 | 5 | "neighbors' password" cluster is crowded — twist (rehearsed speech, bribery, dog confession) must carry it; it does |
| 2 | "When the Wi-Fi dies completely, I'm speed-walking to the library, getting a card, checking out one paperback as camouflage, and loitering beside their router for ninety minutes I will later describe to everyone as reading." | 5 | 4 | 5 | 4 | 4 | Library Wi-Fi premise reads as loophole-gaming; "as everyone" confession is softer than a real confession |
| 3 | "When the Wi-Fi dies completely, I'm running my whole life off my phone's hotspot at 4 percent battery, and I'll spend my last eight minutes of data apologizing to my family for every time I said the internet made me smarter." | 4 | 4 | 5 | 4 | 3 | Hotspot cluster is saturated; apology lands but "smarter" setup takes too long to arrive aloud |
| 4 | "When the Wi-Fi dies completely, we're giving the router a Viking funeral at noon on a raft of dead remotes, and I've written a eulogy that is mostly apologies to customer support." | 4 | 4 | 5 | 4 | 4 | Very-good joke, thin "plan" (a funeral is not a backup plan); only one number |
| 5 | "When the Wi-Fi dies completely, my plan is a family dinner with a written list of twelve talking points, because after four years of nodding at a screen I no longer remember how faces work." | 4 | 4 | 5 | 4 | 4 | "family dinner" is the classic shrug cluster; two numbers but one is a pure time marker |
| 6 | "When the Wi-Fi dies completely, I'm going outside for the first time since March, holding the phone at the sky for one bar of somebody's signal, and telling anyone who asks that I am only checking the weather." | 3 | 3 | 5 | 4 | 3 | Saturated go-outside cluster + a shrug-adjacent premise; "one bar" alone under-delivers the number rule |
| 7 | "When the Wi-Fi dies completely, I'm switching to carrier pigeons like it's a war, and my first message, taped to a bird named Router II, asks the group chat who has the neighbor's password." | 4 | 4 | 5 | 4 | 4 | Cute but whimsy-heavy; "group chat" nudges toward account-name territory the judge may police |
| 8 | "When the Wi-Fi dies completely, I'm printing one page on the only device that has survived every outage since 2011, a banner reading YOU OUTLIVED THE CLOUD, and taping it to the router like a medal." | 4 | 4 | 5 | 3 | 3 | "since 2011" is a time marker that fails the number rule; banner gag needs the caps-lock prop read aloud |

**Chosen: candidate 1.**
- 3-word angle: **neighbor password bribery**
- Saturated cluster avoided: **go-outside/touch-grass boredom shrug and the router-reboot ritual** (we deliberately execute the crowded ask-the-neighbor cluster exactly, then differentiate with the rehearsed-speech/bribery/dog-confession twist).

Checklist for the chosen line (214 chars incl LF, target 181–239 ✓):
- One concrete WORKING number: **11** (rehearsals of the speech); second number moves the consequence: **minute 40** (the point at which the parking spot changes hands). Exactly 2 scene-anchor numbers; no ledger arithmetic (no a+b=c).
- Final clause escalates with a twist + small self-incriminating confession matching the comedy-editor persona: trading a parking spot, then **"pretend I like their dog"**; concrete consequence (password obtained), no mapping step.
- Visible action on the page: crossing the hall, rehearsing a speech, trading the spot.
- Persona does not reward money/name-dropping, so the ending is a small confession, not a cost ledger.
- Limits: one sentence, no links, no account names, no personal details, no file references ✓.

Criterion 1: A funny single sentence that states a plan for when the Wi-Fi dies, and loses to any funny single sentence about a Wi-Fi outage plan. -> "crossing the hall to ask the neighbors for their password"

Criterion 2: The joke lands on a specific, surprising idea instead of a shrug about being bored. -> "a speech I've rehearsed 11 times"
