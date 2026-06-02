# ETL Capstone Project - Quick Start Guide for Students

## What You're Building
A complete **data engineering pipeline** that:
1. Extracts data from CSV or Azure SQL Server
2. Cleans and transforms the data
3. Stores it in SQLite and (optionally) Azure Cloud
4. Generates visual reports
5. Emails reports automatically

## Project Structure
```
etl/
├── extractor.py    ← Read data from sources
├── transformer.py  ← Clean & format data
├── loader.py       ← Save to SQLite
├── azure_loader.py ← Save to Azure Cloud
├── azure_sql_reader.py ← Read from Azure SQL
├── viz.py          ← Generate reports & charts
├── emailer.py      ← Send reports
└── templates/      ← Send emails
    └── email_template.html ← Email design
run_etl.py         ← Main program (runs everything)
.env.example        ← Configuration template
```

## Quick Start (5 minutes)

### Step 1: Install Dependencies
```bash
cd D:/CloudProjects
pip install -r requirements.txt
```

### Step 2: Configure (Optional - works with defaults)
```bash
copy .env.example .env
# Edit .env if you want to use Azure or Gmail
```

### Step 3: Run
```bash
python run_etl.py
```

### Step 4: Check Results
- Database: `data/etl.db` (SQLite)
- Reports: `reports/report.html` and `reports/summary.png`

## Key Files Explained
- `extractor.py` — Reads CSV or Azure SQL data → returns pandas DataFrame
- `transformer.py` — Cleans data (fixes columns, dates, numbers)
- `loader.py` — Saves DataFrame to SQLite database
- `azure_loader.py` — Uploads data to Azure Blob Storage (cloud)
- `azure_sql_reader.py` — Reads data from Azure SQL Server
- `viz.py` — Creates HTML report + PNG chart
- `emailer.py` — Sends report as email attachment
- `run_etl.py` — Orchestrates all modules (calls them in order)

## Configuration (.env file)

### Default (Just CSV → SQLite)
```bash
READ_FROM_AZURE_SQL=false
UPLOAD_TO_AZURE=false
SEND_EMAIL=false
```

### With Azure SQL Input
```bash
READ_FROM_AZURE_SQL=true
AZURE_SQL_CONNECTION_STRING=<your-connection-string>
AZURE_SQL_QUERY=SELECT * FROM sales
```

### With Azure Cloud Storage
```bash
UPLOAD_TO_AZURE=true
AZURE_STORAGE_CONNECTION_STRING=<from Azure Portal>
AZURE_CONTAINER_NAME=etl-data
```

### With Email Sending
```bash
SEND_EMAIL=true
SMTP_USER=your@gmail.com
SMTP_PASS=<app-specific password>
TO_ADDRESS=recipient@example.com
```

## Understanding the Code Flow
```
1. Load config from .env
2. EXTRACT: Read CSV or Azure SQL
3. TRANSFORM: Clean data (lowercase columns, fix dates, etc.)
4. LOAD: Save to SQLite
5. (Optional) Upload to Azure Blob Storage
6. CREATE REPORT: Generate HTML + PNG visualization
7. (Optional) Send report via Gmail
DONE ✓
```

## Sample Output After Running
```
Extracting from CSV...
Transforming...
Loading to SQLite...
Creating report...
Azure upload disabled; set UPLOAD_TO_AZURE=true to upload to Azure Blob Storage
Email sending disabled; set SEND_EMAIL=true to email the report
```

Files created:
- `data/etl.db` - SQLite database with transformed data
- `reports/report.html` - HTML statistics report
- `reports/summary.png` - Chart visualization

## Common Tasks
### View the Data
```python
import sqlite3
import pandas as pd
conn = sqlite3.connect('data/etl.db')
df = pd.read_sql('SELECT * FROM sales', conn)
print(df)
conn.close()
```

### Add Logging
```python
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Processing started")
```

### Test Extraction
```python
from etl.extractor import extract
df = extract('data/sample_data.csv')
print(df.head())
```

## Troubleshooting
- `ModuleNotFoundError: No module named 'etl'` — Run from project root: `cd D:/CloudProjects`
- `FileNotFoundError: CSV not found` — Check `CSV_PATH` in `.env` matches actual file location
- `SMTP Error` — Use Gmail app-specific password (not regular password)
- `Azure connection failed` — Verify connection string in Azure Portal
- Permission denied on `/reports` — Check folder permissions or run with appropriate rights

## Extension Ideas (For Extra Credit)
### Easy
- Add data validation (check for null values)
- Add more columns to the report
- Create a second visualization type

### Medium
- Add scheduled execution (run automatically every day)
- Add data quality checks
- Create a summary email instead of file attachment

### Hard
- Deploy to Azure Functions (serverless)
- Build a web dashboard to view reports
- Add Apache Airflow for workflow orchestration

## Project Checklist
- [ ] Code runs without errors
- [ ] ETL pipeline completes successfully
- [ ] SQLite database created with data
- [ ] Report HTML and PNG generated
- [ ] .env file has all required variables documented
- [ ] README has clear setup instructions
- [ ] All functions have docstrings
- [ ] No credentials in committed code

## Getting Help
1. Read the error message carefully — Python errors are usually descriptive
2. Check .env configuration — most issues are config-related
3. Review `CAPSTONE_PROJECT.md` — comprehensive documentation
4. Check the code comments — each function explains what it does
5. Search the troubleshooting section — common problems listed

## Key Technologies Used
- pandas — Data manipulation library
- SQLite — Local database
- SQLAlchemy — Database ORM
- matplotlib — Chart generation
- azure-storage-blob — Cloud file storage
- pyodbc — Database connectivity
- smtplib — Email sending
- python-dotenv — Configuration management

## What You'll Learn
- How real ETL pipelines work
- Data cleaning and transformation techniques
- Working with databases (SQL)
- Cloud integration (Azure services)
- Automation (scheduled tasks, email)
- Professional Python code organization
- Configuration management and security
- Error handling and logging

---

For detailed information, see `CAPSTONE_PROJECT.md` in the repository.
