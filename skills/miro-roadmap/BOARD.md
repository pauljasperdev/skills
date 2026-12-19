# Board

The contract miro-roadmap follows: one Miro board per roadmap; layout, readability, IDs, marks, frames, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised. First use of a spec mechanic: check the read-back, then correct this file. New findings during a session go to the log folder's miro-notes.md; session end merges them here.

## Layout

- Header at (0, 0), 6880 wide. Open at x −1920, Decided at x −3840, Changes (once Agreed) at x −5760, each 1760 wide, from y 0, growing down. Frame headline at y 64, its table at y 192
- Content rows below the header, each at y = the bottom of the tallest frame above + 320, written at its step's phase end; a frame exists only once it has content:

| Row | Step | Frames, left to right from x 0, gap 160 |
|---|---|---|
| 1 | 3 | Today · Themes · Capacity |
| 2 | 5 | Candidates · Value vs effort · Dependencies · Out of scope |
| 3 | 6 | Roadmap |

- Size at creation: the content's rendered bounds from a read + 64 on every side, ≥1600 wide; a frame holding a table: the table's width + 128. Frames only grow (verified: shrinking below the children's bounds is refused); grow → move every row below down by the same amount, its tables by id, in one update
- Frame title = the name in Frames exactly; agents find frames by title
- Done: every frame contains its widgets' and tables' `data-rendered-bounds` with 64 to spare; no overlaps

## Readability

- Every content frame: one headline (67 bold) stating its point as a claim ("Now fits with 1.6 person-weeks to spare"), then a picture, cards or its table, then ≤5 short items (28); cards are shapes, never stickies: sticky colours are marks
- Miro Bright Paper (composer step `design`): white frames, Noto Sans, text in ink `#1a1a1a`; colours only the marks', the themes' and the selects'; no instruction lines, no chapter labels, no grey body text
- Labels sit on the element they name: lane and theme headers on the Roadmap, quadrant names on their quadrant, status a word on the card (`❌ over`); colour only repeats the text; no legend
- Sources stay in facts.md; the canvas carries no paths, issue links or doc links
- Table cells: one short phrase each

### Before a link

Read each changed frame back as its reader would: the headline says what it is; it explains itself without another frame; ≤5 items; nothing overflows or overlaps; every card and arrow sent is there. Only then send the link.

## IDs

- `R` roadmap item, `D` decided, `Q` open
- Never reused or renumbered; next free number per prefix across the Miro board and log.md
- Every card, arrow and line cites its R ID; links reach frames, never rows

## Marks

Agents read only text reliably: every mark is a word on the element; colour repeats it for humans.

- **Proposal**: anything an agent, subagent or outside source put on the Miro board that no human accepted: text starts `Proposal: ` (table row: ID cell `Proposal: R4`; Roadmap or Value vs effort drawn before the owner agreed: a textArea `Proposal: this layout` above it); sticky `violet`. Accepted → prefix and colour gone in the same write as its Decided row; rejected → removed
- **Hotspot**: `red` sticky anyone drops = a question → Open; prefixed with its `Q` ID, removed once answered
- **Human note**: `yellow` or `light_yellow` sticky (Miro's default reads `light_yellow`) = input for its frame → folded into the frame's text or table; then ask once to delete the folded stickies

## Frames

Example: an invented clinic software team.

| Frame | Holds | Widget · columns | IDs | Example |
|---|---|---|---|---|
| Header | title, one-line goal, board status (Drafting · Agreed), as of, horizons with dates, owner, people with roles, repos, cadence, Index | `<text>` 90 bold title; textAreas | – | `Board status: Drafting · As of 2026-12-16 · Now: to 2027-01-27 · Next: to 2027-03-16 · Later: to 2027-12 · Owner: Anna Roth, CTO · Cadence: monthly` |
| Today | what hurts, tech debt, work in flight, constraints that shape the roadmap | headline + ≤5 cards | – | headline `Letter export causes half the incidents`; card `Letter export: 14 of the last 30 incidents` |
| Themes | 2–4 themes and Technical health, why each matters | headline + one card per theme, filled in its colour | – | card `Faster discharge: letters leave the day the patient does` |
| Capacity | engineers, Now window, overhead, split; per kind: budget, Now's load | headline = the verdict + one card per kind + ≤5 lines | – | headline `Now is over by 0.9 pw in health`; card `Health · budget 3.1 pw · load 4 pw · ❌ over` |
| Candidates | every item, the roadmap's single source of truth | table: ID · Item · Problem · Theme · Kind (select: feature:blue, health:dark_blue) · Value (select: high:green, low:gray) · Effort (select: S:cyan, M:dark_green, L:orange) · Lane (select: now:green, next:blue, later:gray, out:dark_gray) · Priority (select: must:dark_green, should:cyan, could:gray) · Status (select: not started:gray, on track:green, at risk:orange, blocked:dark_gray, done:blue) · Owner | R | `R3 · Letters reach the GP the day the patient leaves · 2 of 3 letters leave after discharge · Faster discharge · feature · high · M · now · must · not started · Jan Weber` |
| Value vs effort | the 2×2 drawn from Candidates: Quick wins (high, S), Big bets (high, M/L), Fill-ins (low, S), Money pits (low, M/L) | four quadrant shapes titled with their names; one small card per item, `R3` + its item | – | headline `Three quick wins go first`; card `R3 Letters reach the GP the day the patient leaves` |
| Roadmap | lanes Now, Next, Later as columns; themes and Technical health as rows; one card per item; dependency arrows | one `<g data-diagram>` container: lane and row headers as shapes, cards as shapes filled with their theme colour, arrows as connectors | – | card `R3 Letters reach the GP the day the patient leaves<br>M · must · Jan Weber`; arrow from what must exist first to what waits for it: `R1 → R3: enables` |
| Dependencies | every dependency | table: From · Needs · Kind (select: technical:blue, team:cyan, external:orange, knowledge:dark_green, sequential:gray) · Owner · Need by (ISO) · If it slips | – | `R3 · R1 export runs on the new queue · technical · Jan Weber · 2027-01-10 · R3 moves to Next` |
| Out of scope | what we won't do in this roadmap, and why | headline + one card per item, citing R and D | – | `R9 Rewrite search: money pit · D12` |
| Open | every open question with an owner | table: ID · Question · Owner · State (select: open:orange, answered:green) · Answer · Blocks | Q | `Q4 · Do we promise the GP export to the pilot clinic by March? · Anna Roth · open · · R3` |
| Decided | human decisions; Rejected rows | table: ID · Decision · Who · Date (ISO) · Quote · Replaces | D | `D7 · Now runs to 2027-01-27 · Anna Roth · 2026-12-16 · · ` |
| Changes | every change after Agreed; `Waiting: ` = raised, not yet decided | table: Date (ISO) · Change · Why · Trade-off · Who · Tell | – | `2027-01-08 · R3 Now → Next · the queue migration (R1) slipped 3 weeks · R5 moves up into Now · Anna Roth · pilot clinic lead` |

- Candidates is the truth; Value vs effort, Roadmap and Capacity are drawn from it: change the row first, then redraw in the same write
- A card a human dragged elsewhere = a human note: confirm with its owner, update the row, redraw
- Theme colours: one hex per theme from `#B3E65F`, `#9FD5FF`, `#FFC48C`, `#A0E7E5`; Technical health `#DDDDD8`; select colours never reuse the mark colours (yellow, violet, red)
- `Who`/`Owner` stay text: person cells refuse anyone outside the Miro workspace (spec)
- Open is **empty** when no row has State `open`. Answered → State `answered`, Answer = its `D` ID; rows stay
- Decided rows never change meaning: a reversal is a new row with `Replaces: D3`; readers skip replaced rows

## Async input

- Miro stamps (`created_by`, comment authors) name the connected account by display name only (verified)
- A human's answer only when **both**: signed (`— Anna Roth`) or its Miro author maps to a header person; **and** that person may decide it (owner of the Open row, or decides that kind per SKILL.md)
- Otherwise: Proposal mark + a question to the owner in Open; unsigned yellow notes are always proposals
- Answer to an Open row → log D row (author, date), Open row `answered` at the next write; question → Open; other input → its frame; then reply where it went (`→ Q7`, `→ D12`), resolve the comment
- Several sessions at once: re-read a table right before writing; take the next free ID

## Mechanics

Tools: `mcp__miro__*` (also `mcp__claude_ai_Miro__*`). `miro_url` = the board URL. `?moveToWidget` does **not** scope a read or search (verified); scope with `widget_ids` (read) or `scope_*` / `target_id` (search).

### Grammar

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"`; `canvas_load_format_skill(format_name="tables")` before any table; `canvas_load_format_skill(format_name="diagramming", notation="free_form", renderer="native")` before the Roadmap (verified)
- Each lands in a file; save them in the log folder and reuse; extract with python only: FRAME, SHAPE, STICKY, TEXT, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit, escaping; tables: Cells, Editing, Read-back
- Done: those sections read once per session

### Writes and reads

- One agent per phase-end write, in the background, one batched `canvas_update_from_svg` where it fits (verified: 9 frames + rows in 5 tables, ~25k chars, one call); the brief names the frames it may touch, the log folder, and "append new mechanics to miro-notes.md"
- Every write: check `success`, `failed_items`, `skipped` (any entry = failure); `success: true` alone proves nothing: Miro skips an unresolved connector and still returns it (verified)
- Full read only at resume and review: text extracted with python; never raw SVG in the main context. A read too large comes back as a file `{success, message, svg}` (verified)
- Ids go to board-ids.json after each write; never invent or remember a `data-miro-id`

### Create

1. `board_create(name, description)` → `{miro_url, name}` (verified); confirm with the user first; refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<g id transform="translate(x,y)" data-frame="<title>">` per frame, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; coordinates frame-relative (verified)
3. From `result_svg` record each frame's and table's `data-miro-id`; frame link = board URL + `?moveToWidget=<id>`; add it to the Header Index; roadmap link = the Header's
4. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout; rendered heights differ between `result_svg` and a later read: size frames from a read, 64 spare (verified)

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame, its children and its open comment threads (`<comment data-target data-author data-created>`), never its tables; several ids per call (verified)
- A read leaves out every connector with an end outside it; "N connectors left out" counts other containers' connectors too (verified)
- No ids → `canvas_search(result_mode="areas", patterns=[frame titles])`, keep `type: frame` with the exact title; table bounds come back 1×1: never place by search bounds (verified)
- Text lives in: textArea bodies; `data-content` of stickies, shapes, connectors; `<td>` cells (`data-record-id`, `data-field-id`)

### Update

- Frame content: the frame's `<g data-miro-id transform data-frame>` with its background rect, holding only what changes; changed element with its `data-miro-id`, omitted attributes keep their value; add = no `data-miro-id`; a bare `<g data-miro-id>` is skipped; a bare shape stub (`<rect data-miro-id data-content>`) updates a card inside the Roadmap container (verified)
- Shapes: send `x`, `y`, `width`, `height` together; only `y` or only `height` is ignored with `success: true` (verified). Stroke width ≥2; `1` fails the whole call (verified)
- Moving a child needs its frame in the document; a diagram container cannot change frame, only move inside it (verified)
- Delete, after the user confirmed the items: widget stub `data-deleted="true"` (verified); row `<tr data-record-id data-deleted="true"/>` (spec)

### Text

- textArea: no `<edit>` (refused); resend the whole body copied from a read with its markup; a stub with `data-miro-id` + new body keeps font, size, position (verified)
- Escape `&`, `<`, `>`, `=>` as `=&gt;`; one raw `&` fails the call (spec). A literal `<x>` in a textArea needs `&amp;lt;x&amp;gt;` (verified)
- An apostrophe in a connector label is stored double-escaped: keep apostrophes out of arrow labels (verified)
- `<text>` reads back as a textArea; plain URLs come back wrapped in `<a href>`; Noto Sans heights: 67 bold one line 96, 28 one line 40 (verified)

### Tables

- Never frame children, even placed inside one; read, update and move by the table's own id; moving a frame moves its tables by id in the same update (`<foreignObject data-type="table" data-miro-id x y/>`) (verified)
- Width ≈ 225 per column + 184 (6 → 1534, 8 → 1984; Candidates' 11 → ~2660); height ≈ 180 + 51 per row, more for wrapped cells (verified); size attributes ignored, `data-scale` only (spec)
- Row add or update: restate only `<th data-field-id>` of the columns sent + `<tr>` (new: no id; change: `data-record-id`); a select cell equals an option label exactly (verified)
- Select options are create-only and read back as hex: green `#79e49b`, orange `#ffbd83`, dark_gray `#595959`, blue `#a0c4fb`, dark_blue `#305bab` (verified)

### Connectors and links

- Connector ends: widgets in the same document or read-back `m<id>`s, never frames. A **new** arrow to an existing card needs that card as a stub in the document (`<rect id data-miro-id data-content/>` inside the container's `<g data-miro-id data-diagram>`); start = end is refused (verified)
- Frame link in textAreas: `<a href="https://miro.com/app/board/<boardId>/?moveToWidget=<id>">Roadmap</a>` (verified)

### Comments

- `comment_list_comments(miro_url, resolved=false, limit≤50, offset)` → author (display name + user id), replies, position `canvas` (x, y) or `attached` (item id); `miro_url?moveToWidget=<id>` lists one item's threads (verified)
- `comment_create(miro_url, content, x, y)`; `comment_reply(miro_url, comment_id, content)`; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete (verified)
