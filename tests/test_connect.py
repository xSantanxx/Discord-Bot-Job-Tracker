import pytest
from store import connect_to_db, create_table, add_seen_posting

def test_connect_to_db():
    conn = connect_to_db(":memory:")
    create_table(conn)
    assert conn.execute('SELECT 1 FROM sqlite_master WHERE type="table" AND name="seen_postings"').fetchone() is not None
    conn.close()

def test_add_seen_posting():
    conn = connect_to_db(":memory:")
    create_table(conn)
    add_seen_posting(conn, "https://jobtdy.com", "Company", "Role", "2021-01-01", "")
    assert conn.execute('SELECT 1 FROM seen_postings WHERE posting_key="https://jobtdy.com" AND company="Company" AND role="Role" AND first_seen_at="2021-01-01"').fetchone() is not None
    conn.close()

# def test_add_seen_posting_posted_at():
#     conn = connect_to_db(":memory:")
#     create_table(conn)
#     add_seen_posting(conn, "https://jobtdy.com", "Company", "Role", "2021-01-01", "2021-01-01")
#     assert conn.execute('SELECT 1 FROM seen_postings WHERE posting_key="https://jobtdy.com" AND').fetchone() is not None
#     conn.close()