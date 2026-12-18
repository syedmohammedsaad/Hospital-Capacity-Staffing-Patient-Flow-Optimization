# Hospital Capacity, Staffing & Patient Flow Optimization

An operations analytics case study examining daily bed utilisation, admissions, discharge throughput, emergency wait times, and staffing coverage to surface capacity pressure.

## Business questions
- When does occupancy approach operational capacity?
- Do admissions and discharges create predictable pressure patterns?
- Which units experience the longest emergency waits?
- Where does staffing coverage fall below a simple workload benchmark?

## Visual overview

### Patient-flow and capacity workflow
```mermaid
flowchart TD
 A[Daily unit operations] --> B[Validate bed, flow and staffing data]
 B --> C[Calculate occupancy and admissions minus discharges]
 C --> D[Compare units and daily pressure]
 D --> E[Flag occupancy and coverage indicators]
 E --> F[Operational review]
 F --> G[Discharge, scheduling and bed-flow actions]
```

### Average bed occupancy by unit
Calculated from the eight daily snapshots in the synthetic dataset.

```mermaid
xychart-beta
 title "Average bed occupancy"
 x-axis ["Medical","Surgical","ICU"]
 y-axis "Occupancy percent" 0 --> 100
 bar [91.9,90.0,87.5]
```

### Average emergency wait indicator by unit
```mermaid
xychart-beta
 title "Average wait minutes"
 x-axis ["Medical","Surgical","ICU"]
 y-axis "Minutes" 0 --> 80
 bar [57,48.3,23]
```

## Project structure
- `data/daily_operations.csv` — illustrative synthetic daily unit-level data.
- `src/analyze_capacity.py` — capacity, flow, and staffing analysis.
- `sql/capacity_analysis.sql` — SQL KPI queries.
- `docs/data-dictionary.md` — definitions and assumptions.
- `docs/operational-playbook.md` — interpretation and operational actions.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze_capacity.py
```
Generated tables are saved in `outputs/`.

## Important
All data is synthetic and intended for portfolio demonstration only. It does not represent a real hospital or patients. Staffing benchmarks are illustrative and must not be used for clinical staffing or patient-care decisions.

## Interactive Streamlit dashboard

[![Open live dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://syedmohammedsaad-hospital-capacity-staffing-patient--app-avfsgj.streamlit.app/)

The interactive dashboard is defined in `app.py` and is deployed on Streamlit Community Cloud.

**Live demo:** [Open Hospital Capacity, Staffing & Patient Flow Optimization](https://syedmohammedsaad-hospital-capacity-staffing-patient--app-avfsgj.streamlit.app/)

**Run locally**
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```
