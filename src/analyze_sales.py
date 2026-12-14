"""
Sales Performance Capstone
Run from the project root:
    python src/analyze_sales.py
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw_sales_data.xlsx"
OUTPUT_DIR = ROOT / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"
REPORT_DIR = ROOT / "reports"

OUTPUT_DIR.mkdir(exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)


def load_data(path: Path) -> pd.DataFrame:
    """Read the Excel workbook and standardize column names."""
    df = pd.read_excel(path)
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply transparent, conservative cleaning rules."""
    cleaned = df.copy()

    # Parse dates and standardize text fields.
    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    for col in ["segment", "country", "product", "discount_band", "month_name"]:
        cleaned[col] = cleaned[col].astype("string").str.strip()

    # Keep missing discount categories visible rather than guessing a value.
    cleaned["discount_band"] = cleaned["discount_band"].fillna("Not Specified")

    # Convert numeric columns safely.
    numeric_cols = [
        "units_sold", "manufacturing_price", "sale_price", "gross_sales",
        "discounts", "sales", "cogs", "profit", "month_number", "year"
    ]
    for col in numeric_cols:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")

    # Remove exact duplicate records and rows missing essential analysis fields.
    cleaned = cleaned.drop_duplicates()
    essential = ["date", "segment", "country", "product", "sales", "profit", "units_sold"]
    cleaned = cleaned.dropna(subset=essential)

    # Derived metrics.
    cleaned["profit_margin_pct"] = (
        cleaned["profit"].div(cleaned["sales"].where(cleaned["sales"] != 0)).mul(100)
    )
    cleaned["discount_rate_pct"] = (
        cleaned["discounts"].div(cleaned["gross_sales"].where(cleaned["gross_sales"] != 0)).mul(100)
    )
    cleaned["year_month"] = cleaned["date"].dt.to_period("M").astype(str)

    # Explicitly preserve negative profit: it represents a loss, not bad data.
    return cleaned


def save_summaries(df: pd.DataFrame) -> None:
    """Export aggregate tables for Excel and Power BI."""
    summaries = {
        "sales_by_segment.csv": ["segment"],
        "sales_by_country.csv": ["country"],
        "sales_by_product.csv": ["product"],
        "sales_by_discount_band.csv": ["discount_band"],
        "monthly_sales.csv": ["year_month"],
        "sales_by_year.csv": ["year"],
    }
    for filename, group_cols in summaries.items():
        table = (
            df.groupby(group_cols, dropna=False)
            .agg(
                orders_or_records=("sales", "size"),
                units_sold=("units_sold", "sum"),
                gross_sales=("gross_sales", "sum"),
                discounts=("discounts", "sum"),
                sales=("sales", "sum"),
                cogs=("cogs", "sum"),
                profit=("profit", "sum"),
            )
            .reset_index()
        )
        table["profit_margin_pct"] = table["profit"].div(
            table["sales"].where(table["sales"] != 0)
        ).mul(100)
        table.to_csv(OUTPUT_DIR / filename, index=False)

    df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)


def make_charts(df: pd.DataFrame) -> None:
    """Create stakeholder-friendly charts."""
    sns.set_theme(style="whitegrid")

    monthly = df.groupby("year_month", as_index=False)["sales"].sum()
    plt.figure(figsize=(11, 5))
    sns.lineplot(data=monthly, x="year_month", y="sales", marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "monthly_sales_trend.png", dpi=160)
    plt.close()

    segment = df.groupby("segment", as_index=False)[["sales", "profit"]].sum()
    segment_long = segment.melt(id_vars="segment", var_name="metric", value_name="amount")
    plt.figure(figsize=(10, 5))
    sns.barplot(data=segment_long, x="segment", y="amount", hue="metric")
    plt.title("Sales and Profit by Customer Segment")
    plt.xlabel("Segment")
    plt.ylabel("Amount")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "segment_sales_profit.png", dpi=160)
    plt.close()

    country = df.groupby("country", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(data=country, x="sales", y="country", color="steelblue")
    plt.title("Sales by Country")
    plt.xlabel("Sales")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "sales_by_country.png", dpi=160)
    plt.close()

    product = df.groupby("product", as_index=False)["profit"].sum().sort_values("profit", ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(data=product, x="profit", y="product", color="steelblue")
    plt.title("Profit by Product")
    plt.xlabel("Profit")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "profit_by_product.png", dpi=160)
    plt.close()


def write_stakeholder_summary(df: pd.DataFrame, original_rows: int) -> None:
    total_sales = df["sales"].sum()
    total_profit = df["profit"].sum()
    margin = total_profit / total_sales * 100 if total_sales else 0
    total_units = df["units_sold"].sum()
    top_segment = df.groupby("segment")["sales"].sum().idxmax()
    top_country = df.groupby("country")["sales"].sum().idxmax()
    top_product = df.groupby("product")["sales"].sum().idxmax()
    loss_records = int((df["profit"] < 0).sum())
    missing_discount = int((df["discount_band"] == "Not Specified").sum())

    summary = f"""# Stakeholder Summary — Sales Performance

## Executive overview
The workbook contains {original_rows:,} source records. After removing exact duplicates
and rows missing essential analysis fields, {len(df):,} records remain.

- **Total sales:** {total_sales:,.2f}
- **Total profit:** {total_profit:,.2f}
- **Overall profit margin:** {margin:.2f}%
- **Units sold:** {total_units:,.0f}

## Key findings
1. **Leading segment by sales:** {top_segment}.
2. **Leading country by sales:** {top_country}.
3. **Leading product by sales:** {top_product}.
4. **Loss-making records:** {loss_records:,} records have negative profit and are retained
   because losses are meaningful business outcomes.
5. **Discount band not specified:** {missing_discount:,} records have no discount-band
   label. These are classified as `Not Specified`, not guessed.

## Recommendations for discussion
- Review the profitability of individual customer segments, especially any segment
  with negative aggregate profit, before prioritizing revenue growth alone.
- Investigate loss-making transactions to understand their segment, product, country,
  and discount characteristics.
- Review discounting practices by discount band and compare sales growth with profit
  margin, not just gross sales.
- Confirm the missing discount-band labels with the source-data owner before using
  discount-band comparisons for operational decisions.

## Data and methodology notes
- Column names were standardized (including removal of the leading space in `Sales`).
- Dates and numeric fields were parsed into appropriate data types.
- Exact duplicate rows were removed.
- Missing discount-band labels were retained as `Not Specified`.
- Negative profit values were retained as valid loss observations.
- Profit margin is calculated as total profit divided by total sales for the dataset.

## Files
See `outputs/` for the cleaned dataset, Power BI-ready aggregate CSV files, and charts.
"""
    (REPORT_DIR / "stakeholder_summary.md").write_text(summary, encoding="utf-8")


def main() -> None:
    raw = load_data(RAW_FILE)
    original_rows = len(raw)
    cleaned = clean_data(raw)
    save_summaries(cleaned)
    make_charts(cleaned)
    write_stakeholder_summary(cleaned, original_rows)

    print(f"Original rows: {original_rows}")
    print(f"Final cleaned rows: {len(cleaned)}")
    print(f"Exact duplicates removed: {raw.duplicated().sum()}")
    print(f"Missing discount bands labelled 'Not Specified': {(cleaned['discount_band'] == 'Not Specified').sum()}")
    print(f"Total sales: {cleaned['sales'].sum():,.2f}")
    print(f"Total profit: {cleaned['profit'].sum():,.2f}")
    print(f"Outputs saved in: {OUTPUT_DIR}")
    print(f"Charts saved in: {FIGURE_DIR}")


if __name__ == "__main__":
    main()
