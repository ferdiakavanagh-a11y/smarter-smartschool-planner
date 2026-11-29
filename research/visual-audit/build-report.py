"""Assemble the local visual audit; no application or account mutations."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import os
import re
import json
from PySide6.QtGui import QImage

repo = Path.cwd()
out = repo / 'research/visual-audit'
references = repo / 'research/smartschool-ui/website'
chapters = [
    ('Shared shell, Tasks and setup', 'global-findings.md'),
    ('Planner, task details, results, reports and LVS', 'planner-results-lvs-findings.md'),
    ('Messages and composer', 'messages-findings.md'),
    ('Settings: Apple Design suggestions', 'settings/recommendations.md'),
]
coverage = {
    '01': ('Inbox', 'M01–M14', 'current-1x/messages-populated.png'),
    '02': ('Planner, early hours', 'P01–P24', 'current-1x/planner-populated.png'),
    '03': ('Planner, later hours', 'P01–P24; different scroll/data state', 'current-1x/planner-populated.png'),
    '04': ('Task detail', 'D01–D20; empty-reference versus populated fixture limitation', 'current-1x/task-details.png'),
    '05': ('Results and detail', 'R01–R30', 'current-1x/results-populated.png'),
    '06': ('Reports list', 'R01–R30', 'current-1x/reports.png'),
    '07': ('Global navigation chooser', 'G01–G10; bar navigation deliberately retained', ''),
    '08': ('LVS notes overview', 'L01–L29', 'current-1x/lvs-populated.png'),
    '09': ('LVS absences/charts', 'L01–L29', 'current-1x/lvs-absences.png'),
    '10': ('Expanded rich LVS note', 'L01–L29; exact illustrated/rich-content state unpaired', 'current-1x/lvs-populated.png'),
    '11': ('Home/news dashboard', 'No full counterpart: school links, campaign center and calendar columns', ''),
    '12': ('My documents', 'No document-tree page counterpart; offline cache is a different workflow', ''),
    '13': ('Forms', 'No counterpart; reference still shows a loading spinner, not a verified settled empty state', ''),
    '14': ('Forum', 'No counterpart: compact legacy category/topic table with gradient section bars', ''),
    '15': ('Intradesk', 'No counterpart: gray folder tree and recent-files empty-state workspace', ''),
    '16': ('News', 'No counterpart: folder tree plus framed article and illustrative content', ''),
    '17': ('Online sessions', 'No counterpart: sparse future-session heading and no-session message', ''),
    '18': ('Wiki overview', 'No counterpart: recently changed card and compact wiki links', ''),
    '19': ('Profile hub', 'A/S context only; no matching personal-data/privacy/account-service hub', ''),
    '20': ('Selected message', 'M01–M14, matched 1280 × 720', 'current-1280/message-selected.png'),
    '21': ('Courses chooser', 'G04; no course chooser; underlying reader provides secondary context only', ''),
    '22': ('Course planner timeline', 'No course-timeline counterpart; the global weekly timetable is a different page', ''),
    '23': ('Course documents', 'No counterpart: course rail, bordered folder rows and descriptions', ''),
    '24': ('Course links', 'No counterpart: course rail and compact globe-icon link rows', ''),
    '25': ('Course exercises/Bookwidgets', 'No counterpart: course rail and a compact exercise link row', ''),
    '26': ('Course upload zone', 'No counterpart: course rail, upload tree and separate upload canvas', ''),
    '27': ('Course wiki', 'No counterpart: course rail, add action and wiki list', ''),
    '28': ('Student card', 'T01–T04 compare upcoming-work subsection only; whole dashboard absent; washed-out capture not used for contrast', 'current-1x/todo-populated.png'),
    '29': ('Server notification settings', 'S/A context only: notification timetable, email/device controls differ from local app settings', 'current-1x/settings.png'),
    '30': ('Manual/help', 'No counterpart: illustrated search/help topic hub and left navigation', ''),
    '31': ('Course classmates', 'No counterpart: grouped tutor/teacher/student directory in framed panels', ''),
    '32': ('Results period menu', 'R01–R30, matched 1280 × 720', 'current-1280/results-period-filter.png'),
    '33': ('Attempted report opening', 'Reports list remains visible; no opened website report to compare', 'current-1x/reports.png'),
}

ledger = ['# Original website reference coverage', '',
          'All 35 saved originals are inventoried below. Paired core images were inspected directly. Supplemental pages were visually inspected in six labelled overview sheets; their full-size originals remain linked. No absent module was added to the app. A missing counterpart is not automatically a defect or an approved new feature.', '',
          '| Original | Size | Page/state and disposition | Current evidence |',
          '| --- | --- | --- | --- |']
originals = sorted(p for p in references.iterdir() if p.suffix.lower() in ('.png', '.jpg'))
assert len(originals) == 35
for path in originals:
    if path.name.startswith('19-composer'):
        page, disposition, current = 'Composer', 'C01–C15; actual native popup compared, browser chrome excluded', 'current-1x/composer.png'
    elif path.name.startswith('login'):
        page, disposition, current = 'Public login', 'A01–A06; native connection setup has a different purpose', 'setup/performance-light.png'
    else:
        page, disposition, current = coverage[path.name[:2]]
    im = QImage(str(path))
    assert not im.isNull()
    href = '../smartschool-ui/website/' + path.name
    current_cell = f'[{Path(current).name}]({current})' if current else 'No matching app page/state'
    ledger.append(f'| [{path.name}]({href}) | {im.width()} × {im.height()} | **{page}.** {disposition} | {current_cell} |')
(out / 'reference-coverage.md').write_text('\n'.join(ledger) + '\n', encoding='utf-8')

def local_link(value):
    value = value.strip('<>')
    if re.match(r'^/[A-Za-z]:/', value):
        value = value[1:]
    if re.match(r'^[A-Za-z]:[/\\]', value):
        return quote(os.path.relpath(Path(value), out).replace('\\', '/'), safe='/#')
    if value.startswith('research/') and (repo / value).exists():
        return quote(os.path.relpath(repo / value, out).replace('\\', '/'), safe='/#')
    return quote(value, safe='/:#?=&%')

def inline(value):
    stored = []
    def stash(html):
        stored.append(html)
        return '\x00' + str(len(stored) - 1) + '\x00'
    def code(match):
        raw = match[1]
        text = '<code>' + escape(raw) + '</code>'
        if raw.startswith('research/') and (repo / raw).is_file():
            text = '<a href="' + local_link(raw) + '">' + text + '</a>'
        return stash(text)
    value = re.sub(r'`([^`]+)`', code, value)
    value = re.sub(r'\[([^\]]+)\]\((<[^>]+>|[^)]+)\)', lambda m: stash('<a href="' + local_link(m[2]) + '">' + escape(m[1]) + '</a>'), value)
    value = escape(value)
    value = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', value)
    return re.sub(r'\x00(\d+)\x00', lambda m: stored[int(m[1])], value)

def render(markdown):
    lines = markdown.splitlines()
    result = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([v.strip() for v in lines[i].strip().strip('|').split('|')])
                i += 1
            result.append('<div class="table-scroll"><table>')
            for n, cells in enumerate(rows):
                if all(re.fullmatch(r'[-: ]+', cell) for cell in cells):
                    continue
                tag = 'th' if n == 0 else 'td'
                ident = cells[0] if re.fullmatch(r'[GTAMCPDRL]\d{2}', cells[0]) else ''
                result.append('<tr' + (' id="' + ident + '"' if ident else '') + '>' + ''.join('<' + tag + '>' + inline(cell) + '</' + tag + '>' for cell in cells) + '</tr>')
            result.append('</table></div>')
            continue
        match = re.match(r'^(#{1,6}) (.+)$', line)
        if match:
            level = min(6, len(match[1]) + 1)
            ident = re.match(r'(S\d{2})\b', match[2])
            result.append(f'<h{level}' + (' id="' + ident[1] + '"' if ident else '') + '>' + inline(match[2]) + f'</h{level}>')
        elif line.startswith('- '):
            result.append('<ul>')
            while i < len(lines) and lines[i].strip().startswith('- '):
                result.append('<li>' + inline(lines[i].strip()[2:]) + '</li>')
                i += 1
            result.append('</ul>')
            continue
        else:
            paragraph = [line]
            while i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith(('#', '|', '- ')):
                i += 1
                paragraph.append(lines[i].strip())
            result.append('<p>' + inline(' '.join(paragraph)) + '</p>')
        i += 1
    return '\n'.join(result)

overview = (out / 'overview.md').read_text(encoding='utf-8')
documents = [(title, (out / path).read_text(encoding='utf-8')) for title, path in chapters]
ids = []
for _, text in documents:
    ids.extend(re.findall(r'^\|\s*([GTAMCPDRL]\d{2})\s*\|', text, re.M))
    ids.extend(re.findall(r'^### (S\d{2})\b', text, re.M))
assert len(ids) == len(set(ids)) == 162
(out / 'audit.md').write_text(overview + '\n\n' + '\n\n'.join(text for _, text in documents) + '\n\n' + '\n'.join(ledger), encoding='utf-8')

pairs = [
    ('Inbox', '01-messages-desktop.jpg', 'current-1x/messages-populated.png', '1920 × 1080 on both sides'),
    ('Selected message', '20-message-reader-desktop.jpg', 'current-1280/message-selected.png', '1280 × 720 on both sides'),
    ('Composer', '19-composer-user-reference.png', 'current-1x/composer.png', 'Reference includes browser chrome; app is its actual separate window'),
    ('Planner', '02-planner-desktop.jpg', 'current-1x/planner-populated.png', '1920 × 1080; different dates/current-time/content are excluded'),
    ('Later planner reference', '03-planner-lessons-desktop.jpg', 'current-1x/planner-populated.png', 'Different scroll/content; compare event and assignment treatment'),
    ('Task detail', '04-task-detail-desktop.jpg', 'current-1x/task-details.png', 'Empty website task versus populated app task: composition only'),
    ('Results', '05-results-desktop.jpg', 'current-1x/results-populated.png', '1920 × 1080 on both sides'),
    ('Results period menu', '32-results-period-menu-desktop.jpg', 'current-1280/results-period-filter.png', '1280 × 720 on both sides'),
    ('Reports', '06-reports-desktop.jpg', 'current-1x/reports.png', 'Website opened report was never captured'),
    ('LVS notes', '08-lvs-desktop.jpg', 'current-1x/lvs-populated.png', '1920 × 1080; rich illustrated note body remains unpaired'),
    ('LVS absences', '09-lvs-absences-desktop.jpg', 'current-1x/lvs-absences.png', '1920 × 1080 on both sides'),
    ('Login versus native connection setup', 'login-desktop-2560x1440.png', 'setup/performance-light.png', 'Different purposes, not a claim that setup should copy a marketing page'),
]
gallery = []
for title, reference, current, note in pairs:
    figures = []
    for label, href in [('Website reference', '../smartschool-ui/website/' + reference), ('Current app', current)]:
        assert (out / href).is_file()
        figures.append('<figure><figcaption>' + label + '</figcaption><a href="' + local_link(href) + '"><img loading="lazy" src="' + local_link(href) + '" alt="' + escape(title + ': ' + label) + '"></a></figure>')
    gallery.append('<details class="pair"><summary>' + escape(title) + '</summary><p>' + escape(note) + '</p><div class="pair-grid">' + ''.join(figures) + '</div></details>')

html = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Smartschool — visual choices</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f5f5f4;color:#252729;font:16px/1.6 system-ui,Segoe UI,sans-serif}header{padding:44px max(24px,calc((100vw - 1500px)/2));background:#fff;border-bottom:1px solid #ddd}header p{max-width:950px;margin-bottom:0}h1{font-size:36px;line-height:1.15;letter-spacing:-.025em}h2{font-size:27px;margin-top:36px}h3{font-size:23px}h4{font-size:19px}h5{font-size:17px}main{max-width:1550px;margin:auto;padding:24px}a{color:#933a2b;text-underline-offset:3px}nav{display:flex;gap:20px;flex-wrap:wrap;margin-top:24px}.notice{background:#fff1eb;border:1px solid #edc6bc;border-radius:12px;padding:18px 22px}.swatches{display:flex;gap:20px;flex-wrap:wrap;margin:24px 0}.swatch{padding:20px 32px;border-radius:12px;color:#fff;min-width:240px}.chapter,.pair{background:white;border:1px solid #dededb;border-radius:12px;margin:16px 0;padding:20px}summary{font-weight:650;font-size:19px;cursor:pointer;padding:4px}details[open]>summary{padding-bottom:16px;border-bottom:1px solid #eee}.pair-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{min-width:0;margin:0}figcaption{font-weight:600;margin-bottom:10px}img{display:block;max-width:100%;height:auto;border:1px solid #ddd}.table-scroll{overflow-x:auto;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:14px 12px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top;min-width:130px}th{background:#f3f3f1;font-weight:650}td:first-child{min-width:62px;font-weight:600}tr:target{background:#fff0e8}code{font-size:.9em;overflow-wrap:anywhere}p,li{max-width:1150px}footer{padding:30px;color:#666}ul{padding-left:24px}@media(max-width:850px){.pair-grid{grid-template-columns:1fr}main{padding:12px}.chapter,.pair{padding:14px}h1{font-size:29px}}@media print{body{background:white}details{break-inside:auto}.pair-grid{grid-template-columns:1fr 1fr}nav{display:none}}
</style><header><h1>Smartschool: visual differences &amp; settings choices</h1><p>162 numbered observations. Original website references beside fresh native app captures. Only the redder accent palette is implemented.</p><nav><a href="#overview">Overview</a><a href="#comparisons">Screenshot pairs</a><a href="#findings">All findings</a><a href="#settings">Settings suggestions</a><a href="#coverage">35-reference ledger</a><a href="audit.md">Full Markdown document</a></nav></header><main>
'''
html += '<section id="overview"><div class="swatches"><div class="swatch" style="background:#A94F22">Previous bar<br><strong>#A94F22</strong></div><div class="swatch" style="background:#A94732">New bar<br><strong>#A94732</strong></div></div>' + render(overview) + '</section>'
html += '<section id="comparisons"><h2>Screenshot pairs</h2><p>Expand a page; click either image to inspect the original at full resolution. Insets, chrome and state limits are explained rather than silently cropped away.</p>' + ''.join(gallery) + '</section>'
html += '<section id="findings"><h2>All numbered findings</h2><p>Open an area and note the IDs you want. The document proposes choices; it does not authorize them.</p>'
for title, text in documents:
    ident = ' id="settings"' if title.startswith('Settings:') else ''
    html += '<details class="chapter"' + ident + '><summary>' + escape(title) + '</summary>' + render(text) + '</details>'
html += '</section><details class="chapter" id="coverage"><summary>Coverage of all 35 saved references</summary>' + render('\n'.join(ledger)) + '</details></main><footer>Local private research. Do not package the website screenshots, school branding or private content in the application. No proposed layout or settings change has been implemented.</footer></html>'
(out / 'audit.html').write_text(html, encoding='utf-8')
png_count = sum(len(list((out / path).glob('*.png'))) for path in ['current', 'current-1x', 'current-1280', 'setup', 'settings'])
assert png_count == 60, png_count
(out / 'report-verification.json').write_text(json.dumps(dict(reference_images=len(originals),unique_finding_ids=len(ids),current_native_images=png_count,screenshot_pairs=len(pairs),settings_ids=10,application_edits='Palette only: Theme.qml, Main.qml, setup_ui.py',proposals_implemented=False), indent=2), encoding='utf-8')
print('Built audit.html and audit.md: 162 unique findings, 35 references, 60 native images, 12 screenshot pairs')
