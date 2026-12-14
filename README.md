# Sales Performance Analysis — End-to-End Capstone

A beginner-friendly Python capstone using the supplied Excel sales dataset. It demonstrates data cleaning, exploratory analysis, business metrics, visualizations, and export files that can be used in Excel or Power BI.

## Business question
How do sales and profit vary by customer segment, country, product, discount band, and month, and what should stakeholders investigate to improve business performance?

## Tools
- Python
- Pandas and openpyxl
- Matplotlib and Seaborn
- Excel / Power BI (for the dashboard stage)
- Git and GitHub

## Project structure
```text
sales_performance_capstone/
├── data/
│   └── raw_sales_data.xlsx
├── src/
│   └── analyze_sales.py
├── outputs/
│   ├── cleaned_sales_data.csv
│   ├── sales_by_segment.csv
│   ├── sales_by_country.csv
│   ├── sales_by_product.csv
│   ├── sales_by_discount_band.csv
│   ├── monthly_sales.csv
│   ├── sales_by_year.csv
│   └── figures/
├── reports/
│   └── stakeholder_summary.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Run in VS Code (Windows)
1. Extract the ZIP file.
2. Open the `sales_performance_capstone` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   ```
5. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```
6. Run the analysis:
   ```cmd
   python src\analyze_sales.py
   ```

The script creates cleaned CSV files, aggregate tables, four charts, and a stakeholder summary.

## Cleaning decisions
- Standardizes column names and removes the leading space from the original `Sales` heading.
- Parses dates and numeric columns.
- Removes exact duplicate rows.
- Removes rows missing essential fields used for analysis.
- Keeps missing discount-band values as `Not Specified` rather than inventing labels.
- Keeps negative profit values because they represent potentially meaningful losses.
- Creates `profit_margin_pct`, `discount_rate_pct`, and `year_month`.

## Suggested Power BI dashboard
Import `outputs/cleaned_sales_data.csv` and build:
- KPI cards: Sales, Profit, Profit Margin %, Units Sold
- Line chart: Sales by `year_month`
- Bar chart: Sales and Profit by Segment
- Bar chart: Sales by Country
- Bar chart: Profit by Product
- Slicers: Year, Country, Segment, Product, Discount Band

Suggested measures:
```DAX
Total Sales = SUM(cleaned_sales_data[sales])
Total Profit = SUM(cleaned_sales_data[profit])
Total Units = SUM(cleaned_sales_data[units_sold])
Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)
```

## Stakeholder deliverable
Read `reports/stakeholder_summary.md` for a generated summary of key metrics, findings, recommendations, and methodology notes.

## GitHub upload
Create a new GitHub repository named `sales-performance-analysis`. In the VS Code terminal, from this project folder:
```bash
git init
git add .
git commit -m "Build sales performance analysis capstone"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sales-performance-analysis.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.

## Important
This project performs the Python analysis and prepares Power BI-ready files. The actual interactive Power BI dashboard is a separate step to complete in Power BI Desktop.
