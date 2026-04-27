import sqlite3

# database connection
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# creating table
cursor.execute('''CREATE TABLE IF NOT EXISTS Books 
                  (ID INTEGER PRIMARY KEY, Title TEXT, Author TEXT)''')

# insert the data into table
cursor.execute("INSERT INTO Books (Title, Author) VALUES ('Python Programming', 'Guido')")
cursor.execute("INSERT INTO Books (Title, Author) VALUES ('SQL Mastery', 'Leela')")

# save the data
conn.commit()

# print the data from the table
print("--- My Library Books ---")
cursor.execute("SELECT * FROM Books")
rows = cursor.fetchall()

# checking the data is avalable in table or not
if not rows:
    print("డేటాబేస్‌లో పుస్తకాలు ఏవీ లేవు.")
else:
    for row in rows:
        print(f"ID: {row[0]}, Book: {row[1]}, Author: {row[2]}")

# close the connection
conn.close()