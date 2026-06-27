#商品瀏覽
from sqbase import conn, cursor
from user113 import *
#check:list out available item, choice on exit/buy
#if buy==true, user113.buy()
def user112():
    cursor.execute('select name,price from products where quantity>1')
    rows = cursor.fetchall()
    print('available product:')
    for row in rows:
        print(dict(row))
    a=input('T:buy\nF:not buy\n:')
    if a=='T' or 't' or 't':
        user113()
    elif a=='F' or 'f':
        return

#complete