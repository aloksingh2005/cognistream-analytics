import pandas as pd
import sqlite3

# Load cleaned CSV data
df = pd.read_csv("data/cleaned_developer_activity.csv")

# Create SQLite database
connection = sqlite3.connect("data/cognistream.db")

# Load data into SQL table
df.to_sql(
    "developer_activity",
    connection,
    if_exists="replace",
    index=False
)

# Verify database records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM developer_activity")

total_records = cursor.fetchone()[0]

print("Database created successfully!")
print("Total records loaded:", total_records)

# Display first 5 records
cursor.execute("SELECT * FROM developer_activity LIMIT 5")

for row in cursor.fetchall():
    print(row)

connection.close()