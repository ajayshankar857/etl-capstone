import pandas as pd
from sqlalchemy import create_engine


def read_from_azure_sql(connection_string: str, query: str) -> pd.DataFrame:
    """Read data from Azure SQL Database into a pandas DataFrame."""
    engine = create_engine(connection_string)
    with engine.connect() as connection:
        df = pd.read_sql(query, connection)
    return df
