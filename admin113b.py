from sqbase import conn, cursor
def admin113b():
    cursor.execute('select face,remain from coins')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
    a=int(input('edit coin face:'))
    d=int(input('number of coin add:'))
    cursor.execute("SELECT remain FROM coins WHERE face = ?;",(a,))
    result = cursor.fetchone()
    if result:
        b = int(result[0])  
    cursor.execute('''UPDATE coins SET remain = ? WHERE face = ?;''', (b+d, a))
    conn.commit()


#complete