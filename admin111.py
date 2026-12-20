from admin112 import*
from admin113 import*
from admin114 import*
from admin012 import *
from home import *
def adminmod():
    aaa=int(input('1:item management\n2:coin management\n3:record\n4:add account\n5:exit\n:'))
    if aaa==1:
        admin112() 
    elif aaa==2:
        admin113() 
    elif aaa==3:
        admin114()
    elif aaa==4:
        admin012()
    else:
        return
    adminmod()
