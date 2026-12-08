# Lettershift
A daily four-letter word ladder game. Change exactly one letter per move, using a bundled English word list. No accounts, paid APIs, or database.

## Run locally (macOS / VS Code)
Open the extracted lettershift folder in VS Code, then run in its terminal:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. Stop with Ctrl+C. If port 5000 is occupied, run `python -m flask --app app run --port 5001` instead.

## Tests
```bash
python -m unittest discover -s tests -v
```
Engine tests need only Python; API tests require Flask. Test daily and practice, invalid moves, hints, undo, restart, solved state, browser reload, share, mobile layout and theme manually. For a production-like local server: `gunicorn --bind 127.0.0.1:5000 app:app`.

## GitHub
Create an empty repository named `lettershift` at https://github.com/new (do not initialize it with a README). In the project terminal:
```bash
git init
git add .
git commit -m "Build Lettershift daily puzzle game"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/lettershift.git
git push -u origin main
```
Replace YOUR_USERNAME. Authenticate with GitHub when prompted (GitHub CLI or a personal access token for HTTPS, not your password). Repository may be public or private if Render is authorized.

## Deploy on Render
1. Sign in at https://dashboard.render.com and connect GitHub.
2. Select New > Web Service, choose the lettershift repository and main branch.
3. Name the service (lettershift or another available name); runtime Python; root directory blank if the files are at repo root; instance type Free.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn --bind 0.0.0.0:$PORT app:app`
6. Set health check path `/health` and environment variable `PYTHON_VERSION` to `3.12.10`.
7. Deploy. Once live, open the actual onrender.com URL from the dashboard and share it. Alternatively create a Blueprint using the included render.yaml instead of manually creating a service.

Free Render services may sleep after inactivity, so first access can take a minute. No server disk persistence is needed. Subsequent pushes redeploy automatically. https://render.com/docs/deploy-flask

## Design and rules
- Daily puzzles use a deterministic SHA-256 seed of the UTC date and a fixed dictionary; every instance produces the same puzzle. No cron job required. Practice uses random seeds and can be renewed indefinitely (puzzles may repeat).
- Graph vertices are four-letter dictionary words; edges change exactly one letter. BFS finds shortest routes and generates reachable endpoints with optimal distance 4–6. Hints recommend a shortest next move. The server validates all submitted moves against the bundled dictionary.
- Undo/restart preserve cumulative moves and hints, so scores cannot be improved by erasing history through normal controls. Daily wins lock. Stats count daily puzzles opened, completed, current/best streak and mean solved moves; practice is excluded.
- Browser localStorage stores daily history, practice state and dark mode. Clearing browser data removes scores; devices and different origins do not sync. Sharing uses a spoiler-free emoji grid and URL; scores are personal and not tamper-proof.
- Bundled dictionary is a filtered list, not exhaustive. See data/README.md and licenses. Keep dictionary and generation logic stable to avoid changing daily puzzles during deployments.

## Project structure
`app.py` Flask routes; `engine.py` graph and BFS; `data/` dictionary; `templates/` HTML; `static/` CSS and JS; `tests/` engine and HTTP tests; `render.yaml` deployment configuration.
