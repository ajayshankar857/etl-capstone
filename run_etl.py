import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from etl.extractor import extract
from etl.transformer import transform
from etl.loader import load, upload_file_to_blob
from etl.viz import create_report
from etl.emailer import send_email
from etl.azure_sql_reader import read_from_azure_sql


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    base_dir = Path(__file__).parent
    env_path = base_dir / ".env"
    if not env_path.exists():
        env_path = base_dir / "envware"
    load_dotenv(env_path)

    source = Path(os.environ.get("CSV_PATH", "data/sample_data.csv"))
    db_path = Path(os.environ.get("DB_PATH", "data/etl.db"))
    table_name = os.environ.get("TABLE_NAME", "sales")
    report_dir = Path(os.environ.get("REPORT_DIR", "reports"))
    report_dir.mkdir(exist_ok=True)
    # ensure database parent directory exists
    if db_path.parent and not db_path.parent.exists():
        db_path.parent.mkdir(parents=True, exist_ok=True)

    read_azure_sql = os.environ.get("READ_FROM_AZURE_SQL", "false").lower() == "true"
    if read_azure_sql:
        azure_sql_connection = os.environ.get("AZURE_SQL_CONNECTION_STRING")
        azure_sql_query = os.environ.get("AZURE_SQL_QUERY", "SELECT * FROM sales")
        if not azure_sql_connection:
            raise ValueError("AZURE_SQL_CONNECTION_STRING must be set when READ_FROM_AZURE_SQL=true")

        logger.info("Extracting from Azure SQL...")
        df = read_from_azure_sql(azure_sql_connection, azure_sql_query)
    else:
        logger.info("Extracting from CSV...")
        df = extract(source)

    logger.info("Transforming...")
    summary = transform(df)

    logger.info("Loading to SQLite...")
    load(df, table_name=table_name, db_path=db_path)

    logger.info("Creating report...")
    report_file = create_report(summary, report_dir)
    logger.info("Report saved to: %s", report_file)

    azure_connection_string = os.environ.get("AZURE_STORAGE_CONNECTION_STRING")
    azure_sas_url = os.environ.get("AZURE_BLOB_SAS_URL")
    container_name = os.environ.get("AZURE_CONTAINER_NAME")
    upload_to_azure = os.environ.get("UPLOAD_TO_AZURE", "false").lower() == "true"
    upload_sqlite = os.environ.get("AZURE_UPLOAD_SQLITE", "true").lower() == "true"
    upload_report = os.environ.get("AZURE_UPLOAD_REPORT", "true").lower() == "true"
    sqlite_blob_name = os.environ.get("AZURE_SQLITE_BLOB_NAME", "data/etl.db")
    report_blob_name = os.environ.get("AZURE_REPORT_BLOB_NAME", "reports/report.html")

    if upload_to_azure:
        if container_name and (azure_connection_string or azure_sas_url):
            if upload_sqlite:
                logger.info("Uploading SQLite database to Azure Blob Storage...")
                upload_file_to_blob(
                    file_path=db_path,
                    container_name=container_name,
                    blob_name=sqlite_blob_name,
                    connection_string=azure_connection_string,
                    sas_url=azure_sas_url,
                )
                logger.info("Uploaded %s to %s/%s", db_path.name, container_name, sqlite_blob_name)

            if upload_report:
                logger.info("Uploading report to Azure Blob Storage...")
                upload_file_to_blob(
                    file_path=report_file,
                    container_name=container_name,
                    blob_name=report_blob_name,
                    connection_string=azure_connection_string,
                    sas_url=azure_sas_url,
                )
                logger.info("Uploaded %s to %s/%s", report_file.name, container_name, report_blob_name)
        else:
            logger.warning(
                "Azure upload disabled or missing storage settings. Set UPLOAD_TO_AZURE=true and AZURE_STORAGE_CONNECTION_STRING or AZURE_BLOB_SAS_URL and AZURE_CONTAINER_NAME."
            )
    else:
        logger.info("Azure upload disabled; set UPLOAD_TO_AZURE=true to upload to Azure Blob Storage.")

    if os.environ.get("SEND_EMAIL", "false").lower() == "true":
        smtp_user = os.environ.get("SMTP_USER")
        smtp_pass = os.environ.get("SMTP_PASS")
        to_address = os.environ.get("TO_ADDRESS")
        subject = os.environ.get("EMAIL_SUBJECT", "ETL Report")
        send_report_body = os.environ.get("EMAIL_BODY_FROM_REPORT", "false").lower() == "true"

        if send_report_body:
            try:
                with open(report_file, "r", encoding="utf-8") as f:
                    body = f.read()
            except Exception as e:
                logger.exception("Failed to read report HTML for email body: %s", e)
                body = "Please find attached the ETL report."
        else:
            tpl = base_dir / "templates" / "email_template.html"
            try:
                with open(tpl, "r", encoding="utf-8") as f:
                    body = f.read().replace("{{report_name}}", report_file.name)
            except Exception:
                logger.exception("Failed to read email template, using fallback body")
                body = "Please find attached the ETL report."
        send_email(smtp_user, smtp_pass, to_address, subject, body, attachments=[report_file])
        logger.info("Email sent.")
    else:
        logger.info("Send disabled; set SEND_EMAIL=true to email the report")


if __name__ == "__main__":
    main()
