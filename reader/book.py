"""Create a reflowable EPUB 3 sampler from the same lessons as the reader."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile
import re
import markdown

ROOT = Path(__file__).resolve().parents[1]
BOOK = 'The Vibe Coding Toolkit'
SUBTITLE = 'The park guide workshop'
BASE = 'https://github.com/MrJanHorak/vibe-coding-toolkit'


def chapter(source):
    source = re.sub(r'!\[.*?\]\(.*?\)', '', source)
    source = re.sub(r'<summary>(.*?)</summary>', r'### \1', source)
    source = source.replace('<details>', '').replace('</details>', '')
    source = re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]*\)', r'\1', source)
    return markdown.markdown(source, extensions=['extra','sane_lists'], output_format='xhtml')


def document(title, body):
    return f'''<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><title>{escape(title)}</title><link rel="stylesheet" href="book.css" type="text/css"/></head>
<body>{body}</body></html>'''


def build_book(target):
    intro = (ROOT / 'README.md').read_text(encoding='utf8').split('**[Choose')[0]
    intro = intro.split('\n', 1)[1].strip()
    first = (ROOT / 'guides/01-foundations.md').read_text(encoding='utf8')
    trainer = first.split("## Who's getting the exercise?")[1].split('[Read a little code')[0]
    sections = [
        ('Title page', f'<p class="label">FIELD GUIDE · SAMPLE EDITION</p><h1>{BOOK}</h1><h2>{SUBTITLE}</h2><p>Jan Horak</p><p>Read a little code, diagnose a broken page and decide what a useful app would cost to run.</p>'),
        ('Before we begin', chapter('# Before we begin\n\n'+intro+"\n\n## Who’s getting the exercise?\n"+trainer)),
        ('A visitor arrives', chapter((ROOT / 'reader/workbook.md').read_text(encoding='utf8')))
    ]
    for name, title, cutoff in [
        ('reading-code','Read a park listing','[MDN on JSON]'),
        ('reading-errors','Find the first useful clue','[MDN status reference]'),
        ('project-costs','Price a busy month','[Choose a host]'),
        ('your-own-project','Try your own idea','[Return to the journey]'),
    ]:
        source = (ROOT / f'guides/{name}.md').read_text(encoding='utf8').split(cutoff)[0]
        source = source.replace('# Side path: ', '# ')
        sections.append((title,chapter(source)))
    sections.append(('Further reading and credits', f"""<h1>Further reading and credits</h1>
    <p>When you're back at a computer, try the <a href="{BASE}/blob/main/guides/debugging-playground.md">five park repairs</a>. Bring the problem you found in your workbook.</p>
    <p><a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON">MDN on JSON</a> · <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status">HTTP status reference</a></p>
    <p>© Jan Horak. Adapted and rearranged for this sample from <a href="{BASE}">The Vibe Coding Toolkit</a>. Includes a new visitor exercise. Written learning material and inline examples are available under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Drafted with AI assistance. Links lead to separate resources under their own terms.</p>"""))
    toc = ''.join(f'<li><a href="s{i}.xhtml">{escape(title)}</a></li>' for i,(title,_) in enumerate(sections))
    manifest = ''.join(f'<item id="s{i}" href="s{i}.xhtml" media-type="application/xhtml+xml"/>' for i in range(len(sections)))
    spine = ''.join(f'<itemref idref="s{i}"/>' for i in range(1,len(sections)))
    stamp = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        z.writestr('mimetype','application/epub+zip',compress_type=ZIP_STORED)
        z.writestr('META-INF/container.xml','<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        z.writestr('book.opf',f"""<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id">
        <metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">{BASE}/reader/park-workshop-sample</dc:identifier>
        <dc:title>{BOOK} — {SUBTITLE}</dc:title><dc:language>en</dc:language><dc:creator>Jan Horak</dc:creator><meta property="dcterms:modified">{stamp}</meta></metadata>
        <manifest><item id="toc" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="book.css" media-type="text/css"/>{manifest}</manifest>
        <spine><itemref idref="s0"/><itemref idref="toc"/>{spine}</spine></package>""")
        z.writestr('book.css','body{line-height:1.5;margin:5%}h1,h2,h3{line-height:1.2}h1{border-top:.18em solid #bd693b;padding-top:.7em}h3{break-before:page}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.82em}table{border-collapse:collapse;font-size:.85em}th,td{border:1px solid #888;padding:.3em;text-align:left;vertical-align:top}.label{letter-spacing:.1em;font-size:.8em}li{margin:.5em 0}')
        z.writestr('nav.xhtml',document('Contents',f'<nav epub:type="toc"><h1>Contents</h1><ol>{toc}</ol></nav>'))
        for i,(title,body) in enumerate(sections):
            z.writestr(f's{i}.xhtml',document(title,body))
    with ZipFile(target) as z:
        assert z.testzip() is None
        for name in z.namelist():
            if name.endswith(('.xml','.opf','.xhtml')):
                tree = ET.fromstring(z.read(name))
                for link in tree.iter():
                    href = link.get('href','')
                    if href and not href.startswith('https://'):
                        assert href in z.namelist(), href


if __name__ == '__main__':
    build_book(ROOT / 'park-workshop.epub')
