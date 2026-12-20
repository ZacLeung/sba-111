from sqbase import conn, cursor
from user113c import * 
from user113d import * 
def user113b(a):
    d=0
    cursor.execute("SELECT price FROM products WHERE pid = ?;",(a,))
    result = cursor.fetchone()
    if result:
        b = int(result[0])
    c=int(input('money put in machine:'))
    d=c-b
    if d<0:
        print("money not enough")
        user113b()
    user113c(d,a)
    user113d(a,b,c)
