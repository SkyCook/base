import sqlite3

con = sqlite3.connect("data.db")
cursor = con.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS data
                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    age INTEGER DEFAULT 0)
                    """)

cursor.execute("""INSERT INTO data (name, age) Values ('Tommy', 35),('Bill', 46)""")
cursor.execute("INSERT INTO data (name, age) VALUES (?,?)",('Tom', 35))
con.commit()

cursor.execute('SELECT * FROM data')
print(cursor.fetchall())
cursor.execute('SELECT id, name From data')
print(cursor.fetchall())
cursor.execute('SELECT * FROM data WHERE age!=35')
print(cursor.fetchall())
cursor.execute('SELECT * FROM data WHERE name IN ("Tommy","Bill")')
print(cursor.fetchall())
cursor.execute("SELECT * FROM data WHERE age BETWEEN 30 AND 40")
print(cursor.fetchall())
cursor.execute('SELECT * FROM data WHERE name LIKE "To%"')
print(cursor.fetchall())
cursor.execute('SELECT * FROM data WHERE name LIKE "%l%"')
print(cursor.fetchall())
cursor.execute('UPDATE data SET name="Pol", age=44 WHERE id=3')
cursor.execute('SELECT * FROM data')
print(cursor.fetchall())
cursor.execute('DELETE FROM data WHERE name="Tom"')
cursor.execute('SELECT * FROM data')
print(cursor.fetchall())
cursor.execute("SELECT AVG (age) FROM data")
print(cursor.fetchall())
cursor.execute("SELECT MAX (age) FROM data")
print(cursor.fetchall())

