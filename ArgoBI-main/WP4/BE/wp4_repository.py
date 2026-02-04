from database import get_connection

def get_all_seasons():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            s.season_id, c.crop_name, s.start_date, s.end_date, s.growth_stage,
            AVG(w.temp) AS avg_temp,
            AVG(w.rain) AS avg_rain,
            AVG(w.humidity) AS avg_humidity,
            AVG(w.weather_score) AS weather_score,
            AVG(cl.care_score) AS care_score
        FROM season s
        JOIN crop c ON s.crop_id = c.crop_id
        JOIN weather_daily w ON w.weather_date BETWEEN s.start_date AND s.end_date
        JOIN care_log cl ON cl.season_id = s.season_id
        GROUP BY s.season_id, c.crop_name, s.start_date, s.end_date, s.growth_stage
        ORDER BY s.start_date
    """)

    data = cur.fetchall()
    conn.close()
    return data
