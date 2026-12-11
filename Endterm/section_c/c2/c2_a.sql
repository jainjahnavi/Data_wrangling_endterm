WITH rider_spend AS (
    SELECT 
        rider,
        COUNT(*) AS rides,
        SUM(fare) AS spend
    FROM rides
    WHERE status = 'Completed'
    GROUP BY rider
)
SELECT 
    rider,
    rides,
    spend,
    CASE 
        WHEN spend >= 800 THEN 'Premium'
        WHEN spend >= 400 THEN 'Regular'
        ELSE 'Low'
    END AS segment
FROM rider_spend
ORDER BY spend DESC;