import hashlib
import re
from pathlib import Path

FENCE = re.compile(r"^```mermaid\n(.*?)^```", re.MULTILINE | re.DOTALL)

_missing: set[str] = set()


def _diagrams_dir(config) -> Path:
    return Path(config["docs_dir"]) / "assets" / "diagrams"


def on_page_markdown(markdown, page, config, files, **kwargs):
    out_dir = _diagrams_dir(config)

    def swap(match: re.Match) -> str:
        source = match.group(1)
        digest = hashlib.sha1(source.strip().encode("utf-8")).hexdigest()[:16]
        svg = out_dir / f"{digest}.svg"
        if not svg.exists():
            _missing.add(f"{page.file.src_path}  ({digest})")
            return match.group(0)
        markup = svg.read_text(encoding="utf-8")
        markup = re.sub(r"^<\?xml[^>]*\?>\s*", "", markup)
        markup = re.sub(r"^<!DOCTYPE[^>]*>\s*", "", markup, flags=re.IGNORECASE)
        return f'<div class="mermaid-static">\n{markup}\n</div>'

    return FENCE.sub(swap, markdown)


def on_post_build(config, **kwargs):
    if not _missing:
        return
    print(
        f"\nINFO    -  {len(_missing)} diagram(s) have no pre-rendered SVG and will be drawn in the "
        f"browser (3.4 MB of Mermaid.js). Run `node tools/render-diagrams.mjs` to fix:"
    )
    for item in sorted(_missing):
        print(f"           {item}")
