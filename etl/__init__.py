"""Simple ETL package."""

from .azure_loader import load_to_azure
from .azure_sql_reader import read_from_azure_sql

__all__ = [
    "load_to_azure",
    "read_from_azure_sql",
]
