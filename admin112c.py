from sqbase import conn, cursor
def admin112c():
    cursor.execute('select * from products')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
    a=int(input('edit item pid:'))
    b=input('new name:')
    c=int(input('new price:'))
    d=int(input('new quantity:'))
    cursor.execute('''
        UPDATE products SET name = ?, price = ?, quantity = ? WHERE pid = ?;''', (b, c, d, a))
    conn.commit()


#complete