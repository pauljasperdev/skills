# Board

The contract miro-spec and miro-tickets both follow: one Miro board per spec; layout, IDs, marks, the stop rule, frames, tables, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised. **unverified**: tool seen, parameters or behaviour unknown. First use of a spec/unverified mechanic: check the read-back, then correct this file.

## Layout

| Frame | x | y | w | h |
|---|---|---|---|---|
| Header | 0 | 0 | 6880 | 800 |
| Problem | 0 | 1120 | 1600 | 1200 |
| Outcome | 1760 | 1120 | 1600 | 1200 |
| Users | 3520 | 1120 | 1600 | 1200 |
| Terms | 5280 | 1120 | 1600 | 1200 |
| User stories | 0 | 2480 | 3360 | 1200 |
| Examples | 3520 | 2480 | 3360 | 1200 |
| Pictures | 0 | 3840 | 5120 | 1200 |
| Out of scope | 5280 | 3840 | 1600 | 1200 |
| Module map | 0 | 5360 | 3360 | 1200 |
| Interfaces | 3520 | 5360 | 3360 | 1200 |
| Data | 0 | 6720 | 1600 | 1200 |
| Seams to test | 1760 | 6720 | 3360 | 1200 |
| Risks | 5280 | 6720 | 1600 | 1200 |
| Open | 7200 | 1120 | 3360 | 6800 |
| Decided | 10720 | 1120 | 3360 | 6800 |
| Tickets | 14240 | 1120 | 3360 | 6800 |

- Chapters: Behaviour (Problem … Out of scope), Design (Module map … Risks); right of them Open, Decided, Tickets grow down with nothing below
- Chapter labels `Behaviour`, `Design`: loose `<text>`, Noto Sans 67 bold, in the 320 gap above their first row
- Frame title = the name above exactly, no number; agents find frames by title
- Unit 1600 wide, gap 160 between frames, 320 between chapters, padding 64 inside frames
- Frames only grow: shrinking below the children's rendered bounds is refused (verified). Grow → move every frame below it down by the same amount, one update; text never shrinks to fit
- Done: every frame contains its widgets' `data-rendered-bounds` with 64 to spare; no overlaps

## IDs

- `S` story, `E` example, `M` module, `I` interface item (one method, error or type), `C` stored-data change, `D` decided, `Q` open
- Never reused or renumbered; next free number per prefix
- `M`/`I`/`C` live in the code widget's `data-title` or first comment line, and in its twin text
- Rows and tickets cite IDs; links reach frames, never rows

## Marks

Agents read only text reliably. Every mark is text first; colour repeats it for humans.

- **Instruction line**: first textArea in each frame, the frame's Holds below, `<i>` italic, grey `#595959`, 33; template, never content
- **Proposal**: anything an agent, subagent, prototype or outside source put on the board that no human accepted: text starts `Proposal: ` (table row: ID cell `Proposal: S4`); sticky `violet`. Accepted → prefix and colour gone in the same edit as its Decided row. Rejected → removed, or Decided `Rejected: <what>, because <why>` when an implementer would reinvent it
- **Hotspot** (EventStorming): `red` sticky anyone drops = a question → Open; sticky prefixed with its `Q` ID, removed once answered
- **Human note**: `yellow` or `light_yellow` sticky (Miro's default reads `light_yellow`) = input for its frame → folded into the frame's text or table; then ask once to delete the folded stickies
- **Drawing twin**: every drawing, image, mockup, module map has a textArea beside it saying the same in words, every visible text verbatim (image_get_data failed in 4 of 4 real calls, verified)
- **Legend** in the header: Proposal, Hotspot, Human note, Drawing twin; each with the Miro colour a human picks
- Style: Miro Bright Paper (composer step `design`): white frames, Noto Sans, titles as ink; content text 22 `#595959`; colours only the marks'

## Stop rule

Every review (miro-spec's AFK review; miro-tickets' code check, provenance, cold read) asks a human only when the answer changes what a user sees or does; a cross-module interface, ownership, a name or stored data; or a ticket's cut or blockers.

Everything else: you decide; one Decided row in its exact text (`<topic>: implementer's call`, or the concrete default), Who `agent`, listed once for veto (miro-spec: session end; miro-tickets: step 7); nobody is asked.

## Async input

Comments, stickies and notes left between sessions.

- Miro stamps (`created_by`, comment authors) name the connected account, not the person
- Counts as a human's answer only when **both**: signed in text (`— Anna Roth`) or its Miro author maps to a header person (header lists the Miro name of each person who leaves async input); **and** that person may decide it (owner of the Open row, or decides that kind)
- Otherwise: Proposal mark + a question to the owner in Open. Unsigned yellow notes are always proposals
- Where it goes: answer to an Open row → Decided (author, date), Open row `answered`; question → Open; other input → its frame; comment's frame = the geometry row containing its position
- Then reply with where it went (`→ Q7`, `→ D12`), resolve the comment
- Resume handles every unresolved comment, red hotspot, yellow note
- Several sessions at once: re-read a table right before writing; take the next free ID

## Privacy

- Problem, Pictures, Examples: invented patients, wards and names only
- Screenshots only from a dev or preview stage with mock data
- A real patient name or record seen on the board → remove it at once, tell the spec owner

## Frames

Holds doubles as the instruction line. Writer: spec = miro-spec, tickets = miro-tickets. Example: a resident takes over an absent colleague's open letter (invented; not in Vonto).

| Frame | Holds | Widget · columns | IDs | Writer | Example |
|---|---|---|---|---|---|
| Header | title, one-line goal, board status (Drafting · Ready for tickets · Ticketed), repo, parent issue / milestone / `none`, people, links, Index, Legend | `<text>` 90 bold title; textAreas: fields, Index, Legend | – | spec; tickets: Ticketed | `Board status: Drafting · Repo: VontoHealth/vonto · Parent: <a href="https://github.com/VontoHealth/vonto/issues/234">#234</a> · Anna Roth (Miro: Anna Roth): chief physician, non-technical, decides clinical behaviour` |
| Problem | one concrete case today, from the user's side; who suffers | textArea | – | spec | `Fri Dr. Kim starts leave with 3 open letters on ward 4B; Mon Dr. Lenz finds them only in the department list; patient M. Muster leaves Tue without a letter` |
| Outcome | lines false today, true after; what keeps working; appetite | textArea, one line each | – | spec | `[ ] Lenz takes over Kim's open letter; it is in his own list the same minute` |
| Users | roles, human and system; may / may not | textArea, one line each | – | spec | `resident: takes over open letters in their department; may not take over a submitted one` |
| Terms | words this spec adds or sharpens | table: Term · UI word · Code name · Meaning · Avoid | – | spec | `take over · Übernehmen · takeOver · a resident becomes author of a colleague's open letter · handover, Übergabe (means submit)` |
| User stories | As <role>, I want …, so that … | table: ID · As · I want · So that | S | spec | `S1 · resident · take over an absent colleague's open letter · the patient leaves with a finished letter` |
| Examples | given / when / then, each Given self-contained (no other E cited); edge and failure cases; become test expectations | table: ID · Title · Story · Given · When · Then · Case (select: happy:green, edge:orange, failure:dark_gray) | E | spec | `E2 · Submitted letter · S1 · Kim's letter is submitted · Lenz takes it over · sees "Submitted letters stay with their author"; author stays Kim · failure` |
| Pictures | flows, mockups, dev-stage screenshots | image, shapes or prototype; each with its twin | – | spec | twin: `Letter page: "Übernehmen" next to the author's name on open letters of others` |
| Out of scope | what we won't do, and where it goes instead | textArea, one line each | – | spec | `Taking over all of a colleague's letters at once: later` |
| Module map | owners, dependency direction | `<g data-diagram>`: shapes (C4: name, owner, responsibility) + labelled connectors + twin | M | spec | twin: `M1 letter: owns author and takeovers (changed) · web → server → letter` |
| Interfaces | services, methods, errors, data shapes | one code widget per service, repo's language | I | spec | `data-title="letter · Letter · I1–I2"`: `takeOver(letterId: LetterId): Effect<Letter, LetterStatusConflict \| NotSameDepartment>` |
| Data | stored changes, migration, deletion | code widget for shapes; textArea for migration, deletion | C | spec | `C1 letter: author → the taker; each takeover stored (from, to, when) · existing letters: none` |
| Seams to test | where each example is tested | table: Examples · Module · Seam · Level (select: unit:blue, integration:cyan, e2e:dark_green) · Prior art (test name, never a path) | – | spec | `E1–E5 · letter · Letter.takeOver · integration · nextStatus > checks the status before the capability` |
| Risks | what will bite; how each is handled | textArea, one line each | – | spec | `Two residents take over one letter at once → second sees "Already taken over by Dr. Lenz"` |
| Open | every open question with an owner | table: ID · Question · Owner · Kind (select: behaviour:blue, technical:dark_blue) · State (select: open:orange, answered:green) · Answer · Blocks | Q | spec; tickets: gaps, findings | `Q4 · May a resident take over a letter from another department? · Anna Roth · behaviour · open · · S1` |
| Decided | human decisions; stop-rule rows (Who `agent`) | table: ID · Decision · Who · Date (ISO) · Quote · Replaces | D | spec; tickets: findings | `D7 · A taken-over letter keeps its case number · Anna Roth · 2026-12-15 · · ` |
| Tickets | one row per filed issue | table: Issue (`<th data-type="link">`) · Title · Builds · Blocked by | – | tickets | `[#412](https://github.com/VontoHealth/vonto/issues/412) · Take over a colleague's open letter · S1, E1–E4, M1, I1–I2, C1 · #410` |

- Select colours never reuse the mark colours (yellow, violet, red); option colours are create-only (verified)
- `Who`/`Owner` stay text: person cells refuse anyone outside the Miro workspace (spec)
- Open is **empty** when no row has State `open`; **clear** when empty, or every open row's Blocks story is cut to Out of scope by the spec owner (Decided row). Answered → State `answered`, Answer = its `D` ID; rows stay
- Decided rows never change meaning: a reversal is a new row with `Replaces: D3`; readers skip replaced rows. `<topic>: implementer's call` is a Decided row like any other
- Builds cites IDs; a prefactor cites the IDs it enables; the issue body carries the frame links

```xml
<foreignObject id="open" x="64" y="192" data-type="table" data-title="Open"><table><thead><tr><th data-role="title">ID</th><th>Question</th><th>Owner</th><th data-type="select" data-options="behaviour:blue, technical:dark_blue">Kind</th><th data-type="select" data-options="open:orange, answered:green">State</th><th>Answer</th><th>Blocks</th></tr></thead><tbody></tbody></table></foreignObject>
```

## Mechanics

Tools: `mcp__miro__*` (also seen as `mcp__claude_ai_Miro__*`). `miro_url` = the board URL. `?moveToWidget` does **not** scope a read or search (verified: search returned items outside the frame); scope with `widget_ids` (read) or `scope_*` / `target_id` (search).

### Load the grammar

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"` to create, `step="edit"` to edit; `canvas_load_format_skill(format_name="tables")` before any table (verified)
- ~116k chars, lands in a file (`.skill`). Extract with python only: FRAME, SHAPE, STICKY, TEXT, CODE, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit / partial edit, escaping; tables: Cells, Editing, Read-back. ~35k
- Done: those sections read in full, once per session

### Writes and reads

- **One** batched `canvas_update_from_svg` per round, carrying all of that round's rows and edits (a table write echoes the whole table: never one call per answer). May run in a background subagent while the next round's questions proceed; the readiness gate and session end wait for it
- Full-board read only at resume, readiness gate, miro-tickets step 2: per Read, text extracted with python, code and twins verbatim; never raw SVG in the main context

### Create a board

1. `board_create(name, description)` (unverified): the client asks the user to confirm; URL from the result. Refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<svg>`, one `<g id=… transform="translate(x,y)" data-frame="<title>">` per frame from Layout, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; inside: instruction line, empty tables, Header fields with placeholders; coordinates frame-relative. Verified (20 items in one call; 276 in one update)
3. From `result_svg` record each frame's and each table's own `data-miro-id`
4. Header Index: one link per frame, grouped Behaviour · Design · Open, Decided, Tickets; Legend per Marks
5. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout (verified)
- Done: 17 frames with exact titles; Index links every frame; spec link = board URL + `?moveToWidget=<Header id>`

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame and its children; several ids per call (verified). Full read: Header by id → Index → frame ids → every frame. Too large → file `{success, message, svg}`, read with python (verified)
- No Header id → `canvas_search(result_mode="areas", patterns=[frame titles])`; keep `type: frame` with exact `title` (verified)
- `canvas_search(result_mode="matches")` matches table cell text, returns the table id + parent; table bounds come back 1×1 (verified): never place content by search bounds
- Text lives in: textArea bodies; `data-content` of stickies, shapes, connectors; `<td>` cells (`data-record-id`, `data-field-id`); code widgets: their twin (below); images: their twin only

### Update

- Fresh ids from a read or the last `result_svg`; never invent or remember a `data-miro-id`
- Frame content: the frame's own `<g data-miro-id transform data-frame>` with its background rect, holding only what changes. Change: element with its `data-miro-id` and changed attributes, omitted ones keep their value; add: no `data-miro-id` (both verified). A bare `<g data-miro-id>` is skipped; moving a child needs its frame in the document (verified)
- Escape `&`, `<`, `>` in all text; one raw `&` fails the whole call (spec)
- Long text: `<edit><old>exact current text</old><new>…</new></edit>` (spec, never sent); `failed_items` names the closest live text
- Delete, after the user confirmed the items: widget `data-deleted="true"` stub (verified); row `<tr data-record-id data-deleted="true"/>` (spec)
- Check `success`, `failed_items`, `skipped` (any entry = failure), measured dimensions; fix and resend
- Done: re-read shows the change; layout clean

### Tables

- Read and update by the table's own id, never through its frame
- Width and height ignored; the table sizes itself, `data-scale` only (spec). An overflowing table is not the frame's child (unverified): grow the frame before the table reaches frame height − 64
- Row update: only the changed columns' `<th data-field-id>` + `<tr data-record-id>` with those cells; new `<tr>` without id; a select cell equals an option label exactly (verified)
- Link cells only in `<th data-type="link">` columns, `[label](url)` (spec); other cells cite IDs

### Code, connectors, links

- Code widget (0 real uses, spec): `<rect data-type="custom-widget" data-widget-type="code" data-language="typescript" data-title="<module> · <Service> · I3–I7">…</rect>`; generics escaped (`Effect&lt;Letter, …&gt;`). `result_svg` omits the body; reading it back unverified → the code also as twin text, or verify first
- Connectors: endpoints are widgets in the same SVG, never frames; an unresolved endpoint is `skipped` with `success: true` (verified). Module map: `canvas_load_format_skill(format_name="diagramming")` first, then a `<g data-diagram>` container
- Frame link: `https://miro.com/app/board/<boardId>/?moveToWidget=<frame data-miro-id>`; in textAreas `<a href="<link>">Interfaces</a>` (verified). References are full URLs; `#412` stays dead text (spec)
- `board_show(miro_url)`: optional, never a Done condition

### Comments

All unverified (Miro docs); check the author format on first use. Handling: Async input.

- `comment_list_comments(miro_url, resolved=false, from_date?, limit≤50, offset)` → author, replies, position (not frame)
- `comment_create(miro_url, content, x, y)`; `comment_reply(miro_url, comment_id, content)`; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete
