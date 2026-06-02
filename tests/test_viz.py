from pathlib import Path
import pandas as pd
from etl.viz import create_report


def test_create_report_writes_files(tmp_path):
    summary = pd.DataFrame({
        "category": ["A", "B"],
        "total_sales": [100, 50],
        "orders": [1, 1],
        "avg_price": [100.0, 50.0],
    })
    report_dir = tmp_path / "reports"
    report_file = create_report(summary, report_dir)
    assert report_file.exists()
    assert (report_dir / "sales_by_category.png").exists()
    assert (report_dir / "summary.png").exists()
