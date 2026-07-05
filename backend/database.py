def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pest_name TEXT,
            confidence REAL,
            recommendation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_prediction(pest_name, confidence, recommendation):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (pest_name, confidence, recommendation)
        VALUES (?, ?, ?)
    """, (pest_name, confidence, recommendation))

    conn.commit()
    conn.close()