import sqlite3

# Connect to database
connection = sqlite3.connect("data/cognistream.db")
cursor = connection.cursor()

# Read SQL queries
with open("sql/analysis_queries.sql", "r") as file:
    sql_content = file.read()

# Execute each query separately
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip() and "SELECT" in query.upper()
]

for number, query in enumerate(queries, start=1):
    print(f"\n========== SQL ANALYSIS {number} ==========")

    cursor.execute(query)

    # Display column names
    columns = [description[0] for description in cursor.description]
    print(columns)

    # Display query results
    for row in cursor.fetchall():
        print(row)

connection.close()

print("\nSQL analysis completed successfully!")