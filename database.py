import sqlite3

def get_connection():
    return sqlite3.connect("npa.db", check_same_thread=False)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        age INTEGER,
        created_date TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS daily_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        date TEXT,
        -- Personal & Lifestyle Details
        age INTEGER,
        sleep_hours REAL,
        mood TEXT,  -- Happy/Normal/Stressed
        screen_time REAL,
        -- Environment Details
        water_usage REAL,
        electricity_units REAL,
        plastic_usage TEXT,  -- low/medium/high
        waste_generated TEXT,  -- low/medium/high
        -- Activity & Travel Details
        travel_distance REAL,
        transport_mode TEXT,  -- walk/bike/public/personal
        -- Calculated Scores
        npa_score REAL,
        impact_level TEXT,
        health_score REAL,
        sustainability_score REAL,
        comfort_score REAL,
        -- Risk Predictions
        stress_risk REAL,
        health_risk REAL,
        environmental_risk REAL,
        -- Pattern Analysis
        pattern_notes TEXT
    )
    """)

    # Add new columns if they don't exist (migration)
    columns_to_add = [
        ("age", "INTEGER"),
        ("sleep_hours", "REAL"),
        ("mood", "TEXT"),
        ("screen_time", "REAL"),
        ("water_usage", "REAL"),
        ("electricity_units", "REAL"),
        ("plastic_usage", "TEXT"),
        ("waste_generated", "TEXT"),
        ("travel_distance", "REAL"),
        ("transport_mode", "TEXT"),
        ("health_score", "REAL"),
        ("sustainability_score", "REAL"),
        ("comfort_score", "REAL"),
        ("stress_risk", "REAL"),
        ("health_risk", "REAL"),
        ("environmental_risk", "REAL"),
        ("pattern_notes", "TEXT")
    ]

    for col_name, col_type in columns_to_add:
        try:
            cur.execute(f"ALTER TABLE daily_data ADD COLUMN {col_name} {col_type}")
        except sqlite3.OperationalError:
            pass  # Column already exists

    conn.commit()
    conn.close()
