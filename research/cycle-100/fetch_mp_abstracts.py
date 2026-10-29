import urllib.request
import re

def get_abs(v):
    url = f"https://arxiv.org/abs/1809.10813{v}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req).read().decode('utf-8')
    m_title = re.search(r'<h1 class="title mathjax"><span class="descriptor">Title:</span>(.*?)</h1>', html, re.DOTALL)
    m_abs = re.search(r'<blockquote class="abstract mathjax"><span class="descriptor">Abstract:</span>(.*?)</blockquote>', html, re.DOTALL)
    title = m_title.group(1).strip() if m_title else 'None'
    abstract = m_abs.group(1).strip() if m_abs else 'None'
    return title, abstract

t1, a1 = get_abs('v1')
t4, a4 = get_abs('v4')
print('=== v1 ===')
print('Title:', t1)
print('Abstract:', a1)
print('\n=== v4 ===')
print('Title:', t4)
print('Abstract:', a4)
