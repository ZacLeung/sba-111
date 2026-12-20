#商品維護
from admin111 import *
from admin112a import*
from admin112b import*
from admin112c import*
from admin112d import*
def admin112():
    b=int(input('1:add\n2:delete\n3:edit\n4:view\n5:exit\n:'))
    if b==1:
        admin112a() 
    elif b==2:
        admin112b() 
    elif b==3:
        admin112c() 
    elif b==4:
        admin112d() 
    else:
        return





#option:增加、刪除、修改與查詢 5 in 1
#1:add sql, beta .py file admin112a.py
#2:delete sql, beta .py file admin112b.py
#3:edit sql, beta .py file admin112c.py
#4:list database, beta .py file admin112d.py
#5:exit to adminmod()
