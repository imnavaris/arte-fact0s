#!/usr/bin/env python3
import http.server
import json
import time
import os
from pathlib import Path
import argparse
import urllib.parse
import html
import re

ROOT = Path(__file__).resolve().parent
# Corpus
CORPUS = ROOT / 'assets' / 'texts' / 'texts.json'
CITAS_START = '<!--CITAS:START-->'
CITAS_END = '<!--CITAS:END-->'
CREDITOS_START = '<!--CREDITOS:START-->'
CREDITOS_END = '<!--CREDITOS:END-->'
LIVE_RELOAD = """<script>(()=>{try{const es=new EventSource('/events');es.onmessage=e=>{if(e.data==='reload')location.reload()}}catch(_){}})();</script>"""


def extract_url(text):
    if not text:
        return None
    match = re.search(r'https?://[^\s<>"]+', text)
    return match.group(0) if match else None


def linkify_urls(text):
    if not text:
        return ''
    escaped = html.escape(text)
    def repl(m):
        url = m.group(0)
        return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{url}</a>'
    return re.sub(r'https?://[^\s<>"]+', repl, escaped)


# Citas
def build_citations():
    data = json.loads(CORPUS.read_text(encoding='utf-8'))
    blocks = []
    for text in data['texts']:
        piece = html.escape(text['piece'])
        title = html.escape(text.get('title', piece))
        excerpt = text['excerpt']
        lines = ''.join(
            f'          <span>{html.escape(line)}</span>\n'
            for line in excerpt.split('\n') if line.strip()
        )
        author = html.escape(text.get('author', ''))
        work = html.escape(text.get('work', ''))
        year = html.escape(str(text['year'])) if text.get('year') else ''
        
        attribution = f'{author}, <i>{work}, {year}</i>' if year else f'{author}, <i>{work}</i>'
        
        source_url = extract_url(text.get('source', ''))
        cite_attr = f' cite="{source_url}"' if source_url else ''

        narr = (text.get('narrativa') or '').strip()
        narr_html = ''
        if narr:
            narr_lines = '\n'.join(f'<span class="narr-line">{html.escape(line)}</span>' for line in narr.split('\n'))
            narr_html = f'\n            <p class="narrativa">{narr_lines}</p>'

        blocks.append(f'''        <section class="piece" id="piece-{piece}" data-piece="{piece}" aria-labelledby="t-{piece}">
          <div class="piece-inner">
            <h2 id="t-{piece}" class="piece-title">{title}</h2>{narr_html}
            <blockquote class="citation"{cite_attr}>
              <p>
{lines}          </p>
              <footer>{attribution}</footer>
            </blockquote>
          </div>
        </section>''')
    return '\n'.join(blocks)


# Creditos
def build_credits():
    data = json.loads(CORPUS.read_text(encoding='utf-8'))
    blocks = []
    for text in data['texts']:
        author = html.escape(text.get('author', ''))
        work = html.escape(text.get('work', ''))
        year = html.escape(str(text['year'])) if text.get('year') else ''
        attribution = f'{author}, <i>{work}, {year}</i>.' if year else f'{author}, <i>{work}</i>.'

        source_html = linkify_urls(text.get('source', ''))
        
        inscription = ''
        if text.get('inscription'):
            insc_text = html.escape(text['inscription'])
            insc_source = linkify_urls(text.get('inscription_source', ''))
            inscription = (
                f'\n          <p class="credits-meta">Inscripción de la pieza: '
                f'{insc_text}. {insc_source}</p>'
            )
        
        blocks.append(f'''        <div class="credits-item">
          <p class="credits-cite">{html.escape(text['excerpt'])}</p>
          <p class="credits-meta">{attribution} {source_html}</p>
          <p class="credits-meta">{html.escape(text.get('license', ''))}</p>{inscription}
        </div>''')
    return '\n'.join(blocks)


def inject_corpus(doc_html):
    citations_html = f'{CITAS_START}\n{build_citations()}\n{CITAS_END}'
    credits_html = f'{CREDITOS_START}\n{build_credits()}\n{CREDITOS_END}'

    if CITAS_START in doc_html and CITAS_END in doc_html:
        doc_html = re.sub(r'<!--CITAS:START-->.*?<!--CITAS:END-->', citations_html, doc_html, flags=re.DOTALL)
    elif '<!--CITAS-->' in doc_html:
        doc_html = doc_html.replace('<!--CITAS-->', citations_html)

    if CREDITOS_START in doc_html and CREDITOS_END in doc_html:
        doc_html = re.sub(r'<!--CREDITOS:START-->.*?<!--CREDITOS:END-->', credits_html, doc_html, flags=re.DOTALL)
    elif '<!--CREDITOS-->' in doc_html:
        doc_html = doc_html.replace('<!--CREDITOS-->', credits_html)

    return doc_html


# Servidor
class Handler(http.server.SimpleHTTPRequestHandler):
    DEV = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        path = urllib.parse.urlparse(self.path).path
        if path.startswith('/vendor/') or path.startswith('/assets/fonts/'):
            self.send_header('Cache-Control', 'public, max-age=31536000, immutable')
        else:
            self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
        if path == '/events':
            if not self.DEV:
                self.send_error(404)
                return
            return self.serve_events()
        if path in ('/', '/index.html'):
            return self.send_index()
        super().do_GET()

    def watch_mtime(self):
        latest = 0.0
        for base in ('src', 'assets/texts'):
            for dirpath, _, filenames in os.walk(ROOT / base):
                for name in filenames:
                    try:
                        mtime = os.path.getmtime(os.path.join(dirpath, name))
                    except OSError:
                        continue
                    if mtime > latest:
                        latest = mtime
        for name in ('index.html', 'style.css', 'server.py'):
            try:
                mtime = os.path.getmtime(ROOT / name)
            except OSError:
                continue
            if mtime > latest:
                latest = mtime
        return latest

    def serve_events(self):
        baseline = time.time()
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Connection', 'keep-alive')
        self.end_headers()
        try:
            for _ in range(60):
                time.sleep(0.5)
                if self.watch_mtime() > baseline:
                    self.wfile.write(b'data: reload\n\n')
                    self.wfile.flush()
                    return
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_index(self):
        html_content = (ROOT / 'index.html').read_text(encoding='utf-8')
        html_content = inject_corpus(html_content)
        if self.DEV:
            if '</body>' in html_content:
                html_content = html_content.replace('</body>', LIVE_RELOAD + '</body>', 1)
            else:
                html_content += LIVE_RELOAD
        body = html_content.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        if self.DEV:
            self.send_header('Clear-Site-Data', '"cache"')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


# Arranque
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8022)
    parser.add_argument('--bake', action='store_true', help='Actualiza index.html en disco con citas y créditos pre-renderizados.')
    parser.add_argument('--dev', action='store_true', help='Modo desarrollo: live-reload por SSE, /events y Clear-Site-Data.')
    args = parser.parse_args()

    if args.bake:
        index_path = ROOT / 'index.html'
        if index_path.exists():
            content = index_path.read_text(encoding='utf-8')
            baked = inject_corpus(content)
            index_path.write_text(baked, encoding='utf-8')
            print('index.html horneado correctamente con éxito.', flush=True)
        else:
            print('Error: index.html no existe.', flush=True)
    else:
        Handler.DEV = args.dev
        print(f'http://localhost:{args.port}', flush=True)
        http.server.ThreadingHTTPServer(('127.0.0.1', args.port), Handler).serve_forever()
