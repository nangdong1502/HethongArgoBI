-- ========================================
-- QUICK SETUP: Thêm bảng crop nhanh
-- Copy toàn bộ và chạy trong SSMS
-- ========================================

-- Bước 1: Tạo bảng crop
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'crop')
BEGIN
    CREATE TABLE crop (
        crop_id INT IDENTITY(1,1) PRIMARY KEY,
        crop_name NVARCHAR(100),
        optimal_temp_min DECIMAL(4,1),
        optimal_temp_max DECIMAL(4,1),
        optimal_humidity INT,
        water_need NVARCHAR(50)
    );
    PRINT '✅ Đã tạo bảng crop';
END
ELSE
BEGIN
    PRINT '⚠️ Bảng crop đã tồn tại';
END
GO

-- Bước 2: Thêm dữ liệu crop (nếu chưa có)
IF NOT EXISTS (SELECT * FROM crop)
BEGIN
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
    PRINT '✅ Đã thêm 8 loại cây trồng';
END
ELSE
BEGIN
    PRINT '⚠️ Bảng crop đã có dữ liệu';
END
GO

-- Bước 3: Thêm cột crop_id vào bảng season (nếu chưa có)
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('season') AND name = 'crop_id')
BEGIN
    ALTER TABLE season ADD crop_id INT;
    PRINT '✅ Đã thêm cột crop_id vào bảng season';
END
ELSE
BEGIN
    PRINT '⚠️ Cột crop_id đã tồn tại trong bảng season';
END
GO

-- Bước 4: Cập nhật crop_id cho các season hiện có (random)
UPDATE season SET crop_id = 1 WHERE season_id = 1; -- Lúa
UPDATE season SET crop_id = 2 WHERE season_id = 2; -- Cà phê
UPDATE season SET crop_id = 4 WHERE season_id = 3; -- Thanh long
UPDATE season SET crop_id = 6 WHERE season_id = 4; -- Xoài
UPDATE season SET crop_id = 5 WHERE season_id = 5; -- Chuối
UPDATE season SET crop_id = 1 WHERE season_id = 6; -- Lúa
UPDATE season SET crop_id = 2 WHERE season_id = 7; -- Cà phê
UPDATE season SET crop_id = 3 WHERE season_id = 8; -- Hồ tiêu
UPDATE season SET crop_id = 4 WHERE season_id = 9; -- Thanh long
UPDATE season SET crop_id = 1 WHERE season_id = 10; -- Lúa

PRINT '✅ Đã cập nhật crop_id cho tất cả season';
GO

-- Bước 5: Tạo foreign key (nếu chưa có)
IF NOT EXISTS (SELECT * FROM sys.foreign_keys WHERE name = 'fk_season_crop')
BEGIN
    ALTER TABLE season
    ADD CONSTRAINT fk_season_crop
    FOREIGN KEY (crop_id) REFERENCES crop(crop_id);
    PRINT '✅ Đã tạo foreign key constraint';
END
ELSE
BEGIN
    PRINT '⚠️ Foreign key đã tồn tại';
END
GO

-- Kiểm tra kết quả
SELECT 
    s.season_id,
    c.crop_name,
    s.growth_stage,
    ROUND(AVG(cl.care_score), 1) AS care_score,
    ROUND(AVG(w.weather_score), 1) AS weather_score,
    ROUND(0.6 * AVG(cl.care_score) + 0.4 * AVG(w.weather_score), 2) AS SHI
FROM season s
LEFT JOIN crop c ON s.crop_id = c.crop_id
LEFT JOIN care_log cl ON s.season_id = cl.season_id
LEFT JOIN weather_daily w ON w.weather_date BETWEEN s.start_date AND GETDATE()
GROUP BY s.season_id, c.crop_name, s.growth_stage
ORDER BY s.season_id;
