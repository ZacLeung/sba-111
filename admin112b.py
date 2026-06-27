from sqbase import conn, cursor

def admin112b():
    cursor.execute('select pid,name from products')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
    a=int(input('delete item pid:'))
    cursor.execute('DELETE FROM products WHERE pid = ?;', (a,))
    conn.commit()


#complete