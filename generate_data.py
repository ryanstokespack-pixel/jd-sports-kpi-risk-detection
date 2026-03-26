import pandas as pd
import numpy as np

np.random.seed(42)

stores = [f"Store_{i:02d}" for i in range(1, 13)]
weeks = pd.date_range(start="2024-01-01", periods=52, freq="W")

rows = []

for store in stores:
    for week in weeks:

        void_rate        = np.random.normal(0.03, 0.005)
        return_rate      = np.random.normal(0.08, 0.01)
        basket_size      = np.random.normal(65, 8)
        gvoc             = np.random.normal(0.88, 0.04)
        mpos_util        = np.random.normal(0.72, 0.06)
        attachment_rate  = np.random.normal(0.21, 0.03)

        is_anomaly = 0
        if np.random.rand() < 0.08:
            is_anomaly = 1
            void_rate       += np.random.uniform(0.01, 0.04)
            return_rate     += np.random.uniform(0.02, 0.06)
            basket_size     -= np.random.uniform(3, 10)
            gvoc            -= np.random.uniform(0.02, 0.07)
            mpos_util       -= np.random.uniform(0.04, 0.09)
            attachment_rate -= np.random.uniform(0.02, 0.05)

        rows.append({
            "store":           store,
            "week":            week,
            "void_rate":       round(max(void_rate, 0), 4),
            "return_rate":     round(max(return_rate, 0), 4),
            "basket_size":     round(max(basket_size, 10), 2),
            "gvoc":            round(min(max(gvoc, 0), 1), 4),
            "mpos_util":       round(min(max(mpos_util, 0), 1), 4),
            "attachment_rate": round(min(max(attachment_rate, 0), 1), 4),
            "is_anomaly":      is_anomaly
        })

df = pd.DataFrame(rows)
df.to_csv("kpi_data.csv", index=False)
print(f"Done. {len(df)} rows generated. {df['is_anomaly'].sum()} anomalies injected.")