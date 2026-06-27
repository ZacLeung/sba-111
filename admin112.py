#商品維護
from admin111 import *
from admin112a import*
from admin112b import*
from admin112c import*
from admin112d import*
#option:增加、刪除、修改與查詢 5 in 1
#1:add sql, beta .py file admin112a.py
#2:delete sql, beta .py file admin112b.py
#3:edit sql, beta .py file admin112c.py
#4:list database, beta .py file admin112d.py
#5:exit to adminmod()

def admin112():
    b=int(input('1:增加\n2:刪除\n3:修改\n4:查詢\n5:exit\n:'))
    if b==1:
        admin112a() #complete
    elif b==2:
        admin112b() #complete
    elif b==3:
        admin112c() #complete
    elif b==4:
        admin112d() #complete
    else:
        return

#complete