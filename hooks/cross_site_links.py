import posixpath
import re
from pathlib import Path

LINK = re.compile(r'\]\(([^)\s]+)((?:\s+"[^"]*")?)\)')

LANDING = "landing"


def _site(config) -> str | None:
    return config["extra"].get("wiki_site")


def _url_for(uri: str, config) -> str:
    wiki = config["extra"]["wiki"]
    top = uri.split("/", 1)[0]
    base = wiki["url"]
    if top in config["extra"]["mod_versions"]:
        base += f"{top}/{wiki['alias']}/"
    if not uri.endswith(".md"):
        return base + uri
    stem = uri[: -len(".md")]
    if posixpath.basename(stem) == "index":
        return base + posixpath.dirname(stem) + ("/" if "/" in stem else "")
    return base + (stem + "/" if config["use_directory_urls"] else stem + ".html")


def on_page_markdown(markdown, page, config, files, **kwargs):
    if _site(config) is None:
        return markdown
    docs_dir = Path(config["docs_dir"])
    page_dir = posixpath.dirname(page.file.src_uri)

    def rewrite(match: re.Match) -> str:
        target, title = match.group(1), match.group(2)
        path, _, fragment = target.partition("#")
        if not path or path.startswith("/") or ":" in path:
            return match.group(0)
        uri = posixpath.normpath(posixpath.join(page_dir, path))
        if uri.startswith(".."):
            return match.group(0)
        in_build = files.get_file_from_path(uri)
        if in_build is not None and not in_build.inclusion.is_excluded():
            return match.group(0)
        if not (docs_dir / uri).is_file():
            return match.group(0)
        url = _url_for(uri, config) + (f"#{fragment}" if fragment else "")
        return f"]({url}{title})"

    return LINK.sub(rewrite, markdown)


def on_post_build(config, **kwargs):
    site = _site(config)
    if site is None or site == LANDING:
        return
    index = Path(config["site_dir"]) / "index.html"
    if index.exists():
        return
    index.write_text(
        "<!doctype html>\n<meta charset=\"utf-8\">\n"
        f"<meta http-equiv=\"refresh\" content=\"0; url={site}/\">\n"
        f"<link rel=\"canonical\" href=\"{site}/\">\n"
        f"<a href=\"{site}/\">{config['site_name']}</a>\n",
        encoding="utf-8",
    )
