# Olist E-commerce Delivery & Customer Experience Analysis

**Late deliveries averaged 2.27 out of 5 in customer reviews, compared with 4.29 for on-time or early deliveries.** I analyzed roughly 99,000 Brazilian marketplace orders to identify where fulfillment slows down and where operations teams could investigate delivery delays first.

[Open the fulfillment analysis](notebooks/05_customer_funnel_analysis.ipynb) · [Review the data quality checks](notebooks/01_Olist_Notebook_Portfolio_Final.ipynb)

## Business question

Where should an e-commerce operations team focus to improve on-time delivery and customer experience?

## Key findings

| Metric | Result | Operational implication |
| --- | --- | --- |
| Purchase-to-delivery conversion | **97.02%** (96,476 of 99,441 orders) | Approval-to-shipment had the lowest step conversion at 98.37%, making it a starting point for investigating funnel drop-off. |
| Time from carrier handoff to delivery | **8.91 days on average** out of 12.15 days from purchase to delivery in the cleaned sample | The carrier-to-customer stage accounted for about 73% of measured fulfillment time. |
| Late deliveries | **6.85%** (6,510 of 95,088 orders in the cleaned timing sample) | Track late-order count alongside late rate to identify where a change would affect the most customers. |
| Average review score by delivery status | **2.27/5 late vs. 4.29/5 on-time or early** | Late delivery was associated with a 2.02-point review gap. The gap held after averaging repeated reviews within each order. |

**Where to start:** Rio de Janeiro had **1,492 late orders out of 12,213 (12.22%)**. Alagoas had a higher late rate **(21.12%)** across a smaller sample, with **83 late orders out of 393**. Start with high-volume lanes in Rio de Janeiro to investigate the largest opportunity in this comparison. Review higher-rate, lower-volume states separately to understand where service is least reliable.

## Charts and verification

**Fulfillment timing.** Carrier handoff to delivery averaged **8.91 whole days**, the longest measured stage.

![Average time by fulfillment stage](charts/fulfillment-timing.svg)

**Review scores.** Giving each reviewed order one score yielded **2.27/5 across 6,357 late orders** and **4.29/5 across 88,092 on-time or early orders**. The **2.02-point gap** is an observed association.

![Average review score per order by delivery status](charts/delivery-review-scores.svg)

**Regional priorities.** Rio de Janeiro had **1,492 late orders**, compared with **83 in Alagoas**, despite Alagoas having the higher late rate. Use volume and rate together to prioritize investigation.

![Top five states by number of late orders](charts/late-orders-by-state.svg)

The [commented verification script](analysis/verify_delivery.py) checks order uniqueness, applies the notebook’s whole-day timing rules, and validates joins before generating these charts. With the dependencies and CSVs under `data/`, run `python analysis/verify_delivery.py` from the repository root.

## Customer segmentation

**97.0% of customers bought once.** Of the 93,357 customers with a delivered, paid order, 2,801 bought at least twice. Repeat buyers made up 3.0% of customers and accounted for 5.6% of recorded payments.

![Olist customer segments showing customer share and payment share](charts/customer-segmentation.svg)

I summed payment records by order, joined orders to the stable customer ID, and counted distinct delivered orders per customer. I excluded one delivered order with no payment record. I split customers by actual order count and used the median recency of 219 days to distinguish recent buyers from older buyers. Payment share shows the value represented by each group. The [original RFM notebook](notebooks/02_Olist_RFM_Analysis.ipynb) explores a separate quintile-based method.

**Action to test.** Start with a second-purchase campaign for recent one-time buyers. Measure repeat purchases against a holdout group before expanding it.

## Data and method

- Used the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), covering orders placed from 2016 through 2018.
- Checked missing timestamps against order status and excluded records with missing or negative fulfillment durations from the timing analysis.
- Measured funnel stages using purchase, approval, carrier handoff, and delivery timestamps. Compared actual and estimated delivery dates using the notebook's whole-day calculation.
- Joined customer geography and reviews to the delivery sample. Counted each order once per translated product category in the category comparison.
- Treated the review gap as an observational association. Product mix, seller performance, and geography may also affect ratings.

## Explore the notebooks

| Notebook | What it covers |
| --- | --- |
| [Fulfillment and delivery experience](notebooks/05_customer_funnel_analysis.ipynb) | Order funnel, stage timing, delivery reliability, review scores, and geographic differences |
| [Data quality and exploratory analysis](notebooks/01_Olist_Notebook_Portfolio_Final.ipynb) | Missing timestamps, table grain, join validation, and seller and customer patterns |
| [RFM segmentation](notebooks/02_Olist_RFM_Analysis.ipynb) | Customer groups based on recency, frequency, and monetary value |
| [Market basket analysis](notebooks/03_olist_market_basket_analysis.ipynb) | Category-level product associations |
| [Historical customer value](notebooks/04_olist_customer_lifetime_value.ipynb) | Observed customer payments and value concentration |
| [Sales trends and forecasting](notebooks/06_Olist_sales%2Bforecasting.ipynb) | Monthly payment trends and an exploratory six-month Prophet projection built on 21 months of history |

## Run locally

Download the Olist CSVs and extract them into a `data/` folder beside `notebooks/`. From the repository root, install the dependencies and launch Jupyter from the notebook folder so the relative data paths resolve.

```bash
python -m pip install -r requirements.txt prophet
cd notebooks
jupyter notebook
```

**Abdulmajeed Abdulraheem** · Python, pandas, Jupyter, Matplotlib
