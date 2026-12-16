# Board

The contract miro-spec and miro-tickets both follow: one Miro board per spec; layout, IDs, marks, maps, the stop rule, frames, tables, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised. **unverified**: tool seen, parameters or behaviour unknown. First use of a spec/unverified mechanic: check the read-back, then correct this file.

## Layout

| Frame | x | y | w | h |
|---|---|---|---|---|
| Header | 0 | 0 | 6880 | 800 |
| Today flow | 0 | 1120 | 1600 | 1200 |
| Today map | 1760 | 1120 | 3360 | 1200 |
| Data anatomy | 5280 | 1120 | 1600 | 1200 |
| Shapes | 0 | 2480 | 6880 | 1200 |
| Target flow | 0 | 3840 | 1600 | 1200 |
| Change map | 1760 | 3840 | 3360 | 1200 |
| Deployment | 5280 | 3840 | 1600 | 1200 |
| Runtime | 0 | 5200 | 3360 | 1200 |
| Stages | 3520 | 5200 | 3360 | 1200 |
| Problem | 0 | 6720 | 1600 | 1200 |
| Outcome | 1760 | 6720 | 1600 | 1200 |
| Users | 3520 | 6720 | 1600 | 1200 |
| Out of scope | 5280 | 6720 | 1600 | 1200 |
| User stories | 0 | 8080 | 3360 | 1200 |
| Examples | 3520 | 8080 | 3360 | 1200 |
| Pictures | 0 | 9440 | 3360 | 1200 |
| Terms | 3520 | 9440 | 3360 | 1200 |
| Interfaces | 0 | 10960 | 3360 | 1200 |
| Seams to test | 3520 | 10960 | 3360 | 1200 |
| Data | 0 | 12320 | 1600 | 1200 |
| Risks | 1760 | 12320 | 1600 | 1200 |
| Open | 7200 | 1120 | 3360 | 12400 |
| Decided | 10720 | 1120 | 3360 | 12400 |
| Tickets | 14240 | 1120 | 3360 | 12400 |

- Chapters: Map (Today flow … Stages), the foundation; Behaviour (Problem … Terms); Design (Interfaces … Risks); labels: loose `<text>`, Noto Sans 67 bold, in the 320 gap above their first row; right of them Open, Decided, Tickets grow down with nothing below
- Deployment, Runtime, Stages: created only when the feature type needs them (SKILL.md step 3); their spots stay empty otherwise
- Frame title = the name above exactly, no number; agents find frames by title
- Unit 1600 wide, gap 160 between frames, 320 between chapters, padding 64 inside frames
- Tables are never frame children, even placed inside one (verified), and ~1,500 wide (6 columns 1534, 2 columns 1493): a frame holding one is ≥ 3360 wide; moving or growing a frame moves each of its tables by id (`<foreignObject data-type="table" data-miro-id x y/>`) in the same update
- Frames only grow: shrinking below the children's rendered bounds is refused (verified). Grow → move every frame below it down by the same amount, its tables too, one update; text never shrinks to fit
- Done: every frame contains its widgets' and tables' `data-rendered-bounds` with 64 to spare; no overlaps

## IDs

- `S` story, `E` example, `M` module (a Change map node), `I` interface item (one method, error or type), `C` stored-data change, `D` decided, `Q` open
- Never reused or renumbered; next free number per prefix
- `M` on its Change map node; `I` on its arrow and in the code widget's `data-title`; `C` on its store and in the Data widget's `data-title`
- Rows and tickets cite IDs; links reach frames, never rows

## Marks

Agents read only text reliably. Every mark is text first; colour repeats it for humans.

- **Instruction line**: first textArea in each frame, the frame's Holds below, `<i>` italic, grey `#595959`, 33; template, never content
- **Proposal**: anything an agent, subagent, prototype or outside source put on the board that no human accepted: text starts `Proposal: ` (table row: ID cell `Proposal: S4`; map: one textArea `Proposal: this map` above it); sticky `violet`. Accepted → prefix and colour gone in the same edit as its Decided row. Rejected → removed, or Decided `Rejected: <what>, because <why>` when an implementer would reinvent it
- **Hotspot** (EventStorming): `red` sticky anyone drops = a question → Open; on a map, beside its node; prefixed with its `Q` ID, removed once answered
- **Human note**: `yellow` or `light_yellow` sticky (Miro's default reads `light_yellow`) = input for its frame → folded into the frame's text or table; then ask once to delete the folded stickies
- **Twin**: every image and mockup has a textArea beside it saying the same in words, every visible text verbatim (image_get_data failed in 4 of 4 real calls, verified). Maps, code and Mermaid read back exactly: no twin
- **Legend** in the header: Proposal, Hotspot, Human note, Twin, map statuses; each with the Miro colour a human picks
- Style: Miro Bright Paper (composer step `design`): white frames, Noto Sans, titles as ink; content text 22 `#595959`; colours only the marks' and the maps'. Map nodes keep Miro's Open Sans 14

## Maps

Every map: native shapes and connectors in one `<g data-diagram>` container, never an image. Flows too: nodes are actors (people, jobs, systems) and work objects, arrows numbered activities (`3. finds it Mon`), in the product's words.

- Node: `name` as in code; line 2 `changed`, `new` or `removed`, then ` · ` its IDs: `letter<br>changed · M1`, `letter table<br>changed · C1`; no line 2 = existing
- Arrow: a connector from the one who acts to the one acted on (caller → callee; writer or reader → store), inside its container; label `<kind>`, then ` · new|changed|removed`, then ` · ` its I-IDs: `calls takeOver · new · I1–I2`; code moving: `moves: <what>`, old home → new
- Colour repeats the text, fill/stroke: existing `#DDDDD8`/`#A8A8A0`, changed `#FFE86D`/`#CBB333`, new `#B3E65F`/`#84AC43`; removed arrow `#A8A8A0` dashed `5,5`; moves `#7D6DD4` dotted `2,2`, width 3
- One name per element across Today and Change map, and across Today and Target flow: the later one starts as a copy
- ~15 nodes per map; more → a container map plus one component map per changed container
- Runtime: a Mermaid `sequenceDiagram` in `<foreignObject data-type="diagram" data-title>`; its footprint reads 1600×900 whatever it renders; native sequence lifelines render rotated (both verified)
- **Read-back**, after every map write: `canvas_read_as_svg(widget_ids=[container ids])` into a file, then `python3 -I scripts/mapparse.py <file> --expect '<map>=<nodes>/<edges>'` (beside this file) with the counts you sent. Exit 1 (a count differs, a connector end missing, a label off this notation) → fix and resend: Miro skips an unresolved connector yet returns `success: true` (verified)

## Stop rule

Every review (miro-spec's AFK review; miro-tickets' code check, provenance, cold read) asks a human only when the answer changes what a user sees or does; a cross-module interface, ownership, a name or stored data; or a ticket's cut or blockers.

Everything else: you decide; one Decided row in its exact text (`<topic>: implementer's call`, or the concrete default), Who `agent`, listed once for veto (miro-spec: session end; miro-tickets: step 7); nobody is asked.

## Async input

Comments, stickies and notes left between sessions.

- Miro stamps (`created_by`, comment authors) name the connected account by display name only, not the person (verified)
- Counts as a human's answer only when **both**: signed in text (`— Anna Roth`) or its Miro author maps to a header person (header lists the exact Miro display name of each person who leaves async input); **and** that person may decide it (owner of the Open row, or decides that kind)
- Otherwise: Proposal mark + a question to the owner in Open. Unsigned yellow notes are always proposals
- Where it goes: answer to an Open row → Decided (author, date), Open row `answered`; question → Open; other input → its frame; comment's frame = the frame whose read shows it (Read)
- Then reply with where it went (`→ Q7`, `→ D12`), resolve the comment
- Resume handles every unresolved comment, red hotspot, yellow note
- Several sessions at once: re-read a table right before writing; take the next free ID

## Privacy

- Problem, flows, Pictures, Examples: invented patients, wards and names only
- Screenshots only from a dev or preview stage with mock data
- A real patient name or record seen on the board → remove it at once, tell the spec owner

## Frames

Holds doubles as the instruction line. Writer: spec = miro-spec, tickets = miro-tickets; map frames: widget per Maps, IDs only on the Change map. Example: a resident takes over an absent colleague's open letter (invented; not in Vonto); arrows written `from → to: label`.

| Frame | Holds | Widget · columns | IDs | Writer | Example |
|---|---|---|---|---|---|
| Header | title, one-line goal, board status (Drafting · Ready for tickets · Ticketed), repo, parent issue / milestone / `none`, people, links, Index, Legend | `<text>` 90 bold title; textAreas: fields, Index, Legend | – | spec; tickets: Ticketed | `Board status: Drafting · Repo: VontoHealth/vonto · Parent: <a href="https://github.com/VontoHealth/vonto/issues/234">#234</a> · Anna Roth (Miro: Anna Roth): chief physician, non-technical, decides clinical behaviour` |
| Today flow | the Problem case's journey today | map | – | spec | `Dr. Lenz → department list: 3. finds Kim's open letter Mon` |
| Today map | containers and components of this area; every writer, reader and exit of its data; facts | map + Sources textArea (`<element>: <path>`) | – | spec | `nightly export (job) → letter table: reads author` |
| Data anatomy | one real record's shape; the existing state machine | map: nested boxes; states with `<event> by <who>` arrows | – | spec | `draft → submitted: submit by author` |
| Shapes | 2–3 candidate shapes side by side, each a fat-marker change map with its cost | one map + textArea per shape | – | spec | `B: Übernehmen on an absent colleague's open letter · 1 new, 2 changed · ~1 day` |
| Target flow | the picked shape's journey | map | – | spec | `Dr. Lenz → Kim's open letter: 2. Übernehmen` |
| Change map | Today map marked: statuses, `moves`, hotspots; the Design index | map | M, I, C | spec | `rpc → letter: calls takeOver · new · I1–I2` |
| Deployment · Runtime · Stages | processes and infra · call order · shippable stages, today → target | map · Mermaid · map per stage | – | spec | stage 1: `letter → letter table: writes takenOverBy · new` |
| Problem | one concrete case today, from the user's side; who suffers | textArea | – | spec | `Fri Dr. Kim starts leave with 3 open letters on ward 4B; Mon Dr. Lenz finds them only in the department list; patient M. Muster leaves Tue without a letter` |
| Outcome | lines false today, true after; what keeps working; appetite | textArea, one line each | – | spec | `[ ] Lenz takes over Kim's open letter; it is in his own list the same minute` |
| Users | roles, human and system; may / may not | textArea, one line each | – | spec | `resident: takes over open letters in their department; may not take over a submitted one` |
| Out of scope | what we won't do, and where it goes instead | textArea, one line each | – | spec | `Taking over all of a colleague's letters at once: later` |
| User stories | As <role>, I want …, so that … | table: ID · As · I want · So that | S | spec | `S1 · resident · take over an absent colleague's open letter · the patient leaves with a finished letter` |
| Examples | given / when / then, each Given self-contained (no other E cited); edge and failure cases; become test expectations | table: ID · Title · Story · Given · When · Then · Case (select: happy:green, edge:orange, failure:dark_gray) · Arrow | E | spec | `E2 · Submitted letter · S1 · Kim's letter is submitted · Lenz takes it over · sees "Submitted letters stay with their author"; author stays Kim · failure · rpc → letter` |
| Pictures | mockups, screen anatomy, dev-stage screenshots | image, shapes or prototype; images with their twin | – | spec | twin: `Letter page: "Übernehmen" next to the author's name on open letters of others` |
| Terms | words this spec adds or sharpens | table: Term · UI word · Code name · Meaning · Avoid | – | spec | `take over · Übernehmen · takeOver · a resident becomes author of a colleague's open letter · handover, Übergabe (means submit)` |
| Interfaces | services, methods, errors, data shapes | one code widget per service, repo's language | I | spec | `data-title="letter · Letter · I1–I2"`: `takeOver(letterId: LetterId): Effect<Letter, LetterStatusConflict \| NotSameDepartment>` |
| Seams to test | where each example is tested | table: Examples · Arrow · Seam · Level (select: unit:blue, integration:cyan, e2e:dark_green) · Prior art (test name, never a path) | – | spec | `E1–E5 · rpc → letter · Letter.takeOver · integration · nextStatus > checks the status before the capability` |
| Data | stored changes, migration, deletion | code widget for shapes; textArea for migration, deletion | C | spec | `C1 letter: author → the taker; each takeover stored (from, to, when) · existing letters: none` |
| Risks | what will bite; how each is handled | textArea, one line each | – | spec | `Two residents take over one letter at once → second sees "Already taken over by Dr. Lenz"` |
| Open | every open question with an owner | table: ID · Question · Owner · Kind (select: behaviour:blue, technical:dark_blue) · State (select: open:orange, answered:green) · Answer · Blocks | Q | spec; tickets: gaps, findings | `Q4 · May a resident take over a letter from another department? · Anna Roth · behaviour · open · · S1` |
| Decided | human decisions; stop-rule rows (Who `agent`) | table: ID · Decision · Who · Date (ISO) · Quote · Replaces | D | spec; tickets: findings | `D7 · A taken-over letter keeps its case number · Anna Roth · 2026-12-15 · · ` |
| Tickets | one row per filed issue | table: Issue (`<th data-type="link">`) · Title · Builds · Blocked by | – | tickets | `[#412](https://github.com/VontoHealth/vonto/issues/412) · Take over a colleague's open letter · S1, E1–E4, M1, I1–I2, C1 · #410` |

- Select colours never reuse the mark colours (yellow, violet, red); option colours are create-only and read back as hex (`orange` → `#ffbd83`) (verified)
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

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"`; `canvas_load_format_skill(format_name="tables")` before any table; `canvas_load_format_skill(format_name="diagramming", notation="free_form", renderer="native")` before any map (all verified)
- design 19k, dsl 84k, tables 32k, diagramming 6k chars; each lands in a file (`.skill`). Extract with python only: FRAME, SHAPE, STICKY, TEXT, CODE, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit / partial edit, escaping; tables: Cells, Editing, Read-back. ~35k
- Done: those sections read in full, once per session

### Writes and reads

- **One** batched `canvas_update_from_svg` per round, carrying all of that round's rows and edits (a table write echoes the whole table: never one call per answer). May run in a background subagent while the next round's questions proceed; the readiness gate and session end wait for it
- Full-board read only at resume, readiness gate, miro-tickets step 2: per Read, text extracted with python, maps through `scripts/mapparse.py`, code verbatim; never raw SVG in the main context
- Cost (verified): ~330 chars per map element (20 elements ≈ 7k raw, ≈ 1k parsed); ~1.2k per small table or code widget; Mermaid ~8× cheaper than the same native flow; a write echoes `result_svg` ≈ its input

### Create a board

1. `board_create(name, description)` (verified): returns `{miro_url, name}`; confirm with the user first. Refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<svg>`, one `<g id=… transform="translate(x,y)" data-frame="<title>">` per frame from Layout, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; inside: instruction line, empty tables, Header fields with placeholders; coordinates frame-relative. Verified (20 items in one call; 276 in one update)
3. From `result_svg` record each frame's and each table's own `data-miro-id`
4. Header Index: one link per frame and per table, grouped Map · Behaviour · Design · Open, Decided, Tickets; Legend per Marks
5. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout (verified)
- Done: 22 frames with exact titles (Deployment, Runtime, Stages only when needed); Index links every frame and table; spec link = board URL + `?moveToWidget=<Header id>`

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame, its children and its open comment threads (`<comment data-target data-author data-created>`), never its tables; several ids per call (verified). Full read: Header by id → Index → frame and table ids → each. Too large → file `{success, message, svg}`, read with python (verified)
- A read leaves out every connector with an end outside it, counted in `message` (verified): an arrow leaving its map is invisible to map reads
- No Header id → `canvas_search(result_mode="areas", patterns=[frame titles])`; keep `type: frame` with exact `title` (verified)
- `canvas_search(result_mode="matches")` matches table cells (table id, no parent), connector labels (parent = container) and code; code text inside `<…>` only with `re:<name>`; table bounds come back 1×1 (verified): never place content by search bounds
- Text lives in: textArea bodies; `data-content` of stickies, shapes, connectors; `<td>` cells (`data-record-id`, `data-field-id`); code widgets: the body; Mermaid: the source (both verbatim, verified); images: their twin only

### Update

- Fresh ids from a read or the last `result_svg`; never invent or remember a `data-miro-id`
- Frame content: the frame's own `<g data-miro-id transform data-frame>` with its background rect, holding only what changes. Change: element with its `data-miro-id` and changed attributes, omitted ones keep their value; add: no `data-miro-id`. A bare `<g data-miro-id>` is skipped; a bare shape stub (`<rect data-miro-id data-content>`) updates a node inside a container inside a frame; a connector restated with read-back `m<id>` ends needs no ends in the document; moving a child needs its frame in the document (all verified)
- Escape `&`, `<`, `>`, and `=>` as `=&gt;`, in all text; one raw `&` fails the whole call (spec)
- Long text and code: `<edit><old>exact current text</old><new>…</new></edit>`, several per stub (verified on code); a wrong `<old>` fails only that widget, `success: false`, `failed_items` names the closest live text
- Delete, after the user confirmed the items: widget `data-deleted="true"` stub (verified); row `<tr data-record-id data-deleted="true"/>` (spec)
- Check `success`, `failed_items`, `skipped` (any entry = failure), measured dimensions; fix and resend
- Done: re-read shows the change; maps pass `scripts/mapparse.py`; layout clean

### Tables

- Read, update and move by the table's own id, never through its frame (Layout)
- Width and height ignored; the table sizes itself, `data-scale` only (spec)
- Row update: only the changed columns' `<th data-field-id>` + `<tr data-record-id>` with those cells; new `<tr>` without id; a select cell equals an option label exactly (verified)
- Link cells only in `<th data-type="link">` columns, `[label](url)` (spec); other cells cite IDs

### Code, connectors, links

- Code widget (verified): `<rect data-type="custom-widget" data-widget-type="code" data-language="typescript" data-title="<module> · <Service> · I3–I7">…</rect>`; generics escaped (`Effect&lt;Letter, …&gt;`); `result_svg` omits the body, a read returns it; a body edit leaves `data-title`: update the I range there too
- Connectors: ends are widgets in the same SVG or read-back `m<id>`s, never frames
- Frame link: `https://miro.com/app/board/<boardId>/?moveToWidget=<frame data-miro-id>`; in textAreas `<a href="<link>">Interfaces</a>` (verified). References are full URLs; `#412` stays dead text (spec)

### Comments

All verified. Handling: Async input.

- `comment_list_comments(miro_url, resolved=false, from_date?, limit≤50, offset)` → author (display name + user id), replies, position `canvas` (x, y) or `attached` (item id), never a frame; `miro_url?moveToWidget=<id>` lists one item's threads
- `comment_create(miro_url, content, x, y)`, attached to an item via `miro_url?moveToWidget=<id>`; `comment_reply(miro_url, comment_id, content)` returns the thread; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete
