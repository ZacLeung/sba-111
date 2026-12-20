from sqbase import conn, cursor
def admin113a():
    cursor.execute('select face,remain from coins')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
