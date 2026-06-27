from sqbase import conn, cursor
def admin112d():
    cursor.execute('select * from products')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))

#complete