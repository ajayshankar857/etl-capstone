from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def create_report(summary: pd.DataFrame, report_dir: Path) -> Path:
    """Create an HTML report with a chart and summary table."""
    report_dir.mkdir(parents=True, exist_ok=True)
    report_file = report_dir / "report.html"

    # Create main sales chart
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(summary["category"], summary["total_sales"], color="#4C72B0")
    ax.set_title("Total Sales by Category")
    ax.set_ylabel("Sales")
    ax.set_xlabel("Category")
    plt.tight_layout()
    chart_path = report_dir / "sales_by_category.png"
    fig.savefig(chart_path)
    plt.close(fig)

    # Create amount distribution histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(summary["avg_price"], bins=10, color="#4C72B0", edgecolor="black")
    ax.set_title("Amount distribution")
    ax.set_ylabel("Frequency")
    ax.set_xlabel("Price Range")
    plt.tight_layout()
    summary_path = report_dir / "summary.png"
    fig.savefig(summary_path)
    plt.close(fig)

    html_table = summary.to_html(index=False, float_format="{:.2f}".format)
    html = f"""
    <html>
      <head>
        <meta charset=\"utf-8\" />
        <title>ETL Report</title>
      </head>
      <body>
        <h1>ETL Summary Report</h1>
        <p>Report generated from SQLite-loaded sales data.</p>
        <img src=\"{chart_path.name}\" alt=\"Sales chart\" style=\"max-width:700px;\" />
        <img src=\"{summary_path.name}\" alt=\"Amount distribution\" style=\"max-width:700px;\" />
        {html_table}
      </body>
    </html>
    """

    report_file.write_text(html, encoding="utf-8")
    return report_file
