#!/bin/bash

echo "====================================="
echo "Starting AgroBI Backend Server"
echo "====================================="
echo ""

cd "$(dirname "$0")"

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "ERROR: Python not found!"
        exit 1
    fi
    PYTHON_CMD="python"
else
    PYTHON_CMD="python3"
fi

$PYTHON_CMD --version

echo ""
echo "Installing dependencies..."
$PYTHON_CMD -m pip install -q fastapi uvicorn google-auth requests python-dotenv

echo ""
echo "Starting Uvicorn server..."
echo "Server will be available at: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press CTRL+C to stop the server"
echo "====================================="

$PYTHON_CMD -m uvicorn main:app --reload --port 8000
