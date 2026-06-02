# ETL SQLite Project

A simple ETL pipeline using SQLite, pandas, and matplotlib.

## Structure

- `run_etl.py` - main entry point
- `etl/` - ETL package
- `etl/azure_loader.py` - Azure Blob upload helper
- `etl/azure_sql_reader.py` - Azure SQL reader helper
- `data/sample_data.csv` - sample input data
- `etl_data.db` - generated SQLite database
- `reports/` - generated HTML report and chart
- `templates/email_template.html` - optional email body template

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` or `envware` and fill in your values (copy to `.env`):
   - `UPLOAD_TO_AZURE=true` and either `AZURE_STORAGE_CONNECTION_STRING` or `AZURE_BLOB_SAS_URL`, and `AZURE_CONTAINER_NAME` to enable Azure uploads.
   - `AZURE_UPLOAD_SQLITE=true` to upload the SQLite DB
   - `AZURE_UPLOAD_REPORT=true` to upload the report
   - `EMAIL_BODY_FROM_REPORT=true` to send the generated HTML report as the email body

3. Run the ETL pipeline:
   ```bash
   python run_etl.py
   ```

4. Optional email send:
   ```powershell
   $env:SEND_EMAIL = 'true'
   $env:SMTP_USER = 'your@email.com'
   $env:SMTP_PASS = 'password'
   $env:TO_ADDRESS = 'recipient@example.com'
   python run_etl.py
   ```

## Output

- `data/etl.db` contains the loaded `sales` table.
- `reports/report.html` contains a summary and chart.
