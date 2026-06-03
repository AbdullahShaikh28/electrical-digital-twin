# Architecture

VoltMind Digital Twin follows a modular Streamlit architecture. The UI pages are intentionally thin: they load data, call domain services, and render reusable components.

## Layers

### Presentation

- `app.py`
- `pages/00_Asset_Portfolio.py`
- `pages/*.py`
- `components/layout.py`
- `components/kpi.py`

Presentation modules handle page composition, styling, KPI cards, filters, and Streamlit controls.
The asset portfolio landing page is the default route and is designed to scale into a multi-asset selector before users enter a specific asset workspace.

### Domain and Analytics

- `utils/health.py`
- `utils/digital_twin.py`
- `utils/recommendations.py`
- `utils/analytics.py`

These modules contain the business logic for health scoring, state modeling, load calculations, insight generation, and operator recommendations.

### Machine Learning

- `utils/anomaly.py`
- `utils/forecasting.py`

The anomaly center trains an Isolation Forest on telemetry features. The predictive maintenance center trains random forest regressors with time, seasonal, lag, and rolling-average features.

### Data Access

- `utils/data_loader.py`

The loader reads the expected archive from `data/raw/` when available. If no file is present, it generates realistic transformer telemetry so the platform remains runnable immediately.

### Reporting

- `utils/reports.py`

Report generation is isolated from the UI and returns bytes or text for Streamlit download controls.

## Digital Twin State Model

The digital twin maintains:

- Current state: latest operating window
- Historical state: baseline operating period
- Future state: projected near-term health condition

Each state includes health score, load, voltage, current, and condition category.

## Health Score Formula

The health score is a weighted combination:

- Voltage Stability: 25%
- Load Factor: 22%
- Power Quality: 20%
- Consumption Stability: 18%
- Operational Consistency: 15%

Condition bands:

- 90-100: Healthy
- 70-89: Warning
- Below 70: Critical

## Operational Flow

```mermaid
flowchart LR
  A["Telemetry Source"] --> B["Data Loader"]
  B --> C["Feature Engineering"]
  C --> D["Health Engine"]
  C --> E["Anomaly Model"]
  C --> F["Forecasting Model"]
  D --> G["Digital Twin"]
  E --> H["Risk Events"]
  F --> I["Future State"]
  G --> J["Dashboards and Reports"]
  H --> J
  I --> J
```

## Production Extension Points

- Replace synthetic fallback with a message bus or historian connector
- Persist model artifacts in `models/` with Joblib
- Add authentication and organization-level tenancy
- Schedule batch report generation
- Connect recommendations to work-order systems
