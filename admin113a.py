from sqbase import conn, cursor
#check coin

def admin113a():
    cursor.execute('select face,remain from coins')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))


#complete