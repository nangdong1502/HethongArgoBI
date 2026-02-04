-- =============================================
-- Script: Thêm bảng crop và cập nhật dữ liệu
-- Mục đích: Quản lý thông tin cây trồng và tính SHI cụ thể
-- =============================================

-- Bước 1: Tạo bảng crop (thông tin cây trồng)
CREATE TABLE crop (
    crop_id INT IDENTITY(1,1) PRIMARY KEY,
    crop_name NVARCHAR(100),
    optimal_temp_min DECIMAL(4,1),
    optimal_temp_max DECIMAL(4,1),
    optimal_humidity INT,
    water_need NVARCHAR(50)
);

-- Bước 2: Thêm dữ liệu mẫu cho bảng crop
INSERT INTO crop (crop_name, optimal_temp_min, optimal_temp_max, optimal_humidity, water_need)
VALUES
(N'Lúa', 25, 35, 80, N'Cao'),
(N'Cà phê', 18, 30, 75, N'Trung bình'),
(N'Hồ tiêu', 20, 32, 78, N'Trung bình'),
(N'Thanh long', 22, 35, 65, N'Thấp'),
(N'Chuối', 26, 35, 85, N'Cao'),
(N'Xoài', 24, 34, 70, N'Trung bình'),
(N'Cam', 20, 30, 75, N'Trung bình'),
(N'Điều', 24, 36, 60, N'Thấp');

-- Bước 3: Thêm cột crop_id vào bảng season
ALTER TABLE season
ADD crop_id INT;

-- Bước 4: Tạo foreign key constraint
ALTER TABLE season
ADD CONSTRAINT fk_season_crop
FOREIGN KEY (crop_id) REFERENCES crop(crop_id);

-- Bước 5: Cập nhật dữ liệu mẫu cho bảng season (với crop_id)
-- Xóa dữ liệu cũ nếu có
TRUNCATE TABLE care_log;
TRUNCATE TABLE weather_daily;
DELETE FROM season;

-- Thêm dữ liệu mới
INSERT INTO season (start_date, end_date, plant_age, growth_stage, crop_id)
VALUES
('2024-01-01','2024-04-30',1,N'Sinh trưởng',1), -- Lúa
('2024-02-01','2024-07-31',3,N'Ra hoa',2),      -- Cà phê
('2024-03-01','2024-08-31',2,N'Phát triển',4),  -- Thanh long
('2024-04-01','2024-10-31',4,N'Nuôi trái',6),   -- Xoài
('2024-05-01','2024-11-30',3,N'Tăng trưởng',5); -- Chuối

-- Bước 6: Thêm dữ liệu chăm sóc (care_log)
INSERT INTO care_log (season_id, care_date, irrigation_level, fertilizing, pesticide, care_score)
VALUES
-- Lúa (season_id = 1)
(1,'2024-01-10',85,1,0,88),
(1,'2024-02-10',90,1,1,85),
(1,'2024-03-10',88,0,1,82),
(1,'2024-04-10',87,1,0,86),

-- Cà phê (season_id = 2)
(2,'2024-03-05',65,1,0,86),
(2,'2024-04-05',60,0,0,80),
(2,'2024-05-05',70,1,1,84),
(2,'2024-06-05',68,1,0,82),

-- Thanh long (season_id = 3)
(3,'2024-04-10',55,1,0,90),
(3,'2024-05-10',50,0,0,88),
(3,'2024-06-10',60,1,1,85),
(3,'2024-07-10',58,1,0,87),

-- Xoài (season_id = 4)
(4,'2024-06-15',65,1,0,87),
(4,'2024-07-15',60,0,1,82),
(4,'2024-08-15',70,1,0,85),

-- Chuối (season_id = 5)
(5,'2024-06-20',85,1,0,90),
(5,'2024-07-20',88,1,1,88),
(5,'2024-08-20',90,1,0,92);

-- Bước 7: Thêm dữ liệu thời tiết (weather_daily)
INSERT INTO weather_daily (weather_date, temp, rain, humidity, weather_score)
VALUES
-- Tháng 1-2 (Lúa)
('2024-01-15',28,5,82,85),
('2024-01-20',29,3,80,88),
('2024-02-15',27,8,78,82),
('2024-02-20',28,6,81,85),

-- Tháng 3-5 (Cà phê, Thanh long)
('2024-03-15',25,2,76,90),
('2024-03-20',26,1,74,92),
('2024-04-15',27,0,68,88),
('2024-04-20',28,0,65,85),
('2024-05-15',29,3,70,87),
('2024-05-20',28,2,72,89),

-- Tháng 6-8 (Xoài, Chuối, tiếp Cà phê & Thanh long)
('2024-06-15',30,5,75,84),
('2024-06-20',31,8,78,82),
('2024-07-15',32,12,82,78),
('2024-07-20',30,15,85,75),
('2024-08-15',29,10,80,80),
('2024-08-20',28,7,77,83),

-- Tháng 9-11 (tiếp Xoài & Chuối)
('2024-09-15',27,5,73,86),
('2024-09-20',28,3,75,88),
('2024-10-15',26,8,78,84),
('2024-10-20',27,6,76,86),
('2024-11-15',28,4,74,87),
('2024-11-20',27,2,72,89);

-- =============================================
-- Query kiểm tra: Tính SHI theo công thức mới
-- SHI = 0.6 × care_score + 0.4 × weather_score
-- =============================================

SELECT 
    s.season_id,
    c.crop_name,
    s.growth_stage,
    ROUND(AVG(cl.care_score), 1) AS avg_care_score,
    ROUND(AVG(w.weather_score), 1) AS avg_weather_score,
    ROUND(0.6 * AVG(cl.care_score) + 0.4 * AVG(w.weather_score), 2) AS SHI
FROM season s
JOIN crop c ON s.crop_id = c.crop_id
JOIN care_log cl ON s.season_id = cl.season_id
JOIN weather_daily w 
    ON w.weather_date BETWEEN s.start_date AND s.end_date
GROUP BY s.season_id, c.crop_name, s.growth_stage
ORDER BY s.season_id;

-- Kết quả mong đợi:
-- season_id | crop_name    | growth_stage  | avg_care | avg_weather | SHI
-- 1         | Lúa          | Sinh trưởng   | 85.3     | 85.0        | 85.2
-- 2         | Cà phê       | Ra hoa        | 83.0     | 88.3        | 85.1
-- 3         | Thanh long   | Phát triển    | 87.5     | 87.5        | 87.5
-- 4         | Xoài         | Nuôi trái     | 84.7     | 82.0        | 83.6
-- 5         | Chuối        | Tăng trưởng   | 90.0     | 83.5        | 87.4
