# Data dictionary

All rows are synthetic and illustrative.

| Field | Meaning |
|---|---|
| date | Operational reporting date |
| unit | Medical, Surgical, or ICU |
| beds_available | Available staffed beds represented in the sample |
| occupied_beds | Occupied beds at the daily snapshot |
| admissions | Admissions recorded for the unit/day |
| discharges | Discharges recorded for the unit/day |
| avg_ed_wait_minutes | Illustrative average ED wait metric associated with the unit/day |
| nursing_staff_on_duty | Nursing headcount on duty |

## Derived measures
- Occupancy % = occupied beds / available beds × 100.
- Flow balance = admissions minus discharges; this is not a census reconciliation.
- Illustrative coverage proxy = nurses on duty / (occupied beds / 5). The divisor is a demonstration assumption, not a recommended staffing ratio.
- High occupancy flag = occupancy at least 90%.
