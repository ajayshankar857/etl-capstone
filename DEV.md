Developer notes

Setup (use virtualenv):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

Run pipeline:

```powershell
python run_etl.py
```

Run tests:

```powershell
pytest -q
# or
make test
```

Create a `.env` from `.env.example` or copy `envware` and fill in credentials to enable Azure uploads and email.
