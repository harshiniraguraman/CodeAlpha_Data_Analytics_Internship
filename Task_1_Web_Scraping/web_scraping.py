
import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_data = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text

    book_data.append({
        "Book Title": title,
        "Price": price
    })

with open("books_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["Book Title", "Price"])
    writer.writeheader()
    writer.writerows(book_data)

print("Scraping Completed Successfully!")
print("Total Books Saved:", len(book_data))
print("CSV file created: books_data.csv")
