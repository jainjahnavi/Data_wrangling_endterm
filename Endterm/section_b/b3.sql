SELECT
    d.city,
    COUNT(r.ride_id) AS rides,
    SUM(r.fare) AS total_fare,
    ROUND((SUM(r.fare) / SUM(r.distance_km))::numeric, 2) AS fare_per_km
FROM rides r
JOIN drivers d
    ON r.driver_id = d.driver_id
WHERE r.status = 'Completed'
GROUP BY d.city
HAVING SUM(r.fare) > 500
ORDER BY total_fare DESC;