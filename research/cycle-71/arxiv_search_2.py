import urllib.request
import xml.etree.ElementTree as ET

def search_arxiv(query, filename):
    url = 'https://export.arxiv.org/api/query?search_query=all:' + query.replace(' ', '+') + '&max_results=5'
    response = urllib.request.urlopen(url).read()
    root = ET.fromstring(response)
    
    with open(filename, 'w', encoding='utf-8') as f:
        for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
            title = entry.find('{http://www.w3.org/2005/Atom}title').text
            summary = entry.find('{http://www.w3.org/2005/Atom}summary').text
            authors = [author.find('{http://www.w3.org/2005/Atom}name').text for author in entry.findall('{http://www.w3.org/2005/Atom}author')]
            f.write(f"Title: {title.strip()}\n")
            f.write(f"Authors: {', '.join(authors)}\n")
            f.write(f"Summary: {summary.strip()}\n")
            f.write("-" * 80 + "\n")

search_arxiv('Suzuki canonical systems Riemann zeta', 'arxiv_suzuki.txt')
search_arxiv('Burnol explicit formula Riemann', 'arxiv_burnol.txt')
