# Power BI Dashboard Guide

1. Run the Python script first.
2. Open Power BI Desktop.
3. Choose **Get data → Text/CSV**.
4. Import `outputs/cleaned_sales_data.csv`.
5. Add four Card visuals using Sales, Profit, Units Sold, and Profit Margin %.
6. Add a line chart: Axis = `year_month`, Values = `sales`.
7. Add a clustered bar chart: Axis = `segment`, Values = `sales` and `profit`.
8. Add a bar chart: Axis = `country`, Values = `sales`.
9. Add a bar chart: Axis = `product`, Values = `profit`.
10. Add slicers for `year`, `country`, `segment`, `product`, and `discount_band`.

## Suggested DAX measures
```DAX
Total Sales = SUM(cleaned_sales_data[sales])
Total Profit = SUM(cleaned_sales_data[profit])
Total Units = SUM(cleaned_sales_data[units_sold])
Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)
```

Use currency formatting appropriate to the source dataset if its currency is confirmed. The workbook itself does not identify a currency symbol, so do not assume one.
