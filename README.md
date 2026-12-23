# xDrip4iOS documentation

English source documentation for the xDrip4iOS project. The site is built with MkDocs and published through Read the Docs.

## Local build

```text
mkdocs build --strict
mkdocs serve
```

Use the writing and screenshot conventions in [styleGuide.md](styleGuide.md) when changing user-facing documentation.

## PDF manual

The PDF build uses the current local documentation, including uncommitted changes. It includes every page once in navigation order, with a linked contents page, bookmarks, and internal cross-references.

Install Python 3.10 or later and [WeasyPrint's system dependencies](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation). On macOS, install Pango with `brew install pango`, then run:

```sh
python3 -m venv /tmp/xdrip-docs-pdf
/tmp/xdrip-docs-pdf/bin/pip install -r requirements-pdf.txt
/tmp/xdrip-docs-pdf/bin/python scripts/build_pdf.py
```

The manual is written to `output/pdf/xDrip4iOS-manual.pdf`. Use `--output PATH` to choose another location. The website is built in a temporary directory, leaving the local preview unchanged. The build checks page coverage, image files, and internal link destinations before completing.

The generated PDF can be hosted with the documentation or attached to a GitHub release and linked from the website and this README.
