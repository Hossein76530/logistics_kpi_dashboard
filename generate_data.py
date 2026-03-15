import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd

random.seed(42)
N = 2500
start_date = datetime(2024, 1, 1)
warehouses = ["Berlin", "Leipzig", "Hamburg", "Frankfurt"]
countries = ["Germany", "France", "Netherlands", "Italy", "Spain", "Poland", "Austria", "Belgium"]
carriers = ["DHL", "DPD", "UPS", "Hermes"]
service_levels = ["Standard", "Express", "Economy"]

rows = []
for i in range(1, N + 1):
    order_date = start_date + timedelta(days=random.randint(0, 364))
    fulfillment_hours = max(2, int(random.gauss(14, 6)))
    ship_date = order_date + timedelta(hours=fulfillment_hours)
    carrier = random.choice(carriers)
    service = random.choices(service_levels, weights=[0.55, 0.25, 0.20])[0]
    transit_days_base = {"Express": 2, "Standard": 4, "Economy": 6}[service]
    promised = ship_date + timedelta(days=transit_days_base)
    delay = int(round(random.gauss(0.6 if service == 'Economy' else 0.2, 1.8)))
    delay = max(-1, delay)
    actual = promised + timedelta(days=delay)
    exception_flag = 1 if random.random() < 0.09 + (0.04 if delay > 1 else 0) else 0
    weight = round(max(0.2, random.gauss(3.8, 2.0)), 2)
    order_value = round(max(12, random.gauss(110, 60)), 2)
    shipping_cost = round(
        3.5 + weight * 0.9 + {"Express": 5, "Standard": 2.5, "Economy": 1.5}[service] + random.random() * 4,
        2,
    )
    rows.append(
        {
            "shipment_id": f"SHP{i:05d}",
            "order_date": order_date,
            "ship_date": ship_date,
            "promised_delivery_date": promised,
            "actual_delivery_date": actual,
            "origin_warehouse": random.choice(warehouses),
            "destination_country": random.choice(countries),
            "carrier": carrier,
            "service_level": service,
            "shipping_cost_eur": shipping_cost,
            "weight_kg": weight,
            "order_value_eur": order_value,
            "exception_flag": exception_flag,
            "fulfillment_hours": fulfillment_hours,
        }
    )

df = pd.DataFrame(rows)
Path("data").mkdir(exist_ok=True)
df.to_csv("data/shipments.csv", index=False)
print("Saved data/shipments.csv with", len(df), "rows")
