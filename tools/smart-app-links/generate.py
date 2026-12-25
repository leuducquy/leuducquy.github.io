"""Render the configured static App Store download pages."""

import argparse
from html import escape
import json
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

TOOL_DIR = Path(__file__).resolve().parent
ROOT = TOOL_DIR.parents[1]


def render(product, config, template):
    urls = ("appStoreURL", "landingPageURL", "marketingURL", "thumbnailURL")
    for field in urls:
        url = urlsplit(config[field])
        if url.scheme != "https" or not url.hostname:
            raise ValueError(f"{product}: {field} must be an absolute HTTPS URL")

    def page_address(url):
        parts = urlsplit(url)
        return parts.netloc, parts.path.removesuffix("/index.html").rstrip("/")

    if page_address(config["marketingURL"]) in {
        page_address(config["appStoreURL"]),
        page_address(config["landingPageURL"]),
    }:
        raise ValueError(f"{product}: the marketing URL must differ from both destinations")

    output = ROOT / product / "download" / "index.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    values = {key: escape(str(value), quote=True) for key, value in config.items()}
    output.write_text(template.substitute(values), encoding="utf-8")


def main():
    config = json.loads((TOOL_DIR / "products.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("product", nargs="*", help="Product directory names, or omit to render all")
    args = parser.parse_args()
    products = args.product or config
    unknown = set(products) - config.keys()
    if unknown:
        parser.error(f"unknown product(s): {', '.join(sorted(unknown))}")

    template = Template((TOOL_DIR / "download.html.tmpl").read_text(encoding="utf-8"))
    for product in products:
        render(product, config[product], template)


if __name__ == "__main__":
    main()
