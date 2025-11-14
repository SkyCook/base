import sqlite3

con = sqlite3.connect("ex1.db")
cursor = con.cursor()
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = cursor.fetchall()
cursor.execute('SELECT * FROM movies WHERE Жанр="драма"')
print(cursor.fetchall())

con1 = sqlite3.connect('ex3.db')
cursor1 = con1.cursor()
cursor1.execute('SELECT form FROM medicines WHERE name="аспирин"')
print(cursor1.fetchall())

con2 = sqlite3.connect('ex4.db')
cursor2 = con2.cursor()
cursor2.execute('SELECT * FROM t_shirts WHERE размер="L" AND цвет!="красный"')