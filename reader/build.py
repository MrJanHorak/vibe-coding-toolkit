"""Build the static handbook with Python 3.11+ and Markdown 3.8."""
from pathlib import Path
from html import escape, unescape
from html.parser import HTMLParser
from zipfile import ZipFile, ZIP_DEFLATED
import json
import re
import shutil
import markdown
from book import build_book

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '_site'
WEB = ROOT / 'reader'
REPO = 'https://github.com/MrJanHorak/vibe-coding-toolkit'
DOCS = [ROOT / p for p in ('README.md', 'LICENSES.md', 'CONTRIBUTING.md')]
for folder in ('guides', 'examples', 'templates', 'checklists', 'resources'):
    DOCS.extend(sorted((ROOT / folder).glob('*.md')))


def slug(text, separator):
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def tasks(body):
    """Turn '- [ ]' items into real checkboxes. reader.js remembers the ticks."""
    body = re.sub(r'<li>\s*(?:<p>)?\[ \] (.*?)(?:</p>)?\s*</li>',
                          r'<li class="task"><label><input type="checkbox"> <span>\1</span></label></li>',
                          body, flags=re.S)
    if '[ ] ' in re.sub(r'<code.*?</code>', '', body, flags=re.S):
        raise ValueError('A checklist item was not turned into a checkbox')
    return body


def section(source, heading):
    """Return the Markdown under one '## ' heading."""
    return source.split(f'\n## {heading}\n', 1)[1].split('\n## ', 1)[0]


def home_parts():
    """The home page borrows its words from the README, so they are written once."""
    readme = (ROOT / 'README.md').read_text(encoding='utf8')
    welcome = readme.split('\n', 1)[1].split('**[Choose', 1)[0]
    rules = re.findall(r'(?m)^- \*\*(.+?)\*\*', section(readme, 'Ground rules'))
    listing = section(readme, 'Everything in the toolkit').split('</summary>', 1)[1].split('</details>', 1)[0]
    groups = ''
    for group in listing.split('\n### ')[1:]:
        name, _, items = group.partition('\n')
        groups += f'<details><summary>{escape(name)}</summary>{render(items.strip())}</details>'
    if not (welcome.strip() and rules and groups):
        raise ValueError('The README sections used by the home page have moved')
    return {'@@welcome': render(welcome.strip()).replace("'", '’'),
            '@@rules': ''.join(f'<li>{escape(rule)}</li>' for rule in rules),
            '@@directory': groups}


def render(source):
    source = source.replace('<details>', '<details markdown="1">')
    source = re.sub(r'(?m)^(#{1,6} .+)\n(?=[-*] )', r'\1\n\n', source)
    body = markdown.markdown(source, extensions=['extra', 'sane_lists', 'toc'],
                             extension_configs={'toc': {'slugify': slug}})
    body = re.sub(r'href="(?!https?:)([^"#]+)\.md(?=["#])', r'href="\1.html', body)
    body = tasks(body)
    body = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>',
                  r'<pre class="diagram">\1</pre>', body, flags=re.S)
    body = re.sub(r'<table>.*?</table>', r'<div class="scroll" tabindex="0">\g<0></div>', body, flags=re.S)
    return body.replace('<img ', '<img loading="lazy" ')


def plain(body):
    return ' '.join(unescape(re.sub('<[^>]*>', ' ', body)).split())


def page(path, title, body):
    prefix = '../' * len(path.parent.parts)
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    frame = (WEB / 'layout.html').read_text(encoding='utf8')
    frame = frame.replace('@@title', escape(title)).replace('@@root', prefix)
    target.write_text(frame.replace('@@content', body), encoding='utf8')


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for key in ('src', 'href'):
            if key in attrs and not re.match(r'^(https?:|mailto:)', attrs[key]):
                self.targets.append(attrs[key])


def validate():
    pages = {}
    for path in OUT.rglob('*.html'):
        parser = Links()
        parser.feed(path.read_text(encoding='utf8'))
        pages[path] = parser
    errors = []
    for path, links in pages.items():
        for ref in links.targets:
            name, _, fragment = ref.partition('#')
            dest = (path.parent / name).resolve() if name else path
            if not dest.is_relative_to(OUT) or not dest.is_file() or (
                    fragment and dest in pages and fragment not in pages[dest].ids):
                errors.append(f'{path.name} -> {ref}')
    if errors:
        raise ValueError('\n'.join(errors))
    print(f'Checked {len(pages)} pages and {sum(len(p.targets) for p in pages.values())} links and assets')


def build():
    OUT.mkdir(exist_ok=True)
    for name in ('reader.css', 'reader.js'):
        shutil.copyfile(WEB / name, OUT / name)
    for folder in ('park-page-starter', 'debug-lab', 'park-shortlist', 'ai-park-demo'):
        shutil.copytree(ROOT / 'examples' / folder, OUT / 'examples' / folder, dirs_exist_ok=True)
    lab = OUT / 'examples/debug-lab/index.html'
    lab.write_text(lab.read_text(encoding='utf8').replace('debugging-playground.md', 'debugging-playground.html'), encoding='utf8')
    for name in ('LICENSE', 'templates/LICENSE', 'examples/LICENSE'):
        (OUT / name).parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / name, OUT / name)
    with ZipFile(OUT / 'park-guide.zip', 'w', ZIP_DEFLATED) as archive:
        archive.write(ROOT / 'examples/park-page-starter/index.html', 'park-page-starter/index.html')
        archive.write(ROOT / 'examples/LICENSE', 'park-page-starter/LICENSE')
    (OUT / 'assets').mkdir(exist_ok=True)
    entries = []
    for file in DOCS:
        path = file.relative_to(ROOT).with_suffix('.html')
        source = file.read_text(encoding='utf8')
        for name in re.findall(r'assets/([\w.-]+\.(?:webp|png))', source):
            shutil.copyfile(ROOT / 'assets' / name, OUT / 'assets' / name)
        title = source.splitlines()[0].lstrip('# ')
        if file == ROOT / 'README.md':
            # Readers are already in the reading edition. The editorial plan stays on GitHub.
            source = re.sub(r'(?m)^\*\*\[Open the reading edition\].*\n\n?', '', source)
            source = source.replace('(PLAN.md)', f'({REPO}/blob/main/PLAN.md)')
        if file.name == 'first-project.md':
            # The reader offers a smaller archive than the repository download.
            start = source.index('The [starter HTML]')
            end = source.index('4. In your editor', start)
            source = source[:start] + """[Preview the park page](../examples/park-page-starter/index.html) to see what you're aiming for. Here's how to get a copy you can change.

1. [Download the starter ZIP](../park-guide.zip).
2. In Downloads, right-click the ZIP and choose **Extract All** on Windows or double-click it on a Mac.
3. Find the extracted `park-page-starter` folder containing `index.html`. Copy the whole folder to Documents and name the copy `park-guide-practice`. Keep the original for comparison.
""" + source[end:]
        body = render(source)
        chapter = re.match(r'guides/(0\d)-', path.as_posix())
        label = 'Chapter ' + chapter[1] if chapter else {
            'guides': 'Field guide', 'examples': 'Worked example', 'templates': 'Template',
            'resources': 'Resources', 'checklists': 'Checklist'
        }.get(path.parent.name, 'The handbook')
        if chapter:
            body = re.sub(r'(<h1[^>]*>)\d+\. ', r'\1', body, count=1)
        if title.startswith('Side path: '):
            label = 'Side path'
            body = re.sub(r'(<h1[^>]*>)Side path: ', r'\1', body, count=1)
        page(path, title, f'<article><div class="rubric">{label}</div>{body}</article>')
        entries.append([path.as_posix(), title, plain(body)])
    index = json.dumps(entries, ensure_ascii=False).replace('<', '\\u003c')
    (OUT / 'lessons.js').write_text('window.lessons = ' + index + ';', encoding='utf8')
    chapters = ''.join(
        f'<li><a href="{path}"><span class="num">{Path(path).name[:2]}</span>'
        f'<span>{escape(title.partition(". ")[2])}</span></a></li>'
        for path, title, _ in entries if re.match(r'guides/(0\d)-', path))
    home = (WEB / 'home.html').read_text(encoding='utf8')
    for token, html in {**home_parts(), '@@chapters': chapters}.items():
        home = home.replace(token, html)
    page(Path('index.html'), 'Start here', home)
    build_book(OUT / 'park-workshop.epub')
    validate()


if __name__ == '__main__':
    build()
