import pandas as pd
import sqlite3

# Load Netflix CSV
df = pd.read_csv("Dataset/netflix_titles.csv")

# Create SQLite database
connection = sqlite3.connect("../netflix.db")

# Store DataFrame as SQL table
df.to_sql("netflix_titles", connection, if_exists="replace", index=False)

print("Netflix data successfully added to SQLite database.")

# Close connection
connection.close()

import sqlite3

# Connect to database
connection = sqlite3.connect("../netflix.db")

# Run SQL query
query = """
SELECT type, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY type;
"""

result = pd.read_sql_query(query, connection)

print("\nMovies vs TV Shows:")
print(result)

connection.close()
