import sqlite3

conn = sqlite3.connect('/home/smart/work/dbfiles/person.db')

cursor = conn.cursor()

#student
sql = """
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT
);

"""
cursor.execute(sql)
conn.commit()