from sqbase import conn, cursor
from user113e import * 
def user113c(c,a):
    d=e=f=g=0
    while True:
        if c>=10:
            #return $10
            c-=10
            d=d+1
        elif c>=5:
            c-=5
            e=e+1
        elif c>=2:
            c-=2
            f=f+1
        elif c>=1:
            c-=1
            g=g+1
        if c==0:
            break
    print('refund:$10 x',d,',$5 x',e,',$2 x',f,',$1 x',g)
    user113e(a,d,e,f,g)
    #receipt, def on user113d
    #change coin, def on