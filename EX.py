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

con2 = sqlite3.connect('ex6.db')
cursor2 = con2.cursor()
cursor2.execute('SELECT * FROM calories')
bd = cursor2.fetchall()
products = []
for i in range(len(bd)):
    products.append(bd[i][0])
print('Имеется список продуктов:')
print(products)
print('Напишите свой список продуктов, коллорийность которого нужно вычислить.')
spisok = []
s = input('Пример ввода: Помидор, 20. Если список окончен, введите 0\n').capitalize()
ss = s.split(',')

while s != '0':
    spisok.append(ss)
    s = input().capitalize()
    ss = s.split(',')
k = 0
for i in range(len(spisok)):
    if spisok[i][0] in products:
        for j in range(len(bd)):
            if spisok[i][0] == bd[j][0]:
                k += round(int(bd[i][2]) / 100 * int(spisok[i][1]), 2)
    else:
        print(f'Продукта {spisok[i][0]} нет в базе')
    print('Каллорийность готового блюда:', k, 'ккал')

con3 = sqlite3.connect('ex7.db')
cursor3 = con3.cursor()
cursor3.execute('SELECT * FROM workload_june')
bd2 = cursor3.fetchall()

last_name = []
for i in range(len(bd2)):
    last_name.append(bd2[i][2])
last_name = set(last_name)
last_name = list(last_name)
print(last_name)

tt = [0] * len(last_name)
t_m = 0
t_h = 0
for i in range(len(last_name)):
    for j in range(len(bd2)):
        if bd2[j][2] == last_name[i]:
            t1_h = int(bd2[j][4][:2])
            t1_m = int(bd2[j][4][3:])
            t2_h = int(bd2[j][5][:2])
            t2_m = int(bd2[j][5][3:])
            t_h = t2_h - t1_h
            if t2_m >= t1_m:
                t_m = t2_m - t1_m
            else:
                t_m = t2_m + 60 - t1_m
                t_h = t_h - 1
            tt[i] = tt[i] + t_m + t_h * 60
print(tt)
for i in range(len(last_name)):
    print(f'{last_name[i]} работал(а) {tt[i]//60} ч. и {tt[i] % 60} мин.')
print('Больше 95 часов отработали:')
for i in range(len(last_name)):
    if tt[i]//60 > 95:
        print(last_name[i])
