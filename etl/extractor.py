import pandas as pd
from pathlib import Path


def extract(source: Path) -> pd.DataFrame:
    """Extract data from a CSV source file."""
    if not source.exists():
        raise FileNotFoundError(f"Source file not found: {source}")

    df = pd.read_csv(source)
    return df
