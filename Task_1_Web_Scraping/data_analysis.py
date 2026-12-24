
import pandas as pd

# Load scraped data
df = pd.read_csv("books_data.csv")

print("DATASET PREVIEW")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

# Convert price into numeric value
df["Price"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

print("\nPRICE ANALYSIS")
print("Total Books:", len(df))
print("Average Price:", df["Price"].mean())
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())

# Save analysis results
df.to_csv("books_analyzed.csv", index=False)

print("\nAnalysis Completed Successfully!")
