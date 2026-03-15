# Logistics KPI Dashboard

A portfolio-ready analytics project focused on logistics performance monitoring. This project simulates shipment data, calculates operational KPIs, and produces dashboard-ready outputs that can be imported into Power BI or Tableau.

## Why this project matters
This project is highly relevant for Data Analyst roles in logistics, supply chain, operations, and e-commerce. It demonstrates:
- Python data cleaning and transformation
- KPI design for business stakeholders
- dashboard-ready dataset preparation
- business insight generation

## Business Questions
- What is the on-time delivery rate?
- Which carriers have the highest delay rates?
- Which destination countries generate the most exceptions?
- How do shipping costs vary by service level?
- Which warehouse has the best fulfillment performance?

## Dataset
Synthetic shipment-level data is generated with realistic fields:
- shipment_id
- order_date
- ship_date
- promised_delivery_date
- actual_delivery_date
- origin_warehouse
- destination_country
- carrier
- service_level
- shipping_cost_eur
- weight_kg
- order_value_eur
- exception_flag
- fulfillment_hours

## Tools Used
- Python
- pandas
- matplotlib
- openpyxl

## Project Structure
- `generate_data.py` → generates synthetic logistics data
- `analyze.py` → computes KPIs and exports dashboard tables
- `dashboard_spec.md` → suggested Power BI / Tableau layout
- `data/shipments.csv` → generated dataset
- `output/*.csv` → dashboard-ready KPI tables

## KPIs Calculated
- On-time delivery rate
- Average delay days
- Exception rate
- Average shipping cost
- Revenue by country
- Warehouse fulfillment time
- Carrier performance summary

## How to Run
```bash
python generate_data.py
python analyze.py
```

## Suggested Dashboard Pages
1. Executive Overview
2. Carrier Performance
3. Country / Region Analysis
4. Warehouse Operations

## Key Skills Demonstrated
- data cleaning
- KPI definition
- business analytics
- supply chain analysis
- dashboard preparation

## Sample Insights
- Standard service shipments show the highest average delay
- Some carriers trade lower cost for lower on-time performance
- Certain destination countries generate disproportionately high exceptions

## GitHub Tips
Pin this repository on your profile. Add screenshots from Power BI or Tableau after building the dashboard.
