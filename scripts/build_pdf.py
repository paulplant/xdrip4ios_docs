"""Build the current local documentation as one PDF, without changing the website."""

import argparse
from datetime import date
from html import escape
import os
from pathlib import Path
import posixpath
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from mkdocs.config import load_config
from pypdf import PdfReader

# Homebrew libraries are outside the default macOS dynamic-library search path.
if sys.platform == "darwin":
    for library_dir in ("/opt/homebrew/lib", "/usr/local/lib"):
        if (Path(library_dir) / "libpango-1.0.dylib").exists():
            os.environ.setdefault("DYLD_FALLBACK_LIBRARY_PATH", library_dir)
            break

from weasyprint import CSS, HTML


ROOT = Path(__file__).resolve().parents[1]


def build(output):
    config = load_config(str(ROOT / "mkdocs.yml"))
    pages = []
    seen = set()

    def walk(items, trail=()):
        for item in items:
            for title, value in item.items():
                if isinstance(value, list):
                    walk(value, (*trail, title))
                elif value not in seen:
                    seen.add(value)
                    pages.append((title, value, trail))

    walk(config.nav)
    sources = {str(p.relative_to(config.docs_dir)) for p in Path(config.docs_dir).rglob("*.md")}
    if sources != seen:
        raise ValueError(f"Navigation does not cover all pages: {sources.symmetric_difference(seen)}")

    with tempfile.TemporaryDirectory(prefix="xdrip-manual-") as temp:
        site = Path(temp) / "site"
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict", "--site-dir", str(site)],
            cwd=ROOT, check=True,
        )
        # Use MkDocs' own URL generation so directory URLs and relative links match the site.
        from mkdocs.structure.files import get_files

        files = {f.src_uri: f for f in get_files(config) if f.is_documentation_page()}
        urls = {files[src].url: f"page-{index}" for index, (_, src, _) in enumerate(pages)}
        fragments = []
        toc = []
        previous_chapter = None
        for title, src, trail in pages:
            file = files[src]
            prefix = urls[file.url]
            chapter = trail[0] if trail else None
            if chapter != previous_chapter:
                if chapter:
                    chapter_id = f"chapter-{len(fragments)}"
                    fragments.append(f'<h1 class="chapter" id="{chapter_id}">{escape(chapter)}</h1>')
                    toc.append(f'<li class="toc-chapter"><a href="#{chapter_id}">{escape(chapter)}</a></li>')
                previous_chapter = chapter
            soup = BeautifulSoup((site / file.dest_uri).read_text(), "html.parser")
            content = soup.select_one('[role="main"]')
            if content is None:
                raise ValueError(f"No documentation content in {src}")
            for element in content.select(".rst-footer-buttons, hr, .headerlink"):
                element.decompose()
            # Namespace all anchors before combining pages with repeated headings.
            for element in content.select("[id]"):
                element["id"] = f'{prefix}--{element["id"]}'
            for heading in content.select("h1, h2, h3, h4, h5, h6"):
                level = int(heading.name[1])
                heading["class"] = [*(heading.get("class") or []), f"source-h{level}"]
                heading.name = f"h{min(level + 1, 6)}"
            for image in content.select("img[src]"):
                url = urlsplit(image["src"])
                if not url.scheme and not url.netloc:
                    image["src"] = (site / posixpath.dirname(file.url) / unquote(url.path)).resolve().as_uri()
            for link in content.select("a[href]"):
                url = urlsplit(link["href"])
                if url.scheme or url.netloc:
                    continue
                target_url = posixpath.normpath(posixpath.join(posixpath.dirname(file.url), unquote(url.path))) if url.path else file.url
                if url.path.endswith("/"):
                    target_url += "/"
                if target_url == ".":
                    target_url = ""
                target = urls.get(target_url)
                if target:
                    link["href"] = f"#{target}" + (f"--{unquote(url.fragment)}" if url.fragment else "")
                elif url.path:
                    asset = (site / target_url).resolve()
                    if not asset.is_file():
                        raise ValueError(f"Unresolved local link in {src}: {link['href']}")
                    link["href"] = asset.as_uri()
            page_class = "standalone" if not trail else ""
            fragments.append(f'<article id="{prefix}" class="{page_class}">{content.decode_contents()}</article>')
            toc_class = "toc-chapter" if not trail else ""
            toc.append(f'<li class="{toc_class}"><a href="#{prefix}">{escape(title)}</a></li>')

        document = BeautifulSoup(
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<title>xDrip4iOS User Guide</title><meta name="author" content="xDrip4iOS project">'
            '</head><body><section class="cover"><p class="eyebrow">xDrip4iOS</p>'
            '<h1>User Guide</h1><p class="subtitle">Complete documentation</p>'
            f'<p class="edition">Generated {date.today():%d %B %Y}</p>'
            '<p class="cover-note">An offline edition of the documentation. Links between guide sections work '
            'within this PDF. External links require an internet connection.</p></section>'
            '<nav class="contents"><h1>Contents</h1><ul>' + "".join(toc) + '</ul></nav>'
            + "".join(fragments) + '</body></html>', "html.parser",
        )
        ids = [element["id"] for element in document.select("[id]")]
        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate destination IDs")
        missing = {link["href"] for link in document.select('a[href^="#"]') if link["href"][1:] not in set(ids)}
        if missing:
            raise ValueError(f"Broken internal links: {sorted(missing)}")
        missing_images = [img["src"] for img in document.select('img[src^="file:"]') if not Path(unquote(urlsplit(img["src"]).path)).is_file()]
        if missing_images:
            raise ValueError(f"Missing images: {missing_images}")
        output.parent.mkdir(parents=True, exist_ok=True)
        HTML(string=str(document), base_url=str(site)).write_pdf(
            output, stylesheets=[CSS(filename=str(ROOT / "scripts/pdf.css"))],
            pdf_tags=True,
        )
        reader = PdfReader(output)
        destinations = reader.named_destinations
        internal = external = 0
        for page in reader.pages:
            for ref in page.get("/Annots", []):
                annotation = ref.get_object()
                if annotation.get("/Subtype") != "/Link":
                    continue
                if "/Dest" in annotation:
                    destination = annotation["/Dest"]
                    if isinstance(destination, str) and destination not in destinations:
                        raise ValueError(f"Missing PDF destination: {destination}")
                    internal += 1
                elif annotation.get("/A", {}).get("/S") == "/URI":
                    external += 1
        print(f"Built {output}: {len(pages)} source pages, {len(reader.pages)} PDF pages, "
              f"{internal} internal links, {external} external links.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "output/pdf/xDrip4iOS-manual.pdf")
    build(parser.parse_args().output.resolve())
