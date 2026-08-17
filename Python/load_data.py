import pandas as pd

# Load Netflix dataset
df = pd.read_csv("Dataset/netflix_titles.csv")

# Show first 5 rows
print(df.head())

# Show number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Show column names
print("\nColumn Names:")
print(df.columns)