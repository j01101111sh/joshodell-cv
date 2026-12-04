"""Render the profile and templates into a static site in ``dist/``."""

from __future__ import annotations

import logging
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from site_builder.models import Profile, load_profile

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
PAGES: dict[str, str] = {
    "index.html": "index.html.j2",
    "resume/index.html": "resume.html.j2",
    "portfolio/index.html": "portfolio.html.j2",
}


def render_site(
    profile: Profile, templates_dir: Path, static_dir: Path, out_dir: Path
) -> list[Path]:
    """Render every page and copy static assets; return the written page paths."""
    env = Environment(
        loader=FileSystemLoader(templates_dir),
        autoescape=select_autoescape(["html", "j2"]),
    )
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    shutil.copytree(static_dir, out_dir, dirs_exist_ok=True)

    written: list[Path] = []
    for target, template_name in PAGES.items():
        # Pages in subfolders need a relative prefix back to the site root.
        root = "../" * target.count("/")
        html = env.get_template(template_name).render(profile=profile, root=root)
        path = out_dir / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        written.append(path)
        logger.info("Wrote %s", path.relative_to(out_dir))
    return written


def main() -> None:
    """Build the site from the repository's data, templates and static files."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    profile = load_profile(ROOT / "data" / "profile.toml")
    render_site(profile, ROOT / "templates", ROOT / "static", ROOT / "dist")


if __name__ == "__main__":
    main()
