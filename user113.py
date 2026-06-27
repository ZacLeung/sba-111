#購買
from sqbase import conn, cursor
from user113a import *
#buy:list item, choose item,check(),paid()
#check:check if buy available on numbers on item, beta .py file user113a.py %complete%
#paid:calculate money need, refund(), return success(boolen), beta .py file user113b.py
#refund:cal money need refund, return value, beta .py file user113c.py
#receipt:(after receive paid return), build up transactions, beta .py file user113d.py
#update:update item+coin after receipt(), beta .py file user113e.py

def user113():
    cursor.execute('select pid,name,price from products where quantity>1')
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))
    user113a()
