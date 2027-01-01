import sqlite3

def init_db():
    conn = sqlite3.connect("waste_reports.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS complaints (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    citizen_name TEXT,
                    ward TEXT,
                    waste_type TEXT,
                    latitude REAL,
                    longitude REAL,
                    photo_path TEXT,
                    status TEXT DEFAULT 'Pending',
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
    conn.commit()
    conn.close()
