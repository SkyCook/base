import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
#cursor.execute("""CREATE TABLE IF NOT EXISTS student
#                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
#                    name TEXT NOT NULL,
#                    age INTEGER,
#                    grade TEXT,
#                    subject TEXT,
#                    marks INTEGER)
#                    """)

#cursor.execute("""INSERT INTO student (name, age, grade, subject, marks) Values ('Александр', 17, 11, 'математика', 9),('Екатерина', 16 , 10 , 'физкультура' , 5),('Марк', 16 , 10 , 'физика' , 10),('Илья', 15 , 9 , 'русский язык' , 8),('Ксения', 18 , 11 , 'история' , 8),('Владимир', 14 , 8 , 'английский язык' , 6),('Фёдор', 15 , 9 , 'информатика' , 4)""")
#conn.commit()

print(f'Введите номер необходимой команды:\n1.вывод всех студентов\n2.поиск студента по предмету\n3.обновление оценок\n4.удаление студента ')
com = int(input())
if com == 1:
    cursor.execute('SELECT name FROM student')
    print(cursor.fetchall())
elif com == 2:
    print('Введите название предмета:')
    sub = input('')
    cursor.execute('SELECT name FROM student WHERE subject=?',(sub))
    print(cursor.fetchall())
