# joshodell-cv

Static resume and data portfolio for [cv.joshodell.com](https://cv.joshodell.com), built with Python and hosted on GitHub Pages.

## Develop

```sh
uv sync
uv run build-site      # writes dist/
uv run pytest
uv run ruff check . && uv run ruff format .
```

Edit `data/profile.toml` (currently placeholder content) to change the resume.
