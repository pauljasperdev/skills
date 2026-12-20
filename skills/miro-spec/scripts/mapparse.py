"""Print the diagrams in a Miro canvas result as nodes and edges; exit 1 on a broken diagram.

Usage: python3 -I mapparse.py <result.json | result.svg> [--expect NAME=NODES/EDGES ...]
                              [--max-nodes N] [--max-edges N] [--png DIR]

Input: a canvas_read_as_svg result ({"svg"}), a write result ({"result_svg", "skipped"}) or bare SVG.
Scope: every <g data-diagram>; a frame without one counts as one diagram if it holds connectors.
Notation (BOARD.md, Diagrams), text only, colour ignored:
  node  "name"  or  "name<br>new|changed|removed"      (no line 2 = unchanged)
  edge  "verb[ · new|changed|removed]"
Fails on: skipped or failed write items, a connector end not in the input, an unlabelled
connector, an unknown label part, a "(new)"-style status, a duplicate node name, a count
differing from --expect (NAME: case-insensitive substring of the diagram's or frame's title),
more nodes or edges than --max-nodes (default 12) / --max-edges (default 15); 0 turns a limit off.
--png DIR: one PNG per diagram (boxes at their positions, straight arrows with labels) via
rsvg-convert, to look at the layout; without rsvg-convert the SVG is kept instead.
Mermaid widgets (data-type="diagram") are printed as source, unchecked."""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

STATUS = {'existing', 'unchanged', 'changed', 'new', 'removed'}
IDS = re.compile(r'([MIC]\d+[\s,–-]*)+')
SHAPES = {'rect', 'circle', 'ellipse', 'polygon', 'path'}
SKIP = {'frame', 'container', 'custom-widget', 'sticky', 'divider'}


def tag(el):
    return el.tag.split('}')[-1]


def lines_of(s):
    out = []
    for part in re.split(r'<br\s*/?>', s or ''):
        t = html.unescape(re.sub(r'<[^>]+>', '', part)).strip()
        if t:
            out.append(t)
    return out


def translate(t):
    m = re.search(r'translate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+))?', t or '')
    return (float(m.group(1)), float(m.group(2) or 0)) if m else (0.0, 0.0)


def rect_box(el, ox, oy):
    return (ox + float(el.get('x', 0)), oy + float(el.get('y', 0)),
            float(el.get('width', 0)), float(el.get('height', 0)))


def side_point(box, side, toward):
    x, y, w, h = box
    pts = {'left': (x, y + h / 2), 'right': (x + w, y + h / 2), 'top': (x + w / 2, y), 'bottom': (x + w / 2, y + h)}
    if side in pts:
        return pts[side]
    return min(pts.values(), key=lambda p: (p[0] - toward[0]) ** 2 + (p[1] - toward[1]) ** 2)


def center(box):
    return box[0] + box[2] / 2, box[1] + box[3] / 2


def render(m, folder):
    esc = html.escape
    boxes = [n['box'] for n in m['nodes']] + [gr['box'] for gr in m['groups']]
    if not boxes:
        return None
    x0 = min(b[0] for b in boxes) - 60
    y0 = min(b[1] for b in boxes) - 60
    x1 = max(b[0] + b[2] for b in boxes) + 60
    y1 = max(b[1] + b[3] for b in boxes) + 60
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}" '
           f'width="{x1 - x0}" height="{y1 - y0}" font-family="Helvetica, Arial, sans-serif">',
           f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#ffffff"/>',
           '<defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" '
           'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1a1a1a"/></marker></defs>']
    for gr in m['groups']:
        x, y, w, h = gr['box']
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#757575" stroke-width="2"/>'
                   f'<text x="{x + 16}" y="{y + 32}" font-size="22" font-weight="bold">{esc(gr["label"])}</text>')
    for n in m['nodes']:
        x, y, w, h = n['box']
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{n["fill"]}" '
                   f'stroke="{n["stroke"]}" stroke-width="2"/>')
        top = y + h / 2 - (len(n['lines']) - 1) * 13
        for i, line in enumerate(n['lines']):
            out.append(f'<text x="{x + w / 2}" y="{top + i * 26 + 7}" font-size="20" text-anchor="middle">{esc(line)}</text>')
    for e in m['edges']:
        a, b = e['ends']
        if not a or not b:
            continue
        p = side_point(a['box'], e['sides'][0], center(b['box']))
        q = side_point(b['box'], e['sides'][1], center(a['box']))
        out.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#1a1a1a" stroke-width="2" '
                   f'marker-end="url(#a)"/>')
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        out.append(f'<text x="{mx}" y="{my - 6}" font-size="16" text-anchor="middle" fill="#1a1a1a" '
                   f'stroke="#ffffff" stroke-width="4" paint-order="stroke">{esc(e["label"])}</text>')
    out.append('</svg>')
    os.makedirs(folder, exist_ok=True)
    base = os.path.join(folder, re.sub(r'[^\w.-]+', '_', m['where']).strip('_') or 'diagram')
    open(base + '.svg', 'w', encoding='utf-8').write('\n'.join(out))
    if shutil.which('rsvg-convert'):
        subprocess.run(['rsvg-convert', '-o', base + '.png', base + '.svg'], check=True)
        os.remove(base + '.svg')
        return base + '.png'
    return base + '.svg'


def split_marks(parts, where, errors):
    status, ids = None, []
    for p in parts:
        if p in STATUS and status is None:
            status = p
        elif IDS.fullmatch(p):
            ids.append(p.strip(' ,'))
        else:
            errors.append(f'{where}: unknown label part "{p}"')
    return status or 'unchanged', ', '.join(ids)


def load(path):
    raw = open(path, encoding='utf-8').read()
    try:
        d = json.loads(raw)
    except ValueError:
        return raw, []
    errors = [f'write {k}: {json.dumps(d[k], ensure_ascii=False)}' for k in ('skipped', 'failed_items') if d.get(k)]
    return d.get('svg') or d.get('result_svg') or '', errors


def parse(svg, errors):
    root = ET.fromstring(svg)
    parent = {c: p for p in root.iter() for c in p}
    by_id = {el.get('id'): el for el in root.iter() if el.get('id')}

    def frame_of(el):
        while el in parent:
            el = parent[el]
            if el.get('data-frame') is not None:
                return el.get('data-frame')
        return ''

    gs = [g for g in root.iter() if tag(g) == 'g']
    scopes = [g for g in gs if g.get('data-diagram') is not None]
    scopes += [g for g in gs if g.get('data-frame') is not None
               and not any(s.get('data-diagram') is not None for s in g.iter() if tag(s) == 'g')
               and any(tag(e) == 'line' and e.get('data-start') for e in g.iter())]
    out = []
    for g in scopes:
        name = g.get('data-diagram') or g.get('data-frame')
        where = f'{frame_of(g)} › {name}'.strip(' ›')
        nodes, anchors, groups = {}, {}, []

        def walk(el, group, ox, oy):
            for ch in el:
                t = tag(ch)
                if t == 'g':
                    dx, dy = translate(ch.get('transform'))
                    sub = group
                    if ch.get('data-type') == 'stencil':
                        sub = ' '.join(lines_of(ch.get('data-content')))
                        box = next((r for r in ch if tag(r) == 'rect' and r.get('data-type') == 'container'), None)
                        if box is not None:
                            groups.append({'label': sub, 'box': rect_box(box, ox + dx, oy + dy)})
                    walk(ch, sub, ox + dx, oy + dy)
                elif t in SHAPES and ch.get('data-type') not in SKIP:
                    ls = lines_of(ch.get('data-content'))
                    if not ls:  # sequence anchor: belongs to the nearest participant
                        anchors[ch.get('id')] = float(ch.get('x', 0)) + float(ch.get('width', 0)) / 2
                        continue
                    status, ids = split_marks([p.strip() for p in ' · '.join(ls[1:]).split(' · ') if p.strip()],
                                              f'{where}: node "{ls[0]}"', errors)
                    if re.search(r'\((new|changed|removed)\)$', ls[0]):
                        errors.append(f'{where}: node "{ls[0]}": status goes on line 2, after <br>')
                    nodes[ch.get('id')] = {'label': ls[0], 'status': status, 'ids': ids, 'group': group,
                                           'cx': float(ch.get('x', 0)) + float(ch.get('width', 0)) / 2,
                                           'lines': ls, 'box': rect_box(ch, ox, oy),
                                           'fill': ch.get('fill') or '#ffffff', 'stroke': ch.get('stroke') or '#757575'}
        walk(g, None, 0.0, 0.0)
        names = [n['label'] for n in nodes.values()]
        for dup in sorted({n for n in names if names.count(n) > 1}):
            errors.append(f'{where}: duplicate node name "{dup}"')
        for aid, cx in anchors.items():
            owner = min(nodes.values(), key=lambda n: abs(n['cx'] - cx), default=None)
            anchors[aid] = owner['label'] if owner else aid

        def end_label(ref):
            if ref in nodes:
                return nodes[ref]['label']
            if ref in anchors:
                return anchors[ref]
            if ref in by_id:
                return (lines_of(by_id[ref].get('data-content')) or [ref])[0]
            return None

        edges = []
        for el in g.iter():
            if tag(el) != 'line' or not el.get('data-start'):
                continue
            lab = ' '.join(lines_of(el.get('data-content')))
            a, b = end_label(el.get('data-start')), end_label(el.get('data-end'))
            if a is None or b is None:
                errors.append(f'{where}: connector {el.get("id")} "{lab}": end '
                              f'{el.get("data-start") if a is None else el.get("data-end")} not in this input')
            if not lab:
                errors.append(f'{where}: connector {el.get("id")} {a} -> {b} has no label')
            what = ''
            if lab.startswith('moves:'):
                kind, status, ids, what = 'moves', 'moves', '', lab.split(':', 1)[1].strip()
            else:
                parts = [p.strip() for p in lab.split(' · ')]
                kind = parts[0]
                status, ids = split_marks(parts[1:], f'{where}: edge "{lab}"', errors)
            edges.append({'from': a, 'to': b, 'kind': kind, 'status': status, 'ids': ids, 'what': what,
                          'label': lab, 'ends': (nodes.get(el.get('data-start')), nodes.get(el.get('data-end'))),
                          'sides': (el.get('data-start-side'), el.get('data-end-side'))})
        out.append({'name': name, 'frame': frame_of(g), 'where': where, 'id': g.get('data-miro-id'),
                    'nodes': list(nodes.values()), 'edges': edges, 'groups': groups})
    mermaid = [(el.get('data-title') or '', frame_of(el), (el.text or '').strip())
               for el in root.iter() if tag(el) == 'foreignObject' and el.get('data-type') == 'diagram']
    return out, mermaid


def main(argv):
    if not argv or argv[0].startswith('-'):
        sys.exit(__doc__)
    path, expect, limits, png = argv[0], [], {'--max-nodes': 12, '--max-edges': 15}, None
    rest = argv[1:]
    while rest:
        if rest[0] == '--expect' and len(rest) > 1 and re.fullmatch(r'.+=\d+/\d+', rest[1]):
            name, counts = rest[1].rsplit('=', 1)
            expect.append((name, *map(int, counts.split('/'))))
            rest = rest[2:]
        elif rest[0] in limits and len(rest) > 1 and rest[1].isdigit():
            limits[rest[0]] = int(rest[1])
            rest = rest[2:]
        elif rest[0] == '--png' and len(rest) > 1:
            png = rest[1]
            rest = rest[2:]
        else:
            sys.exit(f'bad argument: {rest[0]}\n\n{__doc__}')
    svg, errors = load(path)
    try:
        maps, mermaid = parse(svg, errors)
    except ET.ParseError as e:
        sys.exit(f'not parseable SVG: {e}')
    for m in maps:
        print(f"## {m['where']} ({m['id']}): {len(m['nodes'])} nodes, {len(m['edges'])} edges")
        for n in m['nodes']:
            extra = f"  {n['ids']}" if n['ids'] else ''
            extra += f"  [in {n['group']}]" if n['group'] else ''
            print(f"  node  {n['label']:<24} {n['status']}{extra}")
        for e in m['edges']:
            extra = f"  {e['ids']}" if e['ids'] else ''
            extra += f"  what={e['what']}" if e['what'] else ''
            print(f"  edge  {e['from']} -> {e['to']}  {e['kind']}  {e['status']}{extra}")
        if limits['--max-nodes'] and len(m['nodes']) > limits['--max-nodes']:
            errors.append(f"{m['where']}: {len(m['nodes'])} nodes, max {limits['--max-nodes']}: group unchanged ones")
        if limits['--max-edges'] and len(m['edges']) > limits['--max-edges']:
            errors.append(f"{m['where']}: {len(m['edges'])} edges, max {limits['--max-edges']}: split the diagram")
        if png:
            made = render(m, png)
            if made:
                print(f'  picture  {made}')
    for title, frame, src in mermaid:
        print(f'## {frame} › {title} (mermaid)\n{src}')
    for name, n, e in expect:
        hits = [m for m in maps if name.lower() in m['name'].lower() or name.lower() in m['frame'].lower()]
        if not hits:
            errors.append(f'--expect {name}: no diagram matches')
        for m in hits:
            if (len(m['nodes']), len(m['edges'])) != (n, e):
                errors.append(f"{m['where']}: {len(m['nodes'])} nodes / {len(m['edges'])} edges, expected {n}/{e}")
    if not maps and not mermaid:
        print('no diagram in this input')
    for err in errors:
        print(f'ERROR {err}', file=sys.stderr)
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
