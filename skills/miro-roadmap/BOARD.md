# Board

The contract miro-roadmap follows: one Miro board per roadmap; layout, IDs, marks, frames, tables, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised. **unverified**: tool seen, parameters or behaviour unknown. First use of a spec/unverified mechanic: check the read-back, then correct this file.

## Layout

| Frame | x | y | w | h |
|---|---|---|---|---|
| Header | 0 | 0 | 6880 | 800 |
| Today | 0 | 1120 | 3360 | 1200 |
| Themes | 3520 | 1120 | 1600 | 1200 |
| Capacity | 5280 | 1120 | 1600 | 1200 |
| Candidates | 0 | 2480 | 3360 | 1600 |
| Value vs effort | 3520 | 2480 | 3360 | 1600 |
| Roadmap | 0 | 4400 | 6880 | 2400 |
| Dependencies | 0 | 7120 | 3360 | 1200 |
| Out of scope | 3520 | 7120 | 3360 | 1200 |
| Open | 7200 | 1120 | 3360 | 7200 |
| Decided | 10720 | 1120 | 3360 | 7200 |
| Changes | 14240 | 1120 | 3360 | 7200 |

- Frame title = the name above exactly; agents find frames by title
- Gap 160 between frames, 320 between rows of the layout, padding 64 inside frames
- Tables are never frame children, even placed inside one (verified), and ~1,500 wide: a frame holding one is ≥ 3360 wide; moving or growing a frame moves each of its tables by id (`<foreignObject data-type="table" data-miro-id x y/>`) in the same update
- Frames only grow: shrinking below the children's rendered bounds is refused (verified). Grow → move every frame below it down by the same amount, its tables too, one update
- Done: every frame contains its widgets' and tables' `data-rendered-bounds` with 64 to spare; no overlaps

## IDs

- `R` roadmap item, `D` decided, `Q` open
- Never reused or renumbered; next free number per prefix
- Every card, arrow and line cites its R ID; links reach frames, never rows

## Marks

Agents read only text reliably. Every mark is text first; colour repeats it for humans.

- **Instruction line**: first textArea in each frame, the frame's Holds below, `<i>` italic, grey `#595959`, 33; template, never content
- **Proposal**: anything an agent, subagent or outside source put on the board that no human accepted: text starts `Proposal: ` (table row: ID cell `Proposal: R4`; Roadmap or Value vs effort drawn before the owner agreed: one textArea `Proposal: this layout` above it); sticky `violet`. Accepted → prefix and colour gone in the same edit as its Decided row. Rejected → removed, or Decided `Rejected: <what>, because <why>` when someone would propose it again
- **Hotspot**: `red` sticky anyone drops = a question → Open; prefixed with its `Q` ID, removed once answered
- **Human note**: `yellow` or `light_yellow` sticky = input for its frame → folded into the frame's text or table; then ask once to delete the folded stickies
- **Legend** in the header: Proposal, Hotspot, Human note, theme colours
- Style: Miro Bright Paper (composer step `design`): white frames, Noto Sans, titles as ink; content text 22 `#595959`; colours only the marks' and the themes'

## Frames

Holds doubles as the instruction line. Example: an invented clinic software team.

| Frame | Holds | Widget · columns | IDs | Example |
|---|---|---|---|---|
| Header | title, one-line goal, board status (Drafting · Agreed), as of, horizons with dates, owner, people with roles, repos, cadence, links, Index, Legend | `<text>` 90 bold title; textAreas: fields, Index, Legend | – | `Board status: Drafting · As of 2026-12-16 · Now: to 2027-01-27 · Next: to 2027-03-16 · Later: to 2027-12 · Owner: Anna Roth, CTO · Cadence: monthly` |
| Today | facts: what exists, what hurts, tech debt, work in flight, constraints; each with its source | textArea, one line each + Sources | – | `Letter export: 14 of the last 30 incidents · issues #380–#412` |
| Themes | 2–4 themes and Technical health: why each matters, its colour | textArea, one line each | – | `Faster discharge: letters leave the day the patient does · #B3E65F` |
| Capacity | engineers, Now window, overhead, planned share, budgets per kind, Now's load, verdict | textArea, one line each | – | `4 engineers × 6 weeks × 65% = 15.6 pw · features 10.9 · health 3.1 · buffer 1.6 · Now load: features 9, health 4 · over by 0.9 pw in health` |
| Candidates | every item, the roadmap's single source of truth | table: ID · Item · Problem · Theme · Kind (select: feature:blue, health:dark_blue) · Value (select: high:green, low:gray) · Effort (select: S:cyan, M:dark_green, L:orange) · Lane (select: now:green, next:blue, later:gray, out:dark_gray) · Priority (select: must:dark_green, should:cyan, could:gray) · Status (select: not started:gray, on track:green, at risk:orange, blocked:dark_gray, done:blue) · Owner | R | `R3 · Letters reach the GP the day the patient leaves · 2 of 3 letters leave after discharge today (Today) · Faster discharge · feature · high · M · now · must · not started · Jan Weber` |
| Value vs effort | the 2×2 drawn from Candidates: Quick wins (high, S), Big bets (high, M/L), Fill-ins (low, S), Money pits (low, M/L) | four quadrant shapes with their names; one small card per item, `R3` + its item | – | `Quick wins: R3 Letters reach the GP the day the patient leaves` |
| Roadmap | lanes Now, Next, Later as columns; themes and Technical health as rows; one card per item; dependency arrows | one `<g data-diagram>` container: lane and row headers as shapes, cards as shapes filled with their theme colour, arrows as connectors | – | card `R3 Letters reach the GP the day the patient leaves<br>M · must · Jan Weber`; arrow from what must exist first to what waits for it: `R1 → R3: enables` |
| Dependencies | every dependency | table: From · Needs · Kind (select: technical:blue, team:cyan, external:orange, knowledge:dark_green, sequential:gray) · Owner · Need by (ISO) · If it slips | – | `R3 · R1 export runs on the new queue · technical · Jan Weber · 2027-01-10 · R3 moves to Next` |
| Out of scope | what we won't do in this roadmap, and why | textArea, one line each, citing R and D | – | `R9 Rewrite search: money pit, low value, L · D12` |
| Open | every open question with an owner | table: ID · Question · Owner · State (select: open:orange, answered:green) · Answer · Blocks | Q | `Q4 · Do we promise the GP export to the pilot clinic by March? · Anna Roth · open · · R3` |
| Decided | human decisions | table: ID · Decision · Who · Date (ISO) · Quote · Replaces | D | `D7 · Now runs to 2027-01-27 · Anna Roth · 2026-12-16 · · ` |
| Changes | every change after Agreed; `Waiting: ` = raised, not yet decided | table: Date (ISO) · Change · Why · Trade-off · Who · Tell | – | `2027-01-08 · R3 Now → Next · the queue migration (R1) slipped 3 weeks · R5 moves up into Now · Anna Roth · pilot clinic lead` |

- Candidates is the truth; Value vs effort, Roadmap and Capacity are drawn from it: change the row first, then redraw in the same write
- A card or quadrant card a human dragged elsewhere = a human note: confirm with its owner, update the row, redraw
- Select colours never reuse the mark colours (yellow, violet, red); option colours are create-only and read back as hex (`orange` → `#ffbd83`) (verified)
- Theme colours: one hex per theme from `#B3E65F`, `#9FD5FF`, `#FFC48C`, `#A0E7E5`; Technical health `#DDDDD8`
- `Who`/`Owner` stay text: person cells refuse anyone outside the Miro workspace (spec)
- Open is **empty** when no row has State `open`. Answered → State `answered`, Answer = its `D` ID; rows stay
- Decided rows never change meaning: a reversal is a new row with `Replaces: D3`; readers skip replaced rows
- The Roadmap container with lanes, rows and cards as shapes, and its read-back (unverified): after the first write, read it back and check every card and arrow is there

```xml
<foreignObject id="open" x="64" y="192" data-type="table" data-title="Open"><table><thead><tr><th data-role="title">ID</th><th>Question</th><th>Owner</th><th data-type="select" data-options="open:orange, answered:green">State</th><th>Answer</th><th>Blocks</th></tr></thead><tbody></tbody></table></foreignObject>
```

## Async input

Comments, stickies and notes left between sessions.

- Miro stamps (`created_by`, comment authors) name the connected account by display name only, not the person (verified)
- Counts as a human's answer only when **both**: signed in text (`— Anna Roth`) or its Miro author maps to a header person; **and** that person may decide it (owner of the Open row, or decides that kind per SKILL.md)
- Otherwise: Proposal mark + a question to the owner in Open. Unsigned yellow notes are always proposals
- Where it goes: answer to an Open row → Decided (author, date), Open row `answered`; question → Open; other input → its frame
- Then reply with where it went (`→ Q7`, `→ D12`), resolve the comment
- Resume handles every unresolved comment, red hotspot, yellow note
- Several sessions at once: re-read a table right before writing; take the next free ID

## Mechanics

Tools: `mcp__miro__*` (also seen as `mcp__claude_ai_Miro__*`). `miro_url` = the board URL. `?moveToWidget` does **not** scope a read or search (verified); scope with `widget_ids` (read) or `scope_*` / `target_id` (search).

### Load the grammar

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"`; `canvas_load_format_skill(format_name="tables")` before any table; `canvas_load_format_skill(format_name="diagramming", notation="free_form", renderer="native")` before the Roadmap (all verified)
- Each lands in a file (`.skill`). Extract with python only: FRAME, SHAPE, STICKY, TEXT, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit / partial edit, escaping; tables: Cells, Editing, Read-back
- Done: those sections read in full, once per session

### Writes and reads

- **One** batched `canvas_update_from_svg` per round, carrying all of that round's rows and edits (a table write echoes the whole table: never one call per answer). May run in a background subagent while the next round's questions proceed; the review and session end wait for it
- Full-board read only at resume and review: text extracted with python; never raw SVG in the main context
- Cost (verified): ~330 chars per diagram element; ~1.2k per small table; a write echoes `result_svg` ≈ its input

### Create a board

1. `board_create(name, description)` (verified): returns `{miro_url, name}`; confirm with the user first. Refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<svg>`, one `<g id=… transform="translate(x,y)" data-frame="<title>">` per frame from Layout, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; inside: instruction line, empty tables, Header fields with placeholders; coordinates frame-relative (verified)
3. From `result_svg` record each frame's and each table's own `data-miro-id`
4. Header Index: one link per frame and per table; Legend per Marks
5. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout (verified)
- Done: 12 frames with exact titles; Index links every frame and table; roadmap link = board URL + `?moveToWidget=<Header id>`

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame, its children and its open comment threads (`<comment data-target data-author data-created>`), never its tables; several ids per call (verified). Full read: Header by id → Index → frame and table ids → each. Too large → file `{success, message, svg}`, read with python (verified)
- A read leaves out every connector with an end outside it, counted in `message` (verified)
- No Header id → `canvas_search(result_mode="areas", patterns=[frame titles])`; keep `type: frame` with exact `title` (verified)
- Text lives in: textArea bodies; `data-content` of stickies, shapes, connectors; `<td>` cells (`data-record-id`, `data-field-id`)

### Update

- Fresh ids from a read or the last `result_svg`; never invent or remember a `data-miro-id`
- Frame content: the frame's own `<g data-miro-id transform data-frame>` with its background rect, holding only what changes. Change: element with its `data-miro-id` and changed attributes, omitted ones keep their value; add: no `data-miro-id`. A bare `<g data-miro-id>` is skipped; a bare shape stub (`<rect data-miro-id data-content>`) updates a node inside a container inside a frame; moving a child needs its frame in the document (all verified)
- Escape `&`, `<`, `>`, and `=>` as `=&gt;`, in all text; one raw `&` fails the whole call (spec)
- Long text: `<edit><old>exact current text</old><new>…</new></edit>` (verified); a wrong `<old>` fails only that widget
- Delete, after the user confirmed the items: widget `data-deleted="true"` stub (verified); row `<tr data-record-id data-deleted="true"/>` (spec)
- Check `success`, `failed_items`, `skipped` (any entry = failure), measured dimensions; fix and resend: Miro skips an unresolved connector yet returns `success: true` (verified)
- Done: re-read shows the change; layout clean

### Tables

- Read, update and move by the table's own id, never through its frame
- Width and height ignored; the table sizes itself, `data-scale` only (spec)
- Row update: only the changed columns' `<th data-field-id>` + `<tr data-record-id>` with those cells; new `<tr>` without id; a select cell equals an option label exactly (verified)

### Connectors and links

- Connectors: ends are widgets in the same SVG or read-back `m<id>`s, never frames (verified)
- Frame link: `https://miro.com/app/board/<boardId>/?moveToWidget=<frame data-miro-id>`; in textAreas `<a href="<link>">Roadmap</a>` (verified). References are full URLs

### Comments

All verified. Handling: Async input.

- `comment_list_comments(miro_url, resolved=false, from_date?, limit≤50, offset)` → author (display name + user id), replies, position `canvas` (x, y) or `attached` (item id)
- `comment_create(miro_url, content, x, y)`; `comment_reply(miro_url, comment_id, content)`; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete
