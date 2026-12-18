# Hospital Capacity, Staffing & Patient Flow Optimization

An operations analytics case study examining daily bed utilisation, admissions, discharge throughput, emergency wait times, and staffing coverage to surface capacity pressure.

## Business questions
- When does occupancy approach operational capacity?
- Do admissions and discharges create predictable pressure patterns?
- Which units experience the longest emergency waits?
- Where does staffing coverage fall below a simple workload benchmark?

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
