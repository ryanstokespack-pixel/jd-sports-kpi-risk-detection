# JD Sports KPI Risk Detection
### Behavioural Anomaly Detection Framework for Retail Loss Prevention

**MSc Business Analytics — Bayes Business School | Ryan Stokes-Pack**

---

## Project Overview

This project investigates whether behavioural indicators embedded in retail store KPI data can serve as early warning signals for loss risk — before losses are directly observed.

The central argument is that shrinkage is not primarily a logistics problem but a behavioural one. Drawing on the fraud triangle, routine activity theory, and consumer psychology, a multi-signal anomaly detection framework is built and applied to a documented synthetic dataset modelled on realistic JD Sports store KPIs.

**Research Question:** Can combinations of KPI anomalies — transaction void rate spikes, return rate deviations, GVOC dips, attachment rate drops — serve as statistically detectable behavioural precursors to inventory loss?

---

## Model Performance

| Metric | Value |
|--------|-------|
| Precision | 65.8% |
| Recall | 100% |
| F1 Score | 0.79 |
| False Positives | 27 |
| False Negatives | 0 |

The model is tuned toward high recall — in a loss prevention context, missing a real risk event is more costly than investigating a false alarm.

---

## KPI Signals Used

| Signal | Weight | Behavioural Interpretation |
|--------|--------|---------------------------|
| Transaction void rate | 28% | Elevated voids suggest till manipulation |
| Return rate by SKU | 22% | Spikes may indicate receipt fraud |
| Basket size distribution | 18% | Unusual patterns may indicate scan avoidance |
| GVOC satisfaction score | 14% | Dips signal understaffing — a guardianship risk factor |
| MPOS/Kiosk utilisation | 11% | Drop flags shift toward cash transactions |
| Attachment rate | 7% | Corroborating signal for operational anomalies |

---

## Files

| File | Description |
|------|-------------|
| `generate_data.py` | Generates synthetic store KPI dataset (12 stores × 52 weeks) |
| `anomaly_model.py` | Z-score anomaly detection model with precision/recall evaluation |
| `charts.py` | Produces visualisation outputs |
| `kpi_scored.csv` | Full scored dataset with risk flags |

---

## Dashboard

Interactive Tableau dashboard: [View on Tableau Public](https://public.tableau.com/app/profile/ryan.stokes.pack/viz/JDSportsKPIRiskDetection/Dashboard1?publish=yes)

---

## Theoretical Framework

- **Fraud Triangle (Cressey, 1953)** — identifies pressure, opportunity, and rationalisation as preconditions for internal fraud
- **Routine Activity Theory (Cohen & Felson, 1979)** — crime requires motivated offender, suitable target, and absent guardian
- **Goodhart's Law** — KPI gaming as an operational risk signal in its own right

---

## Data Note

The dataset is synthetic by design. Parameters are modelled on realistic retail KPI benchmarks and fully documented in the code. This reflects standard practice in risk modelling, where frameworks are developed on simulated data before live deployment.
