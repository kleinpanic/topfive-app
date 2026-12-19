# topfive-app — CS 3704 Monorepo

[![CI](https://github.com/kleinpanic/topfive-app/actions/workflows/ci.yml/badge.svg)](https://github.com/kleinpanic/topfive-app/actions/workflows/ci.yml)

**Team:** Collin Schaufele and William Martin

Class work for CS 3704 (Intermediate Software Design and Engineering) at Virginia Tech. Both folders are versions of **Top Five**, a small web app where people post a list of their top five items in a category.

## Folders

### `apr-21-topfive-actions/` — Flask app with GitHub Actions
**Assignment:** fork the Top Five sample app, add a GitHub Actions workflow, make 4+ changes.

Forked from: `https://github.com/CS3704-VT/top_five`

- `app.py` — Flask app with one route (`/`): a form for a category and five items; complete submissions are stored in memory and listed in a table (they are lost when the server stops)
- `templates/index.html` — the page (card-based UI, AI-assisted)
- `tests/test_app.py` — 14 pytest tests for the route, form validation and display (AI-assisted: Claude)
- `EXPERIENCE.md` — prior CI/CD experience; `ai_usage.md` — AI usage disclosure

Requires Python 3.10+.

```bash
cd apr-21-topfive-actions
pip install -r requirements.txt
python app.py              # http://127.0.0.1:5000/
FLASK_DEBUG=1 python app.py   # with Flask's debugger and auto-reload, local use only
```

Tests and lint:

```bash
cd apr-21-topfive-actions
pytest tests/ -v
ruff check . && ruff format --check .
```

### `jan-topfive/` — original static Top Five page
The earlier single-file version from the "AI Writing Code" assignment: `index.html` is plain HTML, CSS and JavaScript with no server, and posts exist only in the open browser tab. Open `jan-topfive/index.html` in a browser to use it. The folder keeps its own README, MIT `LICENSE` and `ARCHIVE_NOTE.md`.

## CI

`.github/workflows/ci.yml` runs on every push to `main` and every pull request: ruff, pytest and a Flask import smoke test for `apr-21-topfive-actions/`. Dependabot (`.github/dependabot.yml`) checks GitHub Actions and the pip requirements weekly.

## License

MIT — see [LICENSE](LICENSE).
