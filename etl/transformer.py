import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Transform raw sales data into summary metrics."""
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df["total"] = df["quantity"] * df["price"]

    summary = (
        df.groupby("category")
        .agg(
            total_sales=("total", "sum"),
            orders=("order_id", "nunique"),
            avg_price=("price", "mean"),
        )
        .reset_index()
        .sort_values("total_sales", ascending=False)
    )
    return summary
