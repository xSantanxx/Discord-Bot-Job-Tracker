import sqlite3

def connect_to_db(db_path: str = 'discordbot.db') -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    return conn

def create_table(conn: sqlite3.Connection):
    with conn: 
        conn.execute('''CREATE TABLE IF NOT EXISTS seen_postings (
            posting_key TEXT PRIMARY KEY, 
            company TEXT, 
            role TEXT, 
            first_seen_at TEXT, 
            posted_at TEXT
        )''')

def add_seen_posting(conn: sqlite3.Connection, posting_key: str, company: str, role: str, first_seen_at: str, posted_at: str):
    with conn:
        conn.execute('''INSERT INTO seen_postings (posting_key, company, role, first_seen_at, posted_at) VALUES (?, ?, ?, ?, ?)''', (posting_key, company, role, first_seen_at, posted_at))

def mark_posted(conn: sqlite3.Connection, posting_key: str, posted_at: str):
    with conn:
        conn.execute('''UPDATE seen_postings SET posted_at = ? WHERE posting_key = ?''', (posted_at, posting_key))

def get_posting(conn: sqlite3.Connection, posting_key: str):
    with conn:
        return conn.execute('''SELECT * FROM seen_postings WHERE posting_key = ?''', (posting_key,)).fetchone()