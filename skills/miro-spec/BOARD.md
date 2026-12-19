# Board

The contract miro-spec and miro-tickets both follow: one Miro board per spec; layout, readability, IDs, marks, maps, the stop rule, frames, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised. First use of a spec mechanic: check the read-back, then correct this file. New findings during a session go to the log folder's miro-notes.md; session end merges them here.

## Layout

- Header at (0, 0), 6880 wide. Open at x −2080, 1920 wide; Decided at x −4000, 1760 wide; both from y 0, growing down. Frame headline at y 64, its table at y 192
- Content rows below the header, each written at its phase's end; a frame exists only once it has content:

| Row | Phase | Frames, left to right from x 0, gap 160 |
|---|---|---|
| 1 | 2 | Problem · Goal · Shapes · Out of scope |
| 2 | 3 | Today flow · Today map · Target flow · Change map · Deployment |
| 3 | 3 | User stories · Examples or Checks · Stages · Pictures · Terms |
| 4 | 4 | Interfaces · Data |

- A row's y = the bottom of the tallest frame above + 320
- Size at creation: the content's rendered bounds from a read + 64 on every side, ≥1600 wide; a frame holding a table: the table's width + 128. Frames only grow (verified: shrinking below the children's bounds is refused); grow → move every row below down by the same amount, its tables by id, in one update
- Frame title = the name in Frames exactly; agents find frames by title
- Done: every frame contains its widgets' and tables' `data-rendered-bounds` with 64 to spare; no overlaps

## Readability

- Every content frame: one headline (67 bold) stating its point as a claim ("One build goes to every clinic"), then a picture or cards, then ≤5 short items (28)
- Text in ink `#1a1a1a`; no instruction lines, no chapter labels, no grey body text
- Labels sit on the element they name: zones carry their name as title; status is a word on the element (map nodes: line 2 per Maps; zones, cards: `❌ missing`); colour only repeats the text; no legend
- Sources stay in facts.md; the canvas carries none
- Table cells: one short phrase each

### Before a link

Read each changed frame back as its reader would: the headline says what it is; it explains itself without another frame; ≤5 items; nothing overflows or overlaps; maps pass mapparse. Only then send the link.

## IDs

- `S` story, `E` example or check, `M` module (a Change map node), `I` interface item (one method, error or type), `C` stored-data change, `D` decided, `Q` open
- Never reused or renumbered; next free number per prefix across the Miro board and log.md
- `M` on its Change map node; `I` on its arrow and in the code widget's `data-title`; `C` on its store and in the Data widget's `data-title`
- Rows and issues cite IDs; links reach frames, never rows

## Marks

Agents read only text reliably: every mark is a word on the element; colour repeats it for humans.

- **Proposal**: anything no human accepted (agent, subagent, prototype, outside source): text starts `Proposal: ` (table row: ID cell `Proposal: S4`; map: a textArea `Proposal: this map` above it); sticky `violet`. Accepted → prefix and colour gone in the same write as its Decided row
- **Hotspot** (EventStorming): `red` sticky = a question → Open; prefixed with its `Q` ID, removed once answered
- **Human note**: `yellow` or `light_yellow` sticky (Miro's default reads `light_yellow`) = input for its frame → folded into the frame; then ask once to delete the folded stickies
- **Twin**: every image and mockup has a textArea beside it saying the same in words, every visible text verbatim (image_get_data failed in 4 of 4 calls, verified). Maps, code and Mermaid read back exactly: no twin

## Maps

Native shapes and connectors in one `<g data-diagram>` container, never an image. Flows too: nodes are actors (people, jobs, systems) and work objects, arrows numbered activities (`3. finds it Mon`).

- Node: `name` as in code, one line; line 2 `changed`, `new` or `removed`, then ` · ` its IDs: `letter<br>changed · M1`; no line 2 = existing
- Arrow: from the one who acts to the one acted on (caller → callee; writer or reader → store); label `<kind>`, then ` · new|changed|removed`, then ` · ` its I-IDs: `calls takeOver · new · I1–I2`; code moving: `moves: <what>`, old home → new
- Colour repeats the text, fill/stroke: existing `#DDDDD8`/`#A8A8A0`, changed `#FFE86D`/`#CBB333`, new `#B3E65F`/`#84AC43`; removed arrow `#A8A8A0` dashed `5,5`; moves `#7D6DD4` dotted `2,2`, width 3
- Infra: each environment or account a `containers-generic` stencil titled with its name (`staging account`), its processes and stores inside as nodes; arrows say who deploys or calls what; a repeat is its own node (`rc.N → rc.N+1`), never a self-loop
- Stages: one card per stage, left to right, no connectors (mapparse skips the frame): `📍 where`, what runs after it, what keeps working, rollback
- Runtime: a Mermaid `sequenceDiagram` in `<foreignObject data-type="diagram" data-title>` beside the Change map; its footprint reads 1600×900 whatever it renders; native sequence lifelines render rotated (verified)
- One name per element across Today and Change map, Today and Target flow: the later one starts as a copy; ~15 nodes per map, more → a container map plus one component map per changed container
- **Read-back** after every map write: the read into a file, then `python3 -I <miro-spec skill folder>/scripts/mapparse.py <file> --expect '<map>=<nodes>/<edges>'` (beside this file) with the counts you sent. Exit 1 → fix and resend: Miro skips an unresolved connector yet returns `success: true` (verified). Emoji and stencil titles pass (verified)

## Stop rule

Every review asks a human only when the answer changes what a user sees or does; a cross-module interface, ownership, a name or stored data; or a ticket's cut or blockers. Standard defaults (encryption on, backups, least-privilege roles, the existing region, naming and patterns) are below it, unless both answers are reasonable or the choice costs money or exposure. The shape pick is always above it.

Below it: you decide; one Decided row in its exact text (`<topic>: implementer's call`, or the concrete default), Who `agent`, listed once for veto (miro-spec: each phase end; miro-tickets: step 7).

## Async input

- Miro stamps (`created_by`, comment authors) name the connected account by display name only (verified)
- A human's answer only when **both**: signed (`— Anna Roth`) or its Miro author maps to a header person (the header holds the Miro display name of each person who leaves notes); **and** that person may decide it
- Otherwise: Proposal mark + a question to the owner in Open; unsigned yellow notes are always proposals
- Answer to an Open row → Decided (author, date), Open row `answered`; question → Open; other input → its frame; then reply where it went (`→ Q7`, `→ D12`), resolve the comment
- Several sessions at once: re-read a table right before writing; take the next free ID

## Privacy

- Problem, flows, Pictures, Examples: invented patients, wards and names only
- Screenshots only from a dev or preview stage with mock data
- A real patient name or record on the Miro board → remove it at once, tell the spec owner

## Frames

For: F feature, I infra, both if blank. Example: a resident takes over an absent colleague's open letter (invented); arrows written `from → to: label`.

| Frame | For | Holds | Widget | IDs | Example |
|---|---|---|---|---|---|
| Header | | title, one-line goal, kind, board status (Drafting · Ready for tickets `<date> @ <commit>` · Ticketed), repo, parent, Issues link, people, log path, Index | `<text>` 90 bold title; textAreas | – | `Board status: Drafting · Kind: feature · Repo: acme/app · Parent: milestone Letters · Log: ~/.miro-spec/uXjV…/ · Anna Roth: chief physician, decides clinical behaviour` |
| Problem | | one concrete case today | headline + ≤5 lines | – | `Fri Dr. Kim starts leave with 3 open letters; Mon Dr. Lenz finds them only in the department list` |
| Goal | | lines false today, true after; keeps working; appetite | headline + ≤5 checkbox lines | – | `[ ] Lenz takes over Kim's open letter; it is in his own list the same minute` |
| Shapes | | 2–3 candidates side by side with cost; the picked one marked `✅ picked` | one map + caption per shape | – | `B: Übernehmen on an absent colleague's letter · 1 new, 2 changed · ~1 day` |
| Out of scope | | what we won't do, where it goes instead | headline + cards | – | `Taking over all of a colleague's letters at once: later` |
| Today flow · Target flow | F | the Problem case's journey today · after the picked shape | map | – | `Dr. Lenz → Kim's open letter: 2. Übernehmen` |
| Today map | | containers and components; every writer, reader and exit of its data; facts | map | – | `nightly export (job) → letter table: reads author` |
| Change map | | Today map marked: statuses, `moves`, hotspots | map (+ Mermaid runtime) | M, I, C | `rpc → letter: calls takeOver · new · I1–I2` |
| Deployment | I | per environment: what runs there, who deploys it | map of stencils | – | `GitHub: deploy job → staging account: deploys rc · new` |
| User stories | F | As <role>, I want …, so that … | table: ID · As · I want · So that | S | `S1 · resident · take over an absent colleague's open letter · the patient leaves with a letter` |
| Examples | F | given / when / then, Given self-contained; become test expectations | table: ID · Title · Story · Given · When · Then · Case (select: happy:green, edge:orange, failure:dark_gray) · Seam | E | `E2 · Submitted letter · S1 · Kim's letter is submitted · Lenz takes it over · sees "Submitted letters stay with their author" · failure · Letter.takeOver` |
| Stages | I | shippable stages, today → target | cards | – | `Stage 1 · 📍 staging account · rc deploys on tag · dev unchanged · rollback: redeploy previous rc` |
| Checks | I | per stage: given / when / then, observable | table: ID · Title · Stage · Given · When · Then · Case (select as Examples) · Seam | E | `E4 · rc reaches staging · 1 · staging runs rc.3 · a maintainer tags rc.4 · staging serves rc.4 within 15 min · happy · deploy workflow` |
| Pictures | F | mockups, screen anatomy, dev-stage screenshots | image or shapes + twin | – | twin: `Letter page: "Übernehmen" next to the author's name on others' open letters` |
| Terms | | words this spec adds or sharpens | table: Term · UI word · Code name · Meaning · Avoid | – | `take over · Übernehmen · takeOver · a resident becomes author of a colleague's open letter · handover` |
| Interfaces | | services, methods, errors, data shapes | one code widget per module, TypeScript | I | `data-title="letter · Letter · I1–I2"`: `takeOver(id: LetterId): Effect<Letter, LetterStatusConflict>` |
| Data | | stored changes, migration, deletion | code widget + ≤5 lines | C | `C1 letter: author → the taker · existing letters: none` |
| Open | | every open question with an owner | table: ID · Question · Owner · Kind (select: behaviour:blue, technical:dark_blue) · State (select: open:orange, answered:green) · Answer · Blocks | Q | `Q4 · May a resident take over a letter from another department? · Anna Roth · behaviour · open · · S1` |
| Decided | | human decisions; agent rows; Rejected rows | table: ID · Decision · Who · Date (ISO) · Quote · Replaces | D | `D7 · A taken-over letter keeps its case number · Anna Roth · 2026-12-15 · · ` |

- Open is **clear** when no row has State `open`, or every open row's Blocks is cut to Out of scope by the spec owner (Decided row). Answered → State `answered`, Answer = its `D` ID; rows stay
- Decided rows never change meaning: a reversal is a new row with `Replaces: D3`; readers skip replaced rows
- `Who`/`Owner` stay text: person cells refuse anyone outside the Miro workspace (spec)
- Select colours never reuse the mark colours (yellow, violet, red)

## Mechanics

Tools: `mcp__miro__*` (also `mcp__claude_ai_Miro__*`). `miro_url` = the board URL. `?moveToWidget` does **not** scope a read or search (verified); scope with `widget_ids` (read) or `scope_*` / `target_id` (search).

### Grammar

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"`; `canvas_load_format_skill(format_name="tables")` before any table; `canvas_load_format_skill(format_name="diagramming", notation="free_form", renderer="native")` before any map (verified)
- Each lands in a file; save them in the log folder and reuse; extract with python only: FRAME, SHAPE, STICKY, TEXT, CODE, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit, escaping; tables: Cells, Editing, Read-back
- Done: those sections read once per session

### Writes and reads

- One agent per phase-end write, in the background, one batched `canvas_update_from_svg` where it fits (verified: 9 frames + rows in 5 tables, ~25k chars, one call); the brief names the frames it may touch, the log folder, and "append new mechanics to miro-notes.md"
- Every write: check `success`, `failed_items`, `skipped` (any entry = failure); `success: true` alone proves nothing
- Full read only at resume, readiness check, miro-tickets step 2: text extracted with python, maps through mapparse, code verbatim; never raw SVG in the main context. A read too large comes back as a file `{success, message, svg}`; an inline one: write it to a file before mapparse
- Ids go to board-ids.json after each write; never invent or remember a `data-miro-id`

### Create

1. `board_create(name, description)` → `{miro_url, name}` (verified); confirm with the user first; refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<g id transform="translate(x,y)" data-frame="<title>">` per frame, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; coordinates frame-relative (verified, 65 items in one call)
3. From `result_svg` record each frame's and table's `data-miro-id`; frame link = board URL + `?moveToWidget=<id>`; add it to the Header Index
4. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout (verified)

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame, its children and its open comment threads (`<comment data-target data-author data-created>`), never its tables; several ids per call (verified)
- "N connectors left out" counts connectors of other containers on the Miro board too; ignore it when mapparse counts match (verified)
- No ids → `canvas_search(result_mode="areas", patterns=[frame titles])`, keep `type: frame` with the exact title; `result_mode="matches"` finds table cells, connector labels, code (inside `<…>` only with `re:<name>`); table bounds come back 1×1: never place by search bounds (verified)
- Rendered heights differ between `result_svg` and a later read (283 → 346, 220 → 216): size frames from a read, 64 spare (verified)

### Update

- Frame content: the frame's `<g data-miro-id transform data-frame>` with its background rect, holding only what changes; changed element with its `data-miro-id`, omitted attributes keep their value; add = no `data-miro-id`; a bare `<g data-miro-id>` is skipped (verified)
- Shapes: send `x`, `y`, `width`, `height` together; only `y` or only `height` is ignored with `success: true` (verified). Stroke width ≥2; `1` fails the whole call (verified)
- Moving a child needs its frame in the document; a textArea moves to another frame by restating it inside that frame's `<g>`; a diagram container cannot change frame, only move inside it (verified)
- Delete, after the user confirmed the items: widget stub `data-deleted="true"` (verified); row `<tr data-record-id data-deleted="true"/>` (spec)

### Text

- textArea: no `<edit>` (refused); resend the whole body copied from a read with its markup; a stub with `data-miro-id` + new body keeps font, size, position; with `x`/`y` only it moves and keeps its body; replacing in place beats delete + add (verified)
- Escape `&`, `<`, `>`, `=>` as `=&gt;`; one raw `&` fails the call (spec). A literal `<x>` in a textArea needs `&amp;lt;x&amp;gt;`: `&lt;x&gt;` is stripped as a tag (verified)
- `"` passes raw; an apostrophe in a connector label is stored double-escaped (`evk&amp;#39;s`): keep apostrophes out of connector labels (verified)
- `<text>` reads back as a textArea; a body wholly in `<b>` reads back plain with `font-weight="bold"`; plain URLs come back wrapped in `<a href>` (verified)
- Noto Sans heights: 67 bold one line 96; 28 one line 40; 18 ~25.5 per line (verified)
- Emoji render in shapes and stencil titles; an untitled stencil shows "Generic group": title it, or `&#8203;` (verified)

### Tables

- Never frame children, even placed inside one; read, update and move by the table's own id; moving a frame moves its tables by id in the same update (`<foreignObject data-type="table" data-miro-id x y/>`) (verified)
- Width ≈ 225 per column + 184 (4 → 1084, 6 → 1534, 7 → 1759, 8 → 1984); height ≈ 180 + 51 per row, more for wrapped cells (verified); size attributes ignored, `data-scale` only (spec)
- Row add or update: restate only `<th data-field-id>` of the columns sent + `<tr>` (new: no id; change: `data-record-id`); empty `<td></td>` accepted; a select cell equals an option label exactly (verified)
- Select options are create-only and read back as hex: green `#79e49b`, orange `#ffbd83`, dark_gray `#595959`, blue `#a0c4fb`, dark_blue `#305bab` (verified)
- Link cells only in `<th data-type="link">` columns, `[label](url)` (spec)

### Maps and connectors

- Connector ends: widgets in the same document or read-back `m<id>`s, never frames. A **new** connector to an existing node needs that node as a stub in the document (`<rect id data-miro-id data-content/>` inside the container's `<g data-miro-id data-diagram>`); a bare `m<id>` end is skipped as "endpoint unresolved" with `success: true` (verified)
- Restating an existing connector with one `m<id>` end and one new end re-points it; start = end is refused (verified)
- `containers-generic` stencils nest (4 levels); resize with `<rect data-type="container" x="0" y="0" width height/>` inside the stencil's `<g data-miro-id data-type="stencil" data-element transform>`; new shapes inside: plain `<rect>` in that stub; a nested shape: frame `<g>` > diagram `<g>` > stencil `<g>` > `<rect data-miro-id x y width height>` (verified)

### Code and links

- Code widget: `<rect data-type="custom-widget" data-widget-type="code" data-language="typescript" data-title="<module> · <Service> · I3–I7">…</rect>`; generics escaped (`Effect&lt;Letter, …&gt;`); `<edit><old>…</old><new>…</new></edit>` works here; `result_svg` omits the body, a read returns it; a body edit leaves `data-title`: update the I range there too (verified)
- Frame link in textAreas: `<a href="https://miro.com/app/board/<boardId>/?moveToWidget=<id>">Interfaces</a>` (verified); `#412` stays dead text (spec)

### Comments

- `comment_list_comments(miro_url, resolved=false, limit≤50, offset)` → author (display name + user id), replies, position `canvas` (x, y) or `attached` (item id); `miro_url?moveToWidget=<id>` lists one item's threads (verified)
- `comment_reply(miro_url, comment_id, content)`; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete (verified)
