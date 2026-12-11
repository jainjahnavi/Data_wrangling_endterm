SELECT 
    d.driver_id,
    d.name AS driver_name,
    COUNT(r.ride_id) AS completed_rides
FROM 
    drivers d
LEFT JOIN 
    rides r ON d.driver_id = r.driver_id AND r.status = 'Completed'
GROUP BY 
    d.driver_id, d.name
ORDER BY 
    completed_rides DESC, d.driver_id ASC;


Putting status = 'Completed' in the WHERE clause filters out rows after the join (turning the LEFT JOIN into an INNER JOIN and dropping drivers with 0 completed rides like Kabir Mehta), whereas putting it in the ON clause filters the rides before joining so all drivers are preserved.