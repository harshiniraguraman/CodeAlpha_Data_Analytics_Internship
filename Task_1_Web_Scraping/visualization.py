
import pandas as pd
import matplotlib.pyplot as plt

# Load analyzed data
df = pd.read_csv("books_analyzed.csv")

# Convert price to numeric
df["Price"] = pd.to_numeric(df["Price"])

# Chart 1: Top 10 books by price
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))
plt.bar(top_books["Book Title"], top_books["Price"])
plt.title("Top 10 Books by Price")
plt.xlabel("Book Title")
plt.ylabel("Price (£)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("top_10_books.png")
plt.show()

# Chart 2: Price Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=8)
plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png")
plt.show()

print("Charts created successfully!")
