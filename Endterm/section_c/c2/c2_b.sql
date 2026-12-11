WITH rider_spend AS (
    SELECT 
        rider,
        COUNT(*) AS rides,
        SUM(fare) AS spend
    FROM rides
    WHERE status = 'Completed'
    GROUP BY rider
),
segmented AS (
    SELECT 
        rider,
        spend,
        CASE 
            WHEN spend >= 800 THEN 'Premium'
            WHEN spend >= 400 THEN 'Regular'
            ELSE 'Low'
        END AS segment
    FROM rider_spend
)
SELECT 
    segment,
    COUNT(*) AS num_riders,
    SUM(spend) AS total_spend
FROM segmented
GROUP BY segment
ORDER BY total_spend DESC;