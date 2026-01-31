import requests
from bs4 import BeautifulSoup

def scrape_bbc_article(url):
    response = requests.get(url)
    if response.status_code != 200:
        return {"title": "Error", "content": "Failed to retrieve the article."}  # ✅ Return as a dictionary

    soup = BeautifulSoup(response.content, 'html.parser')
    
    title = soup.find('h1').text.strip()
    paragraphs = soup.find_all('p')
    content = "\n".join([para.text for para in paragraphs])

    return {"title": title, "content": content}  # ✅ Always return a dictionary
