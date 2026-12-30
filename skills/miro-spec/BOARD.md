# Board

The contract miro-spec and miro-tickets both follow: one Miro board per spec, holding only what the spec owner approved in chat; frames, diagrams, and the Miro MCP mechanics.

Mechanics carry a source. **verified**: seen working in a real call. **spec**: stated by Miro's composer guidance or docs, never exercised; on first use check the read-back.

## Layout

- Header at (0, 0), 6880 wide. Below it one row, y = header bottom + 320, from x 0, gap 160, left to right: Scope · Behaviour · Architecture · Services · Data · Interfaces · Terms
- A frame exists once its first approved item is written; a frame grows wider → move every frame to its right by the same amount, their tables by id, in one update
- Size: the content's rendered bounds from a read + 64 on every side, ≥1600 wide; a frame holding a table: the table's width + 128
- Frame title = the name in Frames exactly; agents find frames by title
- Done: every frame contains its children's `data-rendered-bounds` with 64 to spare; no overlaps

## Readability

- Every frame: one headline (67 bold) stating its point as a claim ("The chat only reads"), shown in chat with the frame's first item; then the approved picture, cards or table; then ≤5 short items (28)
- The why sits in a Why column (tables) or a line under the picture
- Ink `#1a1a1a`; no grey body text, no instruction lines, no legend: a label sits on the element it names, colour only repeats the text
- Table cells: one short phrase each
- On the canvas never: sources, decision records (who, date, quote), open questions, house rules
- Images and mockups get a textArea twin beside them saying the same in words, every visible text verbatim (`image_get_data` failed 4 of 4, verified); diagrams and code read back exactly, no twin
- **Before the link**: read each changed frame back as a stranger: the headline says what it is; it explains itself without another frame; nothing overflows or overlaps; diagrams pass mapparse and you looked at their PNG

## Frames

Example: a coder asks a chat about one patient's documents (roles, never real people).

| Frame | Holds | Widget | Example |
|---|---|---|---|
| Header | title, goal (the "notice is different" sentence), board status (`Drafting` · `Ready for tickets <date> @ <commit>` · `Ticketed`), repo, spec owner, people, log path, Issues link (the overview issue, set by `/miro-tickets`), Index of frame links | 90 bold title; textAreas | `Board status: Drafting · Repo: acme/app · Spec owner: Paul · Log: ~/.miro-spec/uXjV…/` |
| Scope | problem in the requester's words; where we are → where we go; In and Out cards, each with why; Must keep working; at the final check: how we see it working, how we roll back | headline + cards + ≤5 lines | `Out: a view of what users ask · why: we query the database` |
| Behaviour | per story its rules, per rule one example and one failure; per screen its 5 states | table: ID · Story · Rule · Example · If … then … · Why; per screen 5 shape groups + twin | `E3 · coder asks · answers cite sources · "which drugs?" → list with document and page · if no document matches, then "nothing found in this patient's documents" · coders check before coding` |
| Architecture | the picked diagram, today → target; why, why not the others | one diagram + ≤5 lines | `web → chat: streams answer · new` |
| Services | the approved picture of the new and changed code services; their ts shapes | the picture drawn as in chat (native shapes, or the rendered image when shapes can't carry it) + one code widget, TypeScript | `data-title="services"`: `class Chat extends Context.Service<Chat, { startTurn: … }>()("@app/chat/Chat") {}` |
| Data | per table change: kind, readers today, steps | table: Table · Change · Kind (select: adds-only:green, breaking:orange) · Read by · Steps · Why | `chat_message · new table · adds-only · nobody · 1 migration · questions must be analysable` |
| Interfaces | the shared contract, then one widget per service: usage, signature, structs, errors | code widgets, TypeScript, ≤~40 lines each | `data-title="chat"`: `ask(input: AskInput): Effect<TurnId, PatientNotVisible>` |
| Terms | words this spec adds or sharpens | table: UI word · Code name · Meaning · Avoid | `Chat · ChatThread · one user's conversation about one patient · conversation` |

- `E` IDs are the only IDs on the board, on Behaviour rows: never reused or renumbered; tickets and the final check cite them
- Services, tables and diagram nodes go by their Terms code name

## Diagrams

- **In chat**: ASCII in a code block (or rendered HTML), ≤10 boxes, a verb on every arrow
- **On the Miro board**: the approved chat diagram node for node, edge for edge; native shapes and connectors in one `<g data-diagram>`, never an image; ≤12 nodes, ≤15 edges; a column grid, one column per layer (callers left, stores right), explicit x/y; unchanged services may be grouped into one node, a changed one never
- Node: the code name, one line; line 2 `new`, `changed` or `removed` (`chat<br>new`); no line 2 = unchanged; anything else on line 2 (`new · webAccess: Open`, `changed (in review)`) makes mapparse exit 1 "unknown label part" (verified)
- Arrow: from the one who acts to the one acted on; label a verb, then ` · new|changed|removed` (`streams answer · new`); keep `+` and apostrophes out of labels (stored double-escaped, verified)
- Colour repeats the text, fill/stroke: unchanged `#DDDDD8`/`#A8A8A0`, changed `#FFE86D`/`#CBB333`, new `#B3E65F`/`#84AC43`; removed arrow `#A8A8A0` dashed `5,5`
- Infra: each environment or account a `containers-generic` stencil titled with its name, its processes and stores inside; a repeat is its own node, never a self-loop
- Same name for one thing in every diagram, frame and Terms
- A pinned side attaches at its midpoint: a node with >4 edges needs shared sides (verified)
- **Read-back** after every diagram write: the read into a file, then `python3 -I <miro-spec skill folder>/scripts/mapparse.py <file> --expect 'Architecture=<nodes>/<edges>' --png <log folder>/png` (the approved diagram's counts; defaults `--max-nodes 12 --max-edges 15`; `--png` needs `rsvg-convert`). Exit 1 → fix and resend: Miro skips an unresolved connector yet returns `success: true` (verified). Then open each PNG and look: crowding, crossings, unreadable labels → re-layout before the link

## Others' input

- After every write, the board's text per frame (python over the read) → snapshot.json; at the next session's start, compare a fresh read with it and list `comment_list_comments`; what changed and isn't yours goes to chat (who, frame, what), the spec owner keeps (D row) or undoes it
- Miro stamps (`created_by`, comment authors) name the connected account by display name only (verified)
- A comment answered → reply where it went (`→ Scope`), resolve it
- Several sessions at once: re-read a table right before writing

## Privacy

- Roles and placeholder data only on the board; screenshots only from a dev stage with mock data
- A real patient name or record on the board → remove it at once, tell the spec owner

## Mechanics

Tools: `mcp__miro__*` (also `mcp__claude_ai_Miro__*`). `miro_url` = the board URL. `?moveToWidget` does **not** scope a read or search (verified); scope with `widget_ids` (read) or `scope_*` / `target_id` (search).

### Grammar

- `canvas_get_canvas_composer_skill(miro_url, step="design")`, then `step="dsl"`; `canvas_load_format_skill(format_name="tables")` before any table; `canvas_load_format_skill(format_name="diagramming", notation="free_form", renderer="native")` before any diagram (verified)
- Each lands in a file; save them in the log folder and reuse; extract sections with python: FRAME, SHAPE, TEXT, CODE, TABLE, CONNECTOR, DIAGRAM_CONTAINER, edit, escaping; tables: Cells, Editing, Read-back

### Writes

- One background write agent at a time; oks arriving meanwhile wait for the next batch. Brief: the exact block shown in chat (diagram, table, ts, cards) with its D rows, translated 1:1, nothing added; the frames it may touch, board-ids.json, the log folder. It returns what landed per item; you set each D row's Board cell
- Every write: check `success`, `failed_items`, `skipped` (any entry = failure); `success: true` alone proves nothing
- Deleting, creating and shrinking a frame: three separate calls in that order; a shrink in the call that creates its children fails "child outside bounds"; a shrink can also be ignored silently: check the read (verified)
- Ids go to board-ids.json after each write; never invent or remember a `data-miro-id`
- A server restart can cut a call: before re-creating, `canvas_search` the frame title and a unique text to see what landed (verified)

### Read

- `canvas_read_as_svg(miro_url, widget_ids=[…])`: a frame id returns the frame, its children and its open comment threads (`<comment data-target data-author data-created>`), never its tables; several ids per call (verified)
- Text extracted with python, diagrams through mapparse, code verbatim; never raw SVG in the main context
- A large read (from ~58 KB) comes back as a file `{success, message, svg}`; a smaller one inline: write it to a file yourself before mapparse (verified)
- "N connectors left out" counts other containers' connectors; ignore it when mapparse counts match (verified)
- No ids → `canvas_search(result_mode="areas", patterns=[frame titles])`, keep `type: frame` with the exact title (titles may repeat without warning: two hits → pick by board-ids.json); `result_mode="matches"` finds table cells, connector labels, code (inside `<…>` only with `re:<name>`); table bounds come back 1×1: never place by search bounds (verified)
- `result_svg` and a later read can disagree on rendered heights (a headline 96 vs 188), and `result_svg` echoes a nonsense diagram container transform after a move or resize: trust the read, size frames from it (verified)
- A scoped read (all four `scope_*`, no `widget_ids`) of an empty area returns `item_count: 0`: check a frame's grow area is free before growing it (verified)

### Create

1. `board_create(name, description)` → `{miro_url, name}` (verified); refused → ask for an empty board's link
2. `canvas_create_from_svg(miro_url, svg)`: one `<g id transform="translate(x,y)" data-frame="<title>">` per frame, first child `<rect data-type="frame" x="0" y="0" width height fill="#ffffff" data-title="<title>">`; coordinates frame-relative (verified, 208 items in one call)
3. From `result_svg` record each frame's and table's `data-miro-id`; frame link = board URL + `?moveToWidget=<id>`; add it to the Header Index (`<a href>` links read back intact, verified)
4. "Measured dimensions differ" → check `data-rendered-bounds`, re-layout; unchanged bounds (one-column table) → harmless (verified)

### Update

- Frame content: the frame's `<g data-miro-id transform data-frame>` with its background rect, holding only what changes; a child update without its frame `<g>` and rect fails; changed element with its `data-miro-id`, omitted attributes keep their value; add = no `data-miro-id`; a bare `<g data-miro-id>` is skipped (verified)
- Frame resize or move: `<g data-miro-id transform data-frame><rect data-type="frame" x="0" y="0" width height/></g>`; a move carries all children, connectors stay attached (verified)
- Shapes: send `x`, `y`, `width`, `height` together; only `y` or only `height` is ignored with `success: true`; a stub with only those keeps fill, rx and content. Stroke width ≥2; `1` fails the whole call (verified)
- A textArea moves to another frame by restating it inside that frame's `<g>`; a diagram container cannot change frame, only move inside it; resize it with `<g data-miro-id data-diagram data-width data-height transform/>` inside its frame (verified)
- Delete, after the spec owner's ok: widget stub `data-deleted="true"` with its type marker (`<textArea>`, `<rect data-type="sticky">`, `<g data-type="stencil" data-element>`, `<g data-diagram>`, `<line>`, `<foreignObject data-type="table">`; circles as `<rect>`) (verified); row `<tr data-record-id data-deleted="true"/>` (verified)
- Deleting a frame keeps its children, and a parent and its child in one call are refused ("Visible widget … in a hidden parent"): connectors first, then one call per level from the deepest up, frames last (verified)
- One update can grow a diagram and its stencils, move nodes, add nodes and re-point a connector to a node created in the same call (verified)

### Text

- textArea: no `<edit>` (refused); a stub with `data-miro-id` + new body replaces the body, keeps font, size, position; a stub with `x`/`y` and an empty body moves it and keeps its body (verified)
- Escape `&`, `<`, `>`, `=>` as `=&gt;`; one raw `&` fails the call (spec); plain `"` and `'` pass as is in textAreas, cells and code (verified). A literal `<x>` in a textArea needs `&amp;lt;x&amp;gt;`: `&lt;x&gt;` is stripped as a tag (verified)
- `<text>` reads back as a textArea, its y is the baseline (90 px at y 154 spans 63–192); a body wholly in `<b>` reads back plain with `font-weight="bold"`; plain URLs in textAreas and shape labels come back wrapped in `<a href>` (verified)
- Noto Sans: 67 bold one line 96 tall, ~42 chars per 1632 width (37 in 1472, 47 in 2368); 28 one line 40, ~95 chars per 1472; 18 ~25.5 px per line (verified)
- Region title on a shape: `data-content="&lt;b&gt;Label&lt;/b&gt; · text"` with `data-text-align="left"`, `data-text-align-vertical="top"`; inner shapes 40 below its top (verified)
- Emoji render in shapes and stencil titles; an untitled stencil shows "Generic group": title it, or `&#8203;` (verified)
- `<foreignObject data-type="doc" data-scale="1.5">` with a markdown body works inside a frame `<g>`, reads back verbatim, takes `<edit>`; `<foreignObject data-type="textArea">` is refused (verified)

### Tables

- Never frame children, even placed inside one; read, update and move by the table's own id; moving a frame moves its tables by id in the same update (`<foreignObject data-type="table" data-miro-id x y/>`); create them outside every frame `<g>` at absolute x/y (verified)
- Width ≈ 225 per column + 184 (4 → 1084, 6 → 1534); height ≈ 180 + 56 per row, more for wrapped cells; size attributes ignored, `data-scale` only (verified)
- `data-scale` applies at create or on a body-less `<foreignObject data-type="table" data-miro-id data-scale/>`; 1.75 matches 28 px text. Scaled bounds are unstable: `result_svg` and reads flip between formula and 1493×scale width and lag a row in height; lay out from the larger, +98 per row at 1.75; longer cells leave the bounds unchanged (verified)
- Row add or update: restate only the `<th data-field-id>` of the columns sent + `<tr>` (new: no id; change: `data-record-id`); empty `<td></td>` accepted; a select cell equals an option label exactly; rows count as one table update ("0 created, 1 updated") (verified)
- Select options are create-only and read back as hex (green `#79e49b`, orange `#ffbd83`); a restated select `<th>` must carry its read-back `data-options`, else every select cell is refused (verified)
- Dates ISO: `2026-12-19` reads back `2026-12-19T00:00:00+00:00` (verified)
- One table write per call, nothing else in it: a call that added one row and also created a code widget in a frame left only the new row, 31 others gone (seen once, cause unknown). Keep a copy of all rows in the log folder and compare the row count in `result_svg` after every write; restored rows get new record ids (verified)
- Row delete `<tr data-record-id data-deleted="true"/>` works next to row changes in one call (verified)
- Delete a column: `<th data-field-id data-deleted="true">` with an empty tbody (verified)

### Diagrams and connectors

- Local ids are unique across the whole document: a reused id makes another diagram's connectors attach to these nodes and land in the wrong container, with `success: true`; colliding nodes come back without `data-miro-id`. After every write check each connector's ends sit in its own container (verified)
- Connector ends: widgets in the same document or read-back `m<id>`s, never frames. A new connector to an existing node needs that node as a stub (`<rect id="m<id>" data-miro-id data-content/>`) inside the container's `<g data-miro-id data-diagram>`; a bare `m<id>` end is skipped as "endpoint unresolved" with `success: true` (verified)
- Relabel: restate the connector in full with both node stubs; one `m<id>` end and one new end re-points it; start = end is refused (verified)
- A node changes through each ancestor stub: frame `<g>` > `<g data-miro-id data-diagram data-width data-height transform>` > stencil `<g>`s > `<rect data-miro-id x y width height>`; fill/stroke alone recolours and keeps text; connectors stay attached when nodes move or resize (verified)
- `containers-generic` stencils nest (4 levels); a new `<rect id>` inside a stencil's stub lands in it; resize with `<rect data-type="container" x="0" y="0" width height/>` inside the stencil's `<g data-miro-id data-type="stencil" data-element transform>` (verified)
- The read-back has no route geometry: routing is checked by layout only (verified)

### Code

- `<rect data-type="custom-widget" data-widget-type="code" data-language="typescript" data-title="<service>">…</rect>`; generics escaped (`Effect&lt;Turn, …&gt;`); `<edit><old>…</old><new>…</new></edit>` works; a stub with `data-miro-id` and a full body replaces it; several `<edit>`s per stub apply; `<new>` with a literal newline inserts a line, an `<old>` spanning one removes it; `data-title` changes in place (verified)
- An `<edit>` or full-body replacement can shrink the widget, even with height in the same stub: check each edited widget's height in the read, restore with an empty-body resize stub in a separate call (verified)
- Reads back `data-language="TypeScript"`, no `data-rendered-bounds`: size it yourself, 20 per line + 80 tall; a resize stub with an empty body keeps the body (verified)
- `result_svg` leaves out each body that landed exactly as sent; a read returns it (verified)

### Comments

- `comment_list_comments(miro_url, resolved=false, limit≤50, offset)` → author (display name + user id), replies, position `canvas` (x, y) or `attached` (item id); `miro_url?moveToWidget=<id>` lists one item's threads (verified)
- `comment_reply(miro_url, comment_id, content)`; `comment_resolve(miro_url, comment_id, resolved=true)`; no delete (verified)
