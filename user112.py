#商品瀏覽
from sqbase import conn, cursor
from user113 import *
def user112():
    cursor.execute('select name,price from products where quantity>=1')
    rows = cursor.fetchall()
    print('available product:')
    cursor.execute("SELECT name, price FROM products WHERE quantity > 0")
    rows = [list(row) for row in cursor.fetchall()]
    print("Available Products:")
    for name, price in rows:
        print(f"- {name}: ${price}")
    a=input('T:buy\nF:not buy\n:')
    if a=='T':
        user113()
    else:
        return


#check:list out available item, choice on exit/buy
#if buy==true, user113.buy()