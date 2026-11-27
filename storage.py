import sqlite3
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_FOLDER / "iot_data.db"

def save_data(data):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            device_id TEXT,
            temperature REAL,
            humidity REAL,
            battery_level INTEGER,
            timestamp TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO sensor_data VALUES (?, ?, ?, ?, ?)
    """, (
        data["device_id"],
        data["temperature"],
        data["humidity"],
        data["battery_level"],
        data["timestamp"]
    ))

    connection.commit()
    connection.close()

    print("Data saved successfully in database!")
