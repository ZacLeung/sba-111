from admin112 import*
from admin113 import*
from admin114 import*
from home import *
def adminmod():
    aaa=int(input('1:商品維護\n2:硬幣存倉管理\n3:數據報表\n4:exit\n:'))
    if aaa==1:
        admin112() #complete
    elif aaa==2:
        admin113() #complete
    elif aaa==3:
        admin114()
    else:
        return
    adminmod()
