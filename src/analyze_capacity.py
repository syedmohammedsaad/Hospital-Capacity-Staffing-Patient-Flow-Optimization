from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "daily_operations.csv", parse_dates=["date"])
required = {"date", "unit", "beds_available", "occupied_beds", "admissions", "discharges",
            "avg_ed_wait_minutes", "nursing_staff_on_duty"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")
if df.duplicated(["date", "unit"]).any():
    raise ValueError("Duplicate date/unit records")
if (df[["beds_available", "occupied_beds", "admissions", "discharges", "nursing_staff_on_duty"]] < 0).any().any():
    raise ValueError("Operational counts must be non-negative")
if (df.occupied_beds > df.beds_available).any():
    raise ValueError("Occupied beds cannot exceed available beds in this simplified dataset")

df["occupancy_pct"] = 100 * df.occupied_beds / df.beds_available
# Transparent workload proxy: one nurse per five occupied beds; not a clinical staffing standard.
df["illustrative_nurse_coverage"] = df.nursing_staff_on_duty / (df.occupied_beds / 5)
df["high_occupancy_flag"] = df.occupancy_pct >= 90
df["low_proxy_coverage_flag"] = df.illustrative_nurse_coverage < 1
unit = df.groupby("unit", as_index=False).agg(
    avg_occupancy_pct=("occupancy_pct", "mean"),
    peak_occupancy_pct=("occupancy_pct", "max"),
    total_admissions=("admissions", "sum"),
    total_discharges=("discharges", "sum"),
    avg_ed_wait_minutes=("avg_ed_wait_minutes", "mean"),
    high_occupancy_days=("high_occupancy_flag", "sum"),
    proxy_coverage_alert_days=("low_proxy_coverage_flag", "sum"))
daily = df.groupby("date", as_index=False).agg(
    occupied_beds=("occupied_beds", "sum"), beds_available=("beds_available", "sum"),
    admissions=("admissions", "sum"), discharges=("discharges", "sum"),
    avg_ed_wait_minutes=("avg_ed_wait_minutes", "mean"))
daily["occupancy_pct"] = 100 * daily.occupied_beds / daily.beds_available
out = ROOT / "outputs"
out.mkdir(exist_ok=True)
unit.to_csv(out / "unit_capacity_summary.csv", index=False)
daily.to_csv(out / "daily_flow_summary.csv", index=False)
df.to_csv(out / "operational_alerts.csv", index=False)
print(unit.to_string(index=False))
print(f"\nWrote 3 output files to {out}")
