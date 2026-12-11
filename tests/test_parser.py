import pytest
from parser import parse_readme

def test_returnposting():
    with open('tests/fixtures/sample_readme.md', 'r', encoding='utf-8') as file:
        md_text = file.read()
    postings = parse_readme(md_text)
    assert len(postings) == 350
    assert postings[0].company_name == '🔥Waymo'
    assert postings[0].role == 'Software Engineer Intern - Multiple Teams'
    for posting in postings:
        assert '🎓' not in posting.role
        assert '↳' not in posting.company_name
    assert postings[0].location == 'Mountain View, CA'
    assert postings[0].application_url == 'https://careers.withwaymo.com/jobs?gh_jid=8465430&utm_source=Simplify&ref=Simplify'

def test_skips_closed_rows():
    sample = """## 💻 Software Engineering Internship Roles
[Back to top](#summer-2027-tech-internships-by-pitt-csc--simplify)

> 🔗 GitHub strips the code that makes links open in a new tab, so clicking a role here navigates away from the list. The [Simplify extension](https://simplify.jobs/install?utm_source=GHList&utm_medium=newtab) opens them in a new tab instead, so you keep your place.

<table>
<thead>
<tr>
<th>Company</th>
<th>Role</th>
<th>Location</th>
<th>Application</th>
<th>Age</th>
</tr>
</thead>
<tbody>
<tr>
<td>🔥 <strong><a href="https://simplify.jobs/c/Waymo?utm_source=GHList&utm_medium=company">Waymo</a></strong></td>
<td>Software Engineer Intern - Multiple Teams</td>
<td>Mountain View, CA</td>
<td><div align="center"><a href="https://careers.withwaymo.com/jobs?gh_jid=8465430&utm_source=Simplify&ref=Simplify"><img src="https://i.imgur.com/fbjwDvo.png" width="50" alt="Apply"></a> <a href="https://simplify.jobs/p/9a126aca-463b-4744-8972-b948f678f227?utm_source=GHList"><img src="https://i.imgur.com/aVnQdox.png" width="26" alt="Simplify"></a></div></td>
<td>0d</td>
</tr>
<tr>
<td><strong><a href="https://simplify.jobs/c/Smartsheet?utm_source=GHList&utm_medium=company">Smartsheet</a></strong></td>
<td>Software Engineer Intern - Agent Engineering</td>
<td>Bellevue, WA</td>
<td>🔒<div align="center"><a href="https://job-boards.greenhouse.io/smartsheetjobads/jobs/8469895?utm_source=Simplify&ref=Simplify"><img src="https://i.imgur.com/fbjwDvo.png" width="50" alt="Apply"></a> <a href="https://simplify.jobs/p/96b5f520-8a78-452a-862e-1f113301e835?utm_source=GHList"><img src="https://i.imgur.com/aVnQdox.png" width="26" alt="Simplify"></a></div></td>
<td>0d</td>
</tr>"""
    postings = parse_readme(sample)
    assert len(postings) == 1
    assert postings[0].company_name == '🔥Waymo'
