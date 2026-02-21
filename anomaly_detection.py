import time
from google.cloud import bigquery
import pandas as pd
from sklearn.ensemble import IsolationForest

client = bigquery.Client()

while True:

    query = """
    SELECT *
    FROM `cloud-ai-monitoring.metrics_dataset.cloud_metrics`
    ORDER BY timestamp DESC
    LIMIT 50
    """

    df = client.query(query).to_dataframe()

    features = df[['cpu_usage','memory_usage','request_count','estimated_cost']]

    model = IsolationForest(contamination=0.1)

    df['anomaly'] = model.fit_predict(features)

    df['anomaly'] = df['anomaly'].map({
        1:"NORMAL",
        -1:"ANOMALY"
    })

    anomalies = df[df['anomaly']=="ANOMALY"]

    if len(anomalies) > 0:
        print("ALERT! Anomaly detected")
        print(anomalies[['service_name','cpu_usage','estimated_cost']])

    time.sleep(10)