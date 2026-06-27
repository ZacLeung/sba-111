from sqbase import conn, cursor

def admin112a():
    a=input('product name:')
    b=int(input('product price:'))
    c=int(input('product quanity:'))
    cursor.execute('INSERT INTO products (name, price, quantity) VALUES (?, ?, ?);', (a, b, c))
    conn.commit()

#complete
