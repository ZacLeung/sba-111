from sqbase import conn, cursor

def user113d(a, b, c):
    # 1. 使用 ? 佔位符，並將 a, c, b 放在後面的 ( ) 裡傳入
    cursor.execute('''INSERT INTO transactions (pid, paid, change, tdate) VALUES (?, ?, ?, CURRENT_TIMESTAMP);''', (a, c, b))
    conn.commit()
    cursor.execute('''SELECT products.name, transactions.paid, transactions.change, transactions.tdate FROM transactions JOIN products ON transactions.pid = products.pid ORDER BY transactions.tdate DESC LIMIT 1;''')
    last_record = cursor.fetchone()
    if last_record:
        print("Your recept:", dict(last_record))