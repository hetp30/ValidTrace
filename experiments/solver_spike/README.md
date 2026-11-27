# Prompt 02 feasibility spike

This isolated candidate compares two inclusive intervals over one exact rational input. Z3 first checks domain satisfiability, then the old/new XOR, with a one-second timeout per check. Fraction comparisons independently verify any witness. Equivalence is scoped to the shared domain. The experiment covers only synthetic interval rules.

From this directory with Python 3.10+ and access to an approved package source:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe spike.py
```

Python 3.14.6 runs in the project virtual environment. The pinned dependencies still require an accessible package source. See the [evidence session](../../codex-evidence/01-understand/VT-session-prompt-02-feasibility.md) for observed checks. Feasibility remains unconfirmed.
