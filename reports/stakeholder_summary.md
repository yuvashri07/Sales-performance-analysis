# Stakeholder Summary — Sales Performance

## Executive overview
The workbook contains 700 source records. After removing exact duplicates
and rows missing essential analysis fields, 700 records remain.

- **Total sales:** 118,726,350.26
- **Total profit:** 16,893,702.26
- **Overall profit margin:** 14.23%
- **Units sold:** 1,125,806

## Key findings
1. **Leading segment by sales:** Government.
2. **Leading country by sales:** United States of America.
3. **Leading product by sales:** Paseo.
4. **Loss-making records:** 58 records have negative profit and are retained
   because losses are meaningful business outcomes.
5. **Discount band not specified:** 53 records have no discount-band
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
