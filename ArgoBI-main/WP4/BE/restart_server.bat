@echo off
chcp 65001 >nul
echo ======================================
echo  KHỞI ĐỘNG LẠI SERVER WP4
echo ======================================
echo.
echo Server sẽ chạy tại: http://localhost:8000
echo.
echo Bấm Ctrl+C để dừng server
echo.
cd /d "%~dp0"
uvicorn main:app --reload --host 0.0.0.0 --port 8000
