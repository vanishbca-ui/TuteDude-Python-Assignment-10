import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://quotes.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

data = []

for i in range(len(quotes)):
    text = quotes[i].text
    author = authors[i].text
    data.append([text, author])

df = pd.DataFrame(data, columns=["Quote", "Author"])

df.to_csv("quotes.csv", index=False)

print("Quotes saved to CSV file.")