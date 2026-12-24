import pytest
from store import connect_to_db, create_table, add_seen_posting, mark_posted, get_posting, get_new_postings
from parser import parse_readme, Posting

def test_connect_to_db():
    conn = connect_to_db(":memory:")
    create_table(conn)
    assert conn.execute('SELECT 1 FROM sqlite_master WHERE type="table" AND name="seen_postings"').fetchone() is not None
    conn.close()

def test_add_seen_posting():
    conn = connect_to_db(":memory:")
    create_table(conn)
    add_seen_posting(conn, "https://jobtdy.com", "Company", "Role", "2021-01-01", "")
    assert get_posting(conn, "https://jobtdy.com") is not None
    assert get_posting(conn, "https://jobtdy1.com") is None
    conn.close()

def test_add_seen_posting_posted_at():
    conn = connect_to_db(":memory:")
    create_table(conn)
    add_seen_posting(conn, "https://jobtdy.com", "Company", "Role", "2021-01-01", "")
    assert conn.execute('SELECT 1 FROM seen_postings WHERE posting_key="https://jobtdy.com" AND company="Company" AND role="Role" AND first_seen_at="2021-01-01"').fetchone() is not None
    mark_posted(conn, "https://jobtdy.com", "2021-01-02")
    assert conn.execute('SELECT 1 FROM seen_postings WHERE posting_key="https://jobtdy.com" AND company="Company" AND role="Role" AND first_seen_at="2021-01-01" AND posted_at="2021-01-02"').fetchone() is not None
    conn.close()

def test_get_new_postings():
    conn = connect_to_db(":memory:")
    create_table(conn)
    add_seen_posting(conn, "https://careers.withwaymo.com/jobs?gh_jid=8465430&utm_source=Simplify&ref=Simplify", "Waymo", "Software Engineer Intern - Multiple Team", "2021-01-01", "")
    with open('tests/fixtures/sample_readme.md', 'r', encoding='utf-8') as file:
        md_text = file.read()
    postings = parse_readme(md_text)
    result = get_new_postings(conn, postings)
    assert len(result) == len(postings) - 1
    assert "https://careers.withwaymo.com/jobs?gh_jid=8465430&utm_source=Simplify&ref=Simplify" not in result
    conn.close()

def test_dedupe():
    conn = connect_to_db(":memory:")
    create_table(conn)
    with open('tests/fixtures/sample_readme.md', 'r', encoding='utf-8') as file:
        md_text = file.read()
    postings = parse_readme(md_text)
    for posting in postings:
        add_seen_posting(conn, posting.application_url, posting.company_name, posting.role, "2021-01-01", "")
    result = get_new_postings(conn, postings)
    assert len(result) == 0
    conn.close()