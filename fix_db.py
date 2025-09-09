import sqlite3

# Connect to your database
conn = sqlite3.connect("bloodlink.db")
cursor = conn.cursor()

# 1. Check your table structure
cursor.execute("PRAGMA table_info(donors)")
columns = cursor.fetchall()
print("Table structure:")
for col in columns:
    print(col)

# 2. Check for rows with NULL email
cursor.execute("SELECT * FROM donors WHERE email IS NULL")
null_rows = cursor.fetchall()
print("\nRows with NULL email:")
for row in null_rows:
    print(row)

# 3. Update NULL emails to a placeholder (you can choose a real email if you want)
cursor.execute("UPDATE donors SET email='placeholder@example.com' WHERE email IS NULL")

# 4. Verify the update
cursor.execute("SELECT * FROM donors WHERE email IS NULL")
null_rows_after = cursor.fetchall()
print("\nRows with NULL email after update:")
print(null_rows_after)  # should be empty

# Commit changes and close connection
conn.commit()
conn.close()

print("\nDatabase fix complete! No NULL emails remain.")
