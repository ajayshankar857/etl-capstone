from azure.storage.blob import BlobServiceClient
from io import StringIO
import pandas as pd


def load_to_azure(
    df: pd.DataFrame,
    connection_string: str,
    container_name: str,
    blob_name: str = "data.csv",
) -> None:
    """Upload a pandas DataFrame as CSV to Azure Blob Storage."""
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_data = csv_buffer.getvalue().encode("utf-8")

    client = BlobServiceClient.from_connection_string(connection_string)
    container_client = client.get_container_client(container_name)
    blob_client = container_client.get_blob_client(blob_name)
    blob_client.upload_blob(csv_data, overwrite=True)

    print(f"Data uploaded to Azure: {container_name}/{blob_name}")
