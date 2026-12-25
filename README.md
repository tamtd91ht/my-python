# my-python

Personal repo for learning Python, coming from Java.

## Setup (Windows, Python 3.12)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --group dev
```

## Working on a step

Each `stepNN_*` folder holds `notes.md` (read first), `examples.py` (run it),
`exercises.py` (fill it in) and `test_exercises.py` (make it pass).

```powershell
python -m step01_basics.examples
pytest step01_basics
mypy step01_basics
ruff check .
```
