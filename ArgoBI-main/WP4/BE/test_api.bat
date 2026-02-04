@echo off
REM Test API endpoints sau khi setup database

echo ========================================
echo Test 1: Crop Info
echo ========================================
curl http://localhost:8000/crop-info
echo.
echo.

echo ========================================
echo Test 2: SHI Index
echo ========================================
curl http://localhost:8000/shi-index
echo.
echo.

echo ========================================
echo Test 3: Conversational BI (GET)
echo ========================================
curl "http://localhost:8000/conversational-bi?question=Mua vu lua co on khong"
echo.
echo.

echo ========================================
echo Test 4: Conversational BI (POST - JSON)
echo ========================================
curl -X POST http://localhost:8000/conversational-bi ^
  -H "Content-Type: application/json" ^
  -d "{\"question\": \"Mua vu lua co on khong?\"}"
echo.
echo.

echo ========================================
echo DONE! Press any key to exit
echo ========================================
pause
