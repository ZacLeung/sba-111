import hashlib
from sqbase import conn, cursor
def admin011a():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admins 
                   (id INTEGER PRIMARY KEY AUTOINCREMENT,username TEXT UNIQUE,password_hash TEXT)''')
    b = 'homo'
    c = hashlib.sha256('114514'.encode()).hexdigest()
    cursor.execute('''INSERT or ignore INTO admins (username, password_hash) VALUES (?, ?)''', (b, c))
    conn.commit()