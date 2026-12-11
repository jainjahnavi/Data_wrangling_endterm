SELECT 
    d.name AS driver_name,
    COALESCE(r.name, 'Direct') AS referred_by
FROM 
    drivers d
LEFT JOIN 
    drivers r ON d.referred_by = r.driver_id;


