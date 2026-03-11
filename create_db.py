import sqlite3

# connect to database
con = sqlite3.connect("database.db")
cur = con.cursor()

# create users table
cur.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
dept TEXT,
year TEXT,
roll TEXT,
name TEXT
)
""")

# create attendance table
cur.execute("""
CREATE TABLE IF NOT EXISTS attendance(
id INTEGER PRIMARY KEY AUTOINCREMENT,
dept TEXT,
year TEXT,
date TEXT,
hour TEXT,
teacher TEXT,
roll TEXT,
name TEXT,
status TEXT
)
""")

# create marks table
cur.execute("""
CREATE TABLE IF NOT EXISTS marks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
dept TEXT,
year TEXT,
roll TEXT,
name TEXT,
cia1 INTEGER,
cia2 INTEGER,
model INTEGER,
semester INTEGER
)
""")

# save database
con.commit()

print("Database Created Successfully")

con.close()