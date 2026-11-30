
import requests
from bs4 import BeautifulSoup

url = "https://www.hicentral.com/hawaii-mortgage-rates.php"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")


# 6(a) Find the rate table and extract each row
tables = soup.find_all("table")

for table in tables:
    if "Interest Rate" in table.get_text():
        rows = table.find_all("tr")

#This code finds the mortgage rate table and extracts each row.


        # 6(b) Print bank names and mortgage rates
        for row in rows:
            columns = row.find_all(["th", "td"])
            data = [col.get_text(" ", strip=True) for col in columns]

            if data:
                print(" | ".join(data))
#This code prints the bank names and their mortgage rates.