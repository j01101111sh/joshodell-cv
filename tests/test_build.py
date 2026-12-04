"""Tests for profile loading and site rendering."""

from pathlib import Path

from site_builder.build import ROOT, render_site
from site_builder.models import load_profile


def test_load_profile_reads_placeholder_data() -> None:
    """The bundled profile loads into typed models."""
    profile = load_profile(ROOT / "data" / "profile.toml")
    assert profile.person.name
    assert profile.experience
    assert isinstance(profile.experience[0].bullets, tuple)


def test_render_site_writes_pages_and_cname(tmp_path: Path) -> None:
    """Every page is written and static files (incl. CNAME) are copied."""
    profile = load_profile(ROOT / "data" / "profile.toml")
    out = tmp_path / "dist"
    written = render_site(profile, ROOT / "templates", ROOT / "static", out)
    assert len(written) == 3
    assert (out / "CNAME").read_text().strip() == "cv.joshodell.com"
    assert profile.person.name in (out / "index.html").read_text()


def test_subpages_link_back_to_root(tmp_path: Path) -> None:
    """Nested pages use a relative prefix for the stylesheet."""
    profile = load_profile(ROOT / "data" / "profile.toml")
    out = tmp_path / "dist"
    render_site(profile, ROOT / "templates", ROOT / "static", out)
    assert 'href="../style.css"' in (out / "resume" / "index.html").read_text()
