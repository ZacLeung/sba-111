from sqbase import conn, cursor
from home import *
from user113b import*
def user113a():
    a=input('type product id to buy:\n')
    cursor.execute("SELECT quantity FROM products WHERE pid = ?;",(a,))
    result = cursor.fetchone()
    if result:
        b = int(result[0])
    if b>0:
        user113b(a)
    else:
        print('item out of stock of not available\nplease retake the payment')
        homepage()