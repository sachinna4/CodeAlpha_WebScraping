import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target URL
url = "http://books.toscrape.com/catalogue/page-{}.html"

titles = []
prices = []
availability = []

# Loop through first 5 pages (you can increase it)
for page in range(1, 6):
    response = requests.get(url.format(page))
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Extract book containers
    books = soup.find_all("article", class_="product_pod")
    
    for book in books:
        # Title
        title = book.h3.a["title"]
        titles.append(title)
        
        # Price
        price = book.find("p", class_="price_color").text
        prices.append(price)
        
        # Availability
        stock = book.find("p", class_="instock availability").text.strip()
        availability.append(stock)

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Availability": availability
})

# Save to CSV
df.to_csv("books_scraped.csv", index=False)

print("Scraping complete! Data saved to books_scraped.csv")
print(df.head())
