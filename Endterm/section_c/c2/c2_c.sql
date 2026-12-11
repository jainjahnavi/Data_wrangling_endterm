SELECT 
    COALESCE(status, 'unknown') AS status,
    COUNT(*) AS total_rides,
    COUNT(DISTINCT rider) AS distinct_riders
FROM rides
GROUP BY COALESCE(status, 'unknown')
ORDER BY total_rides DESC;