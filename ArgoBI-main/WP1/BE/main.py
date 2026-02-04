from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pyodbc

app = FastAPI(title="WP1 - Quan ly mua vu")

# 🔥 BẮT BUỘC – FIX CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_conn():
    return pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=NgocHai;"
        "DATABASE=KDTM;"
        "Trusted_Connection=yes;"
    )

@app.get("/wp1/seasons")
def get_all_seasons():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT season_id, crop_type, start_date, end_date, plant_age, growth_stage
        FROM season
        ORDER BY season_id
    """)

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "season_id": r[0],
            "crop_type": r[1],
            "start_date": str(r[2]),
            "end_date": str(r[3]),
            "plant_age": r[4],
            "growth_stage": r[5]
        }
        for r in rows
    ]
