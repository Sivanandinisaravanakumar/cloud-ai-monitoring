import pandas as pd
import random
import time
import os
from datetime import datetime, UTC

FILE = "realtime_data.csv"

print("Starting real-time data generator...")

# Create file with header if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=[
        "timestamp",
        "service_name",
        "cpu_usage",
        "memory_usage",
        "request_count",
        "estimated_cost"
    ])
    df.to_csv(FILE, index=False)

while True:

    row = {
        "timestamp": datetime.now(UTC),
        "service_name": random.choice([
            "payment-service",
            "login-service",
            "recommendation-service"
        ]),
        "cpu_usage": random.uniform(10, 95),
        "memory_usage": random.uniform(10, 90),
        "request_count": random.randint(100, 5000),
        "estimated_cost": random.uniform(5, 150)
    }

    df = pd.DataFrame([row])

    df.to_csv(
        FILE,
        mode="a",
        header=False,
        index=False
    )

    print("Generated:", row)

    time.sleep(5)