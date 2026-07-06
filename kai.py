import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_irad_district(district_url):
    headers = {"User-Agent": "MyBot/1.0 (your_email@example.com)"}
    resp = requests.get(district_url, headers=headers, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    
    # Example: find a table of accident counts
    table = soup.find("table", {"class": "accident-stats"})
    if not table:
        return None
    
    # parse header
    cols = [th.get_text(strip=True) for th in table.find_all("th")]
    rows = []
    for tr in table.find_all("tr"):
        tds = tr.find_all("td")
        if tds:
            rows.append([td.get_text(strip=True) for td in tds])
    
    df = pd.DataFrame(rows, columns=cols)
    return df

# Example usage:
url = "https://some-district.gov.in/irad"  # replace with actual district iRAD page
df = scrape_irad_district(url)
if df is not None:
    print(df.head())
else:
    print("No table found or structure not recognized.")
