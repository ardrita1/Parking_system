CREATE TABLE IF NOT EXISTS vehicles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    targa VARCHAR(20) UNIQUE NOT NULL,
    created_at DATETIME DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS vehicle_locations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    targa VARCHAR(20) NOT NULL,
    camera_id INT NOT NULL,
    camera_type ENUM('hyrje_specifike', 'dalje_specifike', 'normale') NOT NULL,
    lokacioni VARCHAR(100),
    created_at DATETIME DEFAULT NOW()
);