-- Baseline (as-is) KPIs for the KeptWord BRD. Runs on SQLite (table: engagements, SYNTHETIC data).
-- name: headline
SELECT COUNT(*) AS engagements,
       SUM(budget_inr) AS gmv_inr,
       ROUND(100.0 * SUM(outcome = 'Freelancer ghosted') / COUNT(*), 1) AS freelancer_ghost_pct,
       ROUND(100.0 * SUM(outcome = 'Client ghosted') / COUNT(*), 1) AS client_ghost_pct,
       ROUND(100.0 * SUM(outcome = 'Disputed') / COUNT(*), 1) AS dispute_pct,
       ROUND(100.0 * SUM(outcome = 'Completed') / COUNT(*), 1) AS completion_pct,
       SUM(amount_at_risk_inr) AS stranded_inr,
       ROUND(100.0 * SUM(written_contract) / COUNT(*), 1) AS contract_pct,
       ROUND(100.0 * SUM(paid_on_platform) / COUNT(*), 1) AS on_platform_pct,
       ROUND(AVG(CASE WHEN days_to_detect > 0 THEN days_to_detect END), 1) AS avg_days_to_detect,
       SUM(support_tickets) AS support_tickets,
       ROUND(1.0 * SUM(amount_at_risk_inr) / SUM(outcome IN ('Freelancer ghosted','Client ghosted','Disputed'))) AS avg_stranded_per_failure
FROM engagements;
-- name: by_outcome
SELECT outcome, COUNT(*) AS n, SUM(amount_at_risk_inr) AS stranded_inr,
       ROUND(AVG(CASE WHEN days_to_detect > 0 THEN days_to_detect END), 1) AS avg_days_to_detect
FROM engagements GROUP BY outcome ORDER BY n DESC;
-- name: by_advance
SELECT advance_pct, COUNT(*) AS n,
       ROUND(100.0 * SUM(outcome = 'Freelancer ghosted') / COUNT(*), 1) AS freelancer_ghost_pct,
       ROUND(100.0 * SUM(outcome = 'Client ghosted') / COUNT(*), 1) AS client_ghost_pct
FROM engagements GROUP BY advance_pct ORDER BY advance_pct;
-- name: by_contract
SELECT CASE written_contract WHEN 1 THEN 'Written contract' ELSE 'Chat / verbal only' END AS terms, COUNT(*) AS n,
       ROUND(100.0 * SUM(outcome IN ('Freelancer ghosted','Client ghosted','Disputed')) / COUNT(*), 1) AS failure_pct
FROM engagements GROUP BY written_contract ORDER BY written_contract DESC;
-- name: by_milestones
SELECT milestones, COUNT(*) AS n,
       ROUND(100.0 * SUM(outcome IN ('Freelancer ghosted','Client ghosted','Disputed')) / COUNT(*), 1) AS failure_pct,
       ROUND(AVG(CASE WHEN amount_at_risk_inr > 0 THEN amount_at_risk_inr END)) AS avg_stranded_inr
FROM engagements GROUP BY milestones ORDER BY milestones;
-- name: by_tenure
SELECT freelancer_tenure, COUNT(*) AS n,
       ROUND(100.0 * SUM(outcome = 'Freelancer ghosted') / COUNT(*), 1) AS freelancer_ghost_pct
FROM engagements GROUP BY freelancer_tenure ORDER BY freelancer_ghost_pct DESC;
-- name: by_category
SELECT category, COUNT(*) AS n, SUM(amount_at_risk_inr) AS stranded_inr,
       ROUND(100.0 * SUM(outcome IN ('Freelancer ghosted','Client ghosted','Disputed')) / COUNT(*), 1) AS failure_pct
FROM engagements GROUP BY category ORDER BY stranded_inr DESC;
-- name: by_month
SELECT substr(start_date, 1, 7) AS month, COUNT(*) AS n,
       SUM(outcome = 'Freelancer ghosted') AS freelancer_ghosted, SUM(outcome = 'Client ghosted') AS client_ghosted
FROM engagements GROUP BY month ORDER BY month;
