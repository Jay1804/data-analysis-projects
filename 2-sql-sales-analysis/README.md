# SQL Sales Analysis

**Live:** https://dataproacademy.tech/projects/sql-analysis

**Problem:** managers ask which regions met target, which customers matter most and where profit comes from.

**Skills:** joins, CTEs, RANK, LAG, running totals, CASE.

## Run it
```
sqlite3 sales.db < setup.sql
sqlite3 -header -column sales.db < analysis.sql
```

## Questions and findings
1. **How much does each region sell, and what share of the total is it?** South leads with 27% and West trails with 22.5%. No region dominates, so growth has to come from all four.
2. **Which product earns the most in each category?** Laptop, Desk and Pen Set lead their categories. Laptop alone is ₹40.7 lakh of ₹83.4 lakh.
3. **How does revenue change month to month?** Revenue swings sharply, from a 231.5% rise in February to a 64.7% fall in March. One month should not be read as a trend.
4. **Which customers bring in most of the revenue?** The top five customers give 64.7% of revenue. Losing even one of them would be noticeable.
5. **What is the profit and margin by supplier?** Zenith brings the most profit but the lowest margin (20.6%). Orbit has the highest margin (43.3%) on very small sales.
6. **Which regions reached their sales target?** North and East met their targets. South sold the most but still missed, because its target is the highest.
7. **How are orders spread across value bands?** 48 orders of ₹50,000 and above make ₹65.9 lakh, about 79% of revenue. 66 small orders add under 1%.

The sales data is made-up sample data.
