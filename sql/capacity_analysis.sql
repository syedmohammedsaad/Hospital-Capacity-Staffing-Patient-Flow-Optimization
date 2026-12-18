-- Table name: daily_operations
SELECT unit,
       ROUND(100.0 * AVG(1.0 * occupied_beds / NULLIF(beds_available, 0)), 1) AS avg_occupancy_pct,
       MAX(100.0 * occupied_beds / NULLIF(beds_available, 0)) AS peak_occupancy_pct,
       SUM(admissions) AS admissions, SUM(discharges) AS discharges,
       ROUND(AVG(avg_ed_wait_minutes), 1) AS avg_ed_wait_minutes
FROM daily_operations GROUP BY unit ORDER BY avg_occupancy_pct DESC;

SELECT date, SUM(occupied_beds) AS occupied_beds, SUM(beds_available) AS beds_available,
       ROUND(100.0 * SUM(occupied_beds) / NULLIF(SUM(beds_available), 0), 1) AS occupancy_pct,
       SUM(admissions) AS admissions, SUM(discharges) AS discharges
FROM daily_operations GROUP BY date ORDER BY date;

-- Illustrative workload proxy only: not a clinical staffing recommendation.
SELECT date, unit, occupied_beds, nursing_staff_on_duty,
       ROUND(1.0 * nursing_staff_on_duty / NULLIF(occupied_beds / 5.0, 0), 2) AS proxy_coverage
FROM daily_operations ORDER BY proxy_coverage ASC;
