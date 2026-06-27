from sqbase import conn, cursor
def user113e(a, b, c, d, e):
    cursor.execute("UPDATE products SET quantity = quantity - 1 WHERE pid = ?;", (a,))

    cursor.execute("UPDATE coins SET remain = remain - ? WHERE face = 1;", (e,))
    cursor.execute("UPDATE coins SET remain = remain - ? WHERE face = 2;", (d,))
    cursor.execute("UPDATE coins SET remain = remain - ? WHERE face = 5;", (c,))
    cursor.execute("UPDATE coins SET remain = remain - ? WHERE face = 10;", (b,))
    conn.commit()