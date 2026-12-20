import hashlib
from sqbase import conn, cursor
def admin012():
    cursor.execute('SELECT id, username FROM admins')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
    print("--- add admin ---")
    a = input('new username: ')
    b = input('new password: ')
    c = hashlib.sha256(b.encode()).hexdigest()
    try:
        cursor.execute('''INSERT INTO admins (username, password_hash) VALUES (?, ?)''', (a, c))    
        conn.commit()
        print("add success")
    except:
        print("add failed: username already exists")