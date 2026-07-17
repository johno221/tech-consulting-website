#!/usr/bin/env python3
"""Tiny zero-dependency static-site build script."""

from __future__ import annotations

import html
import json
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"
CONFIG_PATH = ROOT / "site.config.json"


def load_config() -> dict[str, str]:
    with CONFIG_PATH.open(encoding="utf-8") as file:
        raw = json.load(file)

    config = {key: html.escape(str(value), quote=True) for key, value in raw.items()}
    config["year"] = str(datetime.now().year)
    config["phoneHref"] = str(raw["phone"]).replace(" ", "")
    return config


def render(template: str, values: dict[str, str]) -> str:
    output = template
    for key, value in values.items():
        output = output.replace("{{" + key + "}}", value)
    return output


def main() -> None:
    config = load_config()

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    header = render((SRC / "partials" / "header.html").read_text(encoding="utf-8"), config)
    footer = render((SRC / "partials" / "footer.html").read_text(encoding="utf-8"), config)

    page_values = {**config, "HEADER": header, "FOOTER": footer}

    for source in SRC.glob("*.html"):
        rendered = render(source.read_text(encoding="utf-8"), page_values)
        (DIST / source.name).write_text(rendered, encoding="utf-8")

    shutil.copytree(SRC / "assets", DIST / "assets")
    print(f"Built {len(list(SRC.glob('*.html')))} pages into {DIST}")


if __name__ == "__main__":
    main()
