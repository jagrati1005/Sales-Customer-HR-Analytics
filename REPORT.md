# Superstore: Revenue, Profit and Customer Analysis (2015-2018)

## Business question
Sales are growing. Where is profit leaking, and which customers need attention?

## Data preparation
The raw file had 10,800 rows. Removing duplicate and blank rows left 9,994 rows. Dates were converted and a Year column added.

## Findings
**Growth.** Total sales 2.30M, profit 286K (12.5% margin). Sales dipped about 3% in 2016, then grew to 733K in 2018 (+20% on 2017).
![Yearly](charts/01_yearly.png)

**Seasonality.** September, November and December are the strongest months; January and February are the weakest.
![Season](charts/02_seasonality.png)

**Product leakage.** Tables lost about 17.7K, Bookcases 3.5K and Supplies 1.2K. Furniture sells 742K but earns only 18K.
![Subcategory](charts/03_subcategory.png)

**Discounts.** Lines discounted above 20% (1,393 lines) lost about 135K in total; the rest earned 422K. This is a strong association, not proof that discount alone causes the loss.
![Discount](charts/04_discount.png)

**Regions and segments.** West and East lead in profit; Central is weak relative to its sales. Consumer is the largest segment.
![Region](charts/05_region.png)
![Segment](charts/06_segment.png)

**Customers.** 98% of customers ordered more than once, and the top 20% bring 48% of sales. RFM (Recency, Frequency, Monetary) scoring shows:
- Champions: 176 customers, about 35% of sales.
- Valuable but at risk (no recent purchase): 166 customers, about 34% of sales.
![RFM](charts/07_rfm.png)

## Recommendations
1. Require approval for discounts above 20%, and track margin after the change.
2. Review pricing and discounting for Tables and Bookcases.
3. Run a win-back campaign for the valuable at-risk customers.
4. Give Champions early access or loyalty rewards.
5. Plan stock and staffing for September to December; use offers in January and February.

## Limitations
Public sample data with no cost breakdown, marketing data or return reasons, so the "why" explanations are hypotheses to test.
