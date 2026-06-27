import hashlib
from sqbase import conn, cursor
def admin011a():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admins (id INTEGER PRIMARY KEY AUTOINCREMENT,username TEXT UNIQUE,password_hash TEXT)''')
    cursor.execute("SELECT * FROM admins WHERE username = 'admin'")
    a = cursor.fetchall()
    if not a:
        b = 'homo'
        c = hashlib.sha256('114514'.encode()).hexdigest()
        cursor.execute('''INSERT INTO admins (username, password_hash) VALUES (?, ?)''', (b, c))
        conn.commit()