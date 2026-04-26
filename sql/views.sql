CREATE VIEW avg_temp_por_dispositivo AS
SELECT 
    device_id, 
    AVG(temperature) AS avg_temp
FROM temperature_readings
GROUP BY device_id;


CREATE VIEW leituras_in_out AS
SELECT 
    location_status, 
    COUNT(*) AS total
FROM temperature_readings
GROUP BY location_status;


CREATE VIEW temp_max_min_por_dia AS
SELECT 
    DATE(timestamp) AS data,
    MAX(temperature) AS temp_max,
    MIN(temperature) AS temp_min
FROM temperature_readings
GROUP BY data
ORDER BY data;