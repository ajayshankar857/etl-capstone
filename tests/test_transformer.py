import pandas as pd
from etl.transformer import transform


def test_transform_computes_summary():
    data = {
        "order_id": [1, 2],
        "date": ["2026-01-01", "2026-01-02"],
        "product": ["A", "B"],
        "category": ["X", "X"],
        "quantity": [1, 2],
        "price": [10.0, 5.0],
    }
    df = pd.DataFrame(data)
    summary = transform(df)
    assert "total_sales" in summary.columns
    assert summary.loc[summary["category"] == "X", "orders"].iloc[0] == 2
