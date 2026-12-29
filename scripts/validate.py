"""Deterministic checks for the static portfolio and its publishable assets."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import os
import re
import sys
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HOST = 'param-bhatt.github.io'
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.errors = []
        self.counts = Counter()
        self.stack = []
        self.canonical = None
        self.noindex = False
        self.redirect = None
        self.description = None
        self.headings = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.counts[tag] += 1
        if tag not in VOID:
            self.stack.append(tag)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.headings.append(int(tag[1]))
        if tag == 'link':
            if a.get('rel') == 'canonical':
                self.canonical = a.get('href')
                self.counts['canonical'] += 1
            if a.get('rel') == 'icon':
                self.counts['favicon'] += 1
            if a.get('rel') == 'stylesheet':
                self.counts['stylesheet'] += 1
        if tag == 'meta':
            if a.get('name') == 'description':
                self.description = a.get('content')
            if a.get('name') == 'robots' and 'noindex' in a.get('content', ''):
                self.noindex = True
            if a.get('property') == 'og:image':
                self.links.append(a.get('content', ''))
            if a.get('http-equiv', '').lower() == 'refresh':
                self.redirect = a.get('content', '').partition('url=')[2]
                self.links.append(self.redirect)
        if tag == 'img' and 'alt' not in a:
            self.errors.append('image missing alt attribute')
        if tag == 'a' and not a.get('href'):
            self.errors.append('empty link')
        for key in ('href', 'src'):
            if key in a:
                self.links.append(a[key])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'unexpected closing tag </{tag}>')
        else:
            self.stack.pop()

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)


def local_target(path, href):
    url = urlsplit(href)
    if url.scheme and url.scheme not in ('http', 'https'):
        return None
    if url.netloc and url.hostname != HOST:
        return None
    relative = unquote(url.path)
    if relative.startswith('/'):
        target = ROOT / relative.lstrip('/')
    elif relative:
        target = path.parent / relative
    else:
        target = path
    if target.is_dir():
        target /= 'index.html'
    return Path(os.path.abspath(target))


def exact_path_case(target):
    """Check path spelling even on a case-insensitive development filesystem."""
    try:
        parts = target.relative_to(ROOT).parts
    except ValueError:
        return False
    parent = ROOT
    for part in parts:
        if part not in {entry.name for entry in parent.iterdir()}:
            return False
        parent /= part
    return True


def excluded_paths():
    config = (ROOT / '_config.yml').read_text(encoding='utf-8-sig')
    return [ROOT / item.strip().strip("'\"") for item in re.findall(r'^\s+- (.+)$', config, re.M)]


def check():
    pages = {}
    errors = []
    exclusions = excluded_paths()
    for path in ROOT.rglob('*.html'):
        if any(part.startswith('.') for part in path.relative_to(ROOT).parts):
            continue
        parser = Page()
        parser.feed(path.read_text(encoding='utf-8'))
        parser.close()
        pages[path.resolve()] = parser
    canonical_urls = set()
    for path, page in pages.items():
        problems = list(page.errors)
        if page.stack:
            problems.append(f'unclosed elements: {page.stack}')
        for name, count in Counter(page.ids).items():
            if count > 1:
                problems.append(f'duplicate id {name}')
        for label in ('h1', 'main', 'title', 'canonical', 'favicon', 'stylesheet'):
            if page.counts[label] != 1:
                problems.append(f'{label} count {page.counts[label]}')
        if not page.description:
            problems.append('missing description')
        if page.canonical and not page.noindex:
            if page.canonical in canonical_urls:
                problems.append('duplicate indexable canonical')
            canonical_urls.add(page.canonical)
        if page.redirect and not page.noindex:
            problems.append('redirect should be noindex')
        if any(after > before + 1 for before, after in zip(page.headings, page.headings[1:])):
            problems.append('skipped heading level')
        for href in page.links:
            target = local_target(path, href)
            if target is None:
                continue
            if not target.is_file():
                problems.append(f'missing {href}')
            elif not exact_path_case(target):
                problems.append(f'path casing mismatch {href}')
            elif any(target == x or x in target.parents for x in exclusions):
                problems.append(f'published reference to excluded {href}')
            else:
                fragment = unquote(urlsplit(href).fragment)
                if fragment and target in pages and fragment not in pages[target].ids:
                    problems.append(f'missing anchor {href}')
        errors.extend(f'{path.relative_to(ROOT)}: {problem}' for problem in problems)
    sitemap = ElementTree.parse(ROOT / 'sitemap.xml')
    urls = [node.text for node in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    if len(urls) != len(set(urls)) or set(urls) != canonical_urls:
        errors.append('sitemap does not match unique indexable canonical URLs')
    for url in urls:
        target = local_target(ROOT / 'index.html', url)
        if target not in pages or pages[target].noindex:
            errors.append(f'invalid sitemap destination: {url}')
    if 'Sitemap: https://param-bhatt.github.io/sitemap.xml' not in (ROOT / 'robots.txt').read_text():
        errors.append('robots.txt missing sitemap directive')
    private_sources = ['documents/Param-Bhatt-Resume.pdf', 'documents/Param__resume.pdf', 'documents/Param Bhatt- Resume.pdf', 'resume-make', 'docs']
    for source in private_sources:
        if ROOT / source not in exclusions:
            errors.append(f'missing Jekyll exclusion: {source}')
    print(f'Checked {len(pages)} HTML pages, {len(urls)} sitemap URLs, {sum(p.redirect is not None for p in pages.values())} redirects; {len(errors)} issues.')
    for error in errors:
        print(error)
    return bool(errors)


if __name__ == '__main__':
    sys.exit(check())
