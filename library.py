import sqlite3

# 1. డేటాబేస్ కనెక్షన్
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# 2. టేబుల్ క్రియేట్ చేయడం (ఒకవేళ లేకపోతే)
cursor.execute('''CREATE TABLE IF NOT EXISTS Books 
                  (ID INTEGER PRIMARY KEY, Title TEXT, Author TEXT)''')

# 3. కొన్ని పుస్తకాలను యాడ్ చేయడం (ప్రాక్టీస్ కోసం)
cursor.execute("INSERT INTO Books (Title, Author) VALUES ('Python Programming', 'Guido')")
cursor.execute("INSERT INTO Books (Title, Author) VALUES ('SQL Mastery', 'Leela')")

# మార్పులను సేవ్ చేయడం
conn.commit()

# 4. డేటాను తీసుకువచ్చి ప్రింట్ చేయడం
print("--- My Library Books ---")
cursor.execute("SELECT * FROM Books")
rows = cursor.fetchall()

# డేటా ఉందో లేదో చెక్ చేసి ప్రింట్ చేయడం
if not rows:
    print("డేటాబేస్‌లో పుస్తకాలు ఏవీ లేవు.")
else:
    for row in rows:
        print(f"ID: {row[0]}, Book: {row[1]}, Author: {row[2]}")

# 5. కనెక్షన్ క్లోజ్ చేయడం
conn.close()