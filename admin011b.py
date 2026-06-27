import hashlib
from sqbase import conn, cursor
def admin011b():
    print("login:")
    a = input('username: ')
    b = input('password: ')
    c = hashlib.sha256(b.encode()).hexdigest()    
    cursor.execute('''SELECT * FROM admins WHERE username = ? AND password_hash = ?''', (a, c))
    d = cursor.fetchall()
    if d:
        print("login success")
        return True
    else:
        print("login failed")
        return False