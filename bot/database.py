# bot/database.py
import sqlite3

def init_db():
    conn = sqlite3.connect('user_data.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            nik TEXT,
            division TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS rekap (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            data TEXT,
            image_link TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

def register_user(telegram_id, nik):
    conn = sqlite3.connect('user_data.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (telegram_id, nik) VALUES (?, ?)", (telegram_id, nik))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False # User already registered
    finally:
        conn.close()

def set_user_division(telegram_id, division):
    conn = sqlite3.connect('user_data.db')
    c = conn.cursor()
    c.execute("UPDATE users SET division = ? WHERE telegram_id = ?", (division, telegram_id))
    conn.commit()
    conn.close()

def check_double_input(user_id, data):
    # This is a simplified check. A more robust check might be needed.
    conn = sqlite3.connect('user_data.db')
    c = conn.cursor()
    c.execute("SELECT id FROM rekap WHERE user_id = ? AND data = ?", (user_id, data))
    result = c.fetchone()
    conn.close()
    return result is not None