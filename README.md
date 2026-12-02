# Olist E-commerce Analytics | Customers, Fulfillment, and Growth

I built a six-part analytics project using **99,441 orders from Olist**, a Brazilian online marketplace. I joined orders, customers, payments, products, sellers, and reviews in Python. I checked missing values and join grain, segmented customers, measured historical customer lifetime value, tested product associations, tracked orders from purchase to delivery, and built a monthly sales forecast. The analysis supports decisions about retention, fulfillment, merchandising, and capacity planning.

## Six analyses at a glance

| Analysis | What I built and found | Decision it supports |
| --- | --- | --- |
| [1. Data quality and marketplace exploration](notebooks/01_Olist_Notebook_Portfolio_Final.ipynb) | Checked table grain and missing timestamps, then compared customers, sellers, categories, payments, and geography. The highest-volume seller and highest-revenue seller were different. | Review sales volume and payment value together when evaluating sellers. |
| [2. Customer segmentation](notebooks/02_Olist_RFM_Analysis.ipynb) | Explored RFM scoring and verified an order-count and recency comparison for the chart below. **97.0%** of customers in the paid, delivered sample bought once. | Test a second-purchase offer for recent one-time buyers. |
| [3. Market basket analysis](notebooks/03_olist_market_basket_analysis.ipynb) | Tested category co-purchases with support and lift. About 99% of orders in the notebook contained one category, and the leading pair had lift below 1. | Require stronger evidence before investing in category-wide bundles. |
| [4. Historical customer lifetime value](notebooks/04_olist_customer_lifetime_value.ipynb) | Aggregated recorded payments by customer. The highest spending quartile accounted for **59.4%** of payments. | Evaluate high-spending customers alongside repeat purchasing when targeting retention. |
| [5. Fulfillment funnel and customer experience](notebooks/05_customer_funnel_analysis.ipynb) | Tracked four order milestones. **97.02%** of purchases reached delivery, with the largest step loss before shipment. Late orders scored **2.02 points lower** on average. | Investigate approved orders that never reach shipment and high-volume lanes with delivery delays. |
| [6. Sales trends and forecasting](notebooks/06_Olist_sales%2Bforecasting.ipynb) | Analyzed historical monthly payments and built an exploratory six-month Prophet projection from 21 months of history. | Use the projection as a planning scenario and compare it with actuals as they become available. |

## Findings and charts

### Customer segmentation

**97.0% bought once.** Of **93,357 customers** with a delivered, paid order, **2,801 bought at least twice**. These repeat buyers represented **3.0% of customers** and **5.6% of recorded payments**.

![Customer and payment shares for four Olist customer segments](charts/customer-segmentation.svg)

I grouped payments by order, joined to the stable customer ID, excluded one delivered order with no payment record, and counted distinct orders. The chart uses actual purchase counts and the median recency of 219 days. The RFM notebook explores quintile scores, where frequency ties can receive different ranks.

### Historical customer lifetime value

**The highest spending quartile accounted for 59.4% of recorded payments.** Mean historical value was **R$165.20** per customer, compared with a **R$107.78** median. I verified these values by summing payments for completed orders by stable customer ID and comparing quartiles. Historical value measures observed payments during the dataset window.

![Share of historical payments by customer spending quartile](charts/historical-customer-value.svg)

### Fulfillment funnel

**96,476 of 99,441 orders reached delivery.** The largest step loss was approval to shipment, with a **98.37%** step conversion. Carrier handoff to delivery averaged **8.91 days** of **12.15 days** in the cleaned timing sample. I checked milestone counts against the order timestamps and calculated timing separately on records with valid fulfillment timelines.

![Olist order funnel from purchase to delivery](charts/order-fulfillment-funnel.svg)

### Delivery and customer experience

**Late orders averaged 2.27/5 versus 4.29/5 for on-time or early orders.** The gap held after averaging repeated reviews within each order. In the cleaned timing sample, **6.85%** of orders were late. Rio de Janeiro recorded **1,492 late orders (12.22%)**, making it a starting point for investigation. Alagoas had a higher rate of **21.12%** on a smaller base of 393 orders.

![Average review score per order by delivery status](charts/delivery-review-scores.svg)

[View fulfillment stage timing](charts/fulfillment-timing.svg) · [View late orders by state](charts/late-orders-by-state.svg) · [Review the delivery verification code](analysis/verify_delivery.py)

### Sales trends and forecasting

**Monthly payments rose across the historical period used for modeling.** I removed incomplete reporting periods before fitting the exploratory Prophet projection. Use the forecast to frame capacity scenarios and track errors against later actuals.

![Original notebook chart of monthly revenue over time](images/revenue_trend.png)

## Data and method

- Used the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), covering orders placed from 2016 through 2018.
- Checked missing timestamps against order status and excluded records with missing or negative fulfillment durations from the timing analysis.
- Measured funnel stages using purchase, approval, carrier handoff, and delivery timestamps. Compared actual and estimated delivery dates using the notebook's whole-day calculation.
- Joined customer geography and reviews to the delivery sample. Counted each order once per translated product category in the category comparison.
- Treated the review gap as an observational association. Product mix, seller performance, and geography may also affect ratings.

## Run locally

Download the Olist CSVs and extract them into a `data/` folder beside `notebooks/`. From the repository root, install the dependencies and launch Jupyter from the notebook folder so the relative data paths resolve.

```bash
python -m pip install -r requirements.txt prophet
cd notebooks
jupyter notebook
```

**Abdulmajeed Abdulraheem** · Python, pandas, Jupyter, Matplotlib
