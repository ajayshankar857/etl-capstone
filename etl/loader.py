from pathlib import Path
from typing import Optional
import pandas as pd
from sqlalchemy import create_engine
from azure.storage.blob import BlobClient
import logging


def load(df: pd.DataFrame, table_name: str, db_path: Path) -> None:
    """Load a DataFrame into SQLite."""
    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)


def upload_file_to_blob(
    file_path: Path,
    container_name: str,
    blob_name: str,
    connection_string: Optional[str] = None,
    sas_url: Optional[str] = None,
) -> None:
    """Upload a local file to Azure Blob Storage."""
    if not file_path.exists():
        raise FileNotFoundError(f"File to upload not found: {file_path}")

    if sas_url:
        blob_client = BlobClient.from_blob_url(sas_url)
    elif connection_string:
        blob_client = BlobClient.from_connection_string(
            conn_str=connection_string,
            container_name=container_name,
            blob_name=blob_name,
        )
    else:
        raise ValueError(
            "Azure storage connection string or SAS URL must be provided for blob upload."
        )

    logger = logging.getLogger(__name__)
    try:
        with open(file_path, "rb") as data:
            blob_client.upload_blob(data, overwrite=True)
    except Exception as exc:
        logger.exception("Failed to upload %s to blob %s/%s: %s", file_path, container_name, blob_name, exc)
        raise
