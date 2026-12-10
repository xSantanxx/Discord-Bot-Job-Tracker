import markdown
import re
from bs4 import BeautifulSoup
from dataclasses import dataclass

@dataclass
class Posting:
    company_name: str
    role: str
    location: str
    application_url: str


def parse_readme(md_text: str) -> list[Posting]:
    postings = []

    html_text = markdown.markdown(md_text)

    soup = BeautifulSoup(html_text, 'html.parser')

    keyword = soup.find(string=re.compile('💻 Software Engineering Internship Roles'))

    if keyword:

        container = keyword.find_next('table')
        tbody = container.find('tbody')
        rows = tbody.find_all('tr')
        last_company = ''
        for row in rows:
            cells = row.find_all('td')
            company_name = cells[0].get_text(strip=True)
            if company_name == '↳':
                company_name = last_company
            else:
                last_company = company_name
            if "🔒" in cells[0].get_text() or "🎓" in cells[1].get_text():
                continue
            role = cells[1].get_text(strip=True)
            location = cells[2].get_text(strip=True)

            a_link = cells[3].find('a')
            if a_link:
                a_extract = a_link.get('href')
            else:
                continue

            postings.append(Posting(company_name, role, location, a_extract))

    return postings

if __name__ == "__main__":
    with open('tests/README.md', 'r', encoding='utf-8') as file:
        md_text = file.read()
    posting = parse_readme(md_text)
    print(len(posting))