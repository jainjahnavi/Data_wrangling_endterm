WITH driver_stats AS (
    SELECT 
        d.driver_id,
        d.name,
        d.city,
        d.referred_by,
        COUNT(r.ride_id) AS completed_rides,
        COALESCE(SUM(r.fare), 0) AS total_fare
    FROM drivers d
    LEFT JOIN rides r 
        ON d.driver_id = r.driver_id 
       AND r.status = 'Completed'
    GROUP BY d.driver_id, d.name, d.city, d.referred_by
),
city_avg AS (
    SELECT 
        city,
        AVG(total_fare) AS avg_city_fare
    FROM driver_stats
    GROUP BY city
)
SELECT 
    ds.name,
    ds.city,
    ds.total_fare,
    ROUND(ca.avg_city_fare::numeric, 2) AS city_avg,
    ROUND(((ds.total_fare - ca.avg_city_fare) * 100.0 / ca.avg_city_fare)::numeric, 2) AS pct_above,
    COALESCE(ref.name, 'Direct') AS referrer_name
FROM driver_stats ds
JOIN city_avg ca 
    ON ds.city = ca.city
LEFT JOIN drivers ref 
    ON ds.referred_by = ref.driver_id
WHERE ds.total_fare > ca.avg_city_fare
ORDER BY pct_above DESC;


