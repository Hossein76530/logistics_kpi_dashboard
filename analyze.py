from pathlib import Path
import pandas as pd

Path("output").mkdir(exist_ok=True)
df = pd.read_csv("data/shipments.csv", parse_dates=["order_date", "ship_date", "promised_delivery_date", "actual_delivery_date"])

df["delay_days"] = (df["actual_delivery_date"] - df["promised_delivery_date"]).dt.days
df["on_time"] = (df["delay_days"] <= 0).astype(int)

overview = pd.DataFrame({
    "metric": [
        "shipments",
        "on_time_rate",
        "avg_delay_days",
        "exception_rate",
        "avg_shipping_cost_eur",
        "avg_order_value_eur",
    ],
    "value": [
        len(df),
        round(df["on_time"].mean(), 4),
        round(df["delay_days"].mean(), 2),
        round(df["exception_flag"].mean(), 4),
        round(df["shipping_cost_eur"].mean(), 2),
        round(df["order_value_eur"].mean(), 2),
    ],
})
carrier_perf = df.groupby("carrier", as_index=False).agg(
    shipments=("shipment_id", "count"),
    on_time_rate=("on_time", "mean"),
    avg_delay_days=("delay_days", "mean"),
    exception_rate=("exception_flag", "mean"),
    avg_cost_eur=("shipping_cost_eur", "mean"),
)
country_perf = df.groupby("destination_country", as_index=False).agg(
    shipments=("shipment_id", "count"),
    revenue_eur=("order_value_eur", "sum"),
    on_time_rate=("on_time", "mean"),
    exception_rate=("exception_flag", "mean"),
)
warehouse_perf = df.groupby("origin_warehouse", as_index=False).agg(
    shipments=("shipment_id", "count"),
    avg_fulfillment_hours=("fulfillment_hours", "mean"),
    on_time_rate=("on_time", "mean"),
)
monthly_perf = df.assign(month=df["order_date"].dt.to_period("M").astype(str)).groupby("month", as_index=False).agg(
    shipments=("shipment_id", "count"),
    on_time_rate=("on_time", "mean"),
    avg_delay_days=("delay_days", "mean"),
    avg_shipping_cost=("shipping_cost_eur", "mean"),
)

for name, table in {
    "overview": overview,
    "carrier_performance": carrier_perf,
    "country_performance": country_perf,
    "warehouse_performance": warehouse_perf,
    "monthly_performance": monthly_perf,
}.items():
    table.to_csv(f"output/{name}.csv", index=False)

print("Saved KPI tables to output/")
print("Top carriers by on-time rate:")
print(carrier_perf.sort_values("on_time_rate", ascending=False).head())
