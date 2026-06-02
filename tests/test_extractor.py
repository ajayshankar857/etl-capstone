from pathlib import Path
import pandas as pd
from etl.extractor import extract


def test_extract_reads_csv(tmp_path):
    src = tmp_path / "data.csv"
    src.write_text("order_id,date,product,category,quantity,price\n1,2026-01-01,A,Cat,1,10.0\n")
    df = extract(src)
    assert isinstance(df, pd.DataFrame)
    assert df.shape[0] == 1
    assert "order_id" in df.columns
