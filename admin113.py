#硬幣存倉管理
from admin111 import *
from admin113a import *
from admin113b import *
def admin113():
    b=int(input('coin management\n1:check\n2:add\n3:exit'))
    if b==1:
        admin113a() 
    elif b==2:
        admin113b() 
    else:
        return





#option check or edit 3in1
#check:list database{coin}, option edit/adminmod(), beta.py file admin113a.py
#edit:edit sql, beta .py flie admin113b.py
#   (1):option coin price 4+ in 1
#   (2):choosed coin add value INT
#   (3):option 3in1: admin113b()/admin113a()/adminmod