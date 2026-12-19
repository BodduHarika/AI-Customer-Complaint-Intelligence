-- SQLite: run against outputs/data.sqlite
SELECT predicted_category, COUNT(*) AS tickets, AVG(resolution_hours) AS hours FROM records GROUP BY predicted_category;

SELECT month, COUNT(*) AS tickets FROM records GROUP BY month ORDER BY month;