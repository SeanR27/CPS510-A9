# Working in this repository

A Python and Tkinter front end for an Oracle library database, built for a course assignment. The student explains this code in an oral evaluation, so choose the version that's easiest to explain aloud.

## Read first

- Choosing what to work on: [ROADMAP.md](docs/ROADMAP.md). Check off everything in a stage's ticket before starting the next.
- Adding or changing a feature: [REQUIREMENTS.md](docs/REQUIREMENTS.md). Ask before building anything it doesn't list.
- Writing Python or SQL: [ARCHITECTURE.md](docs/ARCHITECTURE.md), especially "Rules for SQL".
- Changing tables or sample data: [DATA_MODEL.md](docs/DATA_MODEL.md).
- Reversing a design choice: [DECISIONS.md](docs/DECISIONS.md). Ask first, then record the new decision there.
- Naming anything from the library: [GLOSSARY.md](docs/GLOSSARY.md).

## Commands

Use the venv's Python for everything:

```
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python -m unittest
```

## The database is live

The app connects to the student's own school account, and Drop Tables deletes real tables there.

- Let the student log in and run anything that needs the database. Give them the steps and what they should see.
- Keep usernames and passwords out of files, commands and commits.
- If the connection times out, ask whether the TMU VPN is on before changing code.

## Code

- Give every function a docstring saying what it does or returns.
- Put a comment above each report's SQL saying what question it answers. The rubric marks this.
- Test logic that doesn't need a database in `test_database.py`.
- When a change makes one of these documents wrong, fix the document in the same change.

## Agent skills

### Issue tracker

Specs and tasks are markdown files in `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default labels, unchanged. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `docs/GLOSSARY.md` and `docs/DECISIONS.md`. See `docs/agents/domain.md`.
