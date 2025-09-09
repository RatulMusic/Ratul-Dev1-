import sqlite3

# Connect to your database
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

# Show all donors in the table
cursor.execute("SELECT * FROM donors")
rows = cursor.fetchall()

print("Donors in database:")
for row in rows:
    print(row)

conn.close()
