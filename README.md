# CodeAlpha - Web Scraping Task

## 📌 Project Overview
This project is part of my **Data Analytics Internship at CodeAlpha**.  
The goal of this task was to scrape book data from a website using Python and create a structured dataset.

## 🔹 Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas

## 🔹 Features
- Scraped **book titles, prices, and availability** from [Books to Scrape](http://books.toscrape.com).
- Stored the results in a **CSV file** (`books_scraped.csv`).
- Created a clean dataset that can be used for further analysis.

## 🔹 Output Example
| Title                     | Price  | Availability |
|----------------------------|--------|--------------|
| A Light in the Attic       | £51.77 | In stock     |
| Tipping the Velvet         | £53.74 | In stock     |
| Soumission                 | £50.10 | In stock     |

## 🔹 How to Run
1. Install required libraries:
   ```bash
   pip install requests beautifulsoup4 pandas

## RUN THE SCRIPT
python web_scraping.py
## The dataset will be saved as:
books_scraped.csv

