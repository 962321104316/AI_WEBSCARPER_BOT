# scraper.py

import requests
from bs4 import BeautifulSoup

def scrape_website(url, selector):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        elements = soup.select(selector)

        if not elements:
            return [f"No elements found for selector: {selector}"]

        return [el.get_text(strip=True) for el in elements[:10]]
    except Exception as e:
        return [f"Error: {str(e)}"]
