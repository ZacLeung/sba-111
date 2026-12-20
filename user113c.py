from sqbase import conn, cursor
from user113e import *
def user113c(c,a):
    if c<0:
        print('invalid change amount')
        return
    cursor.execute("SELECT face, remain FROM coins")
    rows = cursor.fetchall()
    i = {10:0,5:0,2:0,1:0}
    for row in rows:
        face = int(row['face'])
        if face in i:
            i[face]=max(0,int(row['remain']))
    d=e=f=g=0
    h=c
    while h > 0:
        if h >= 10 and i[10]>d:
            h-=10
            d+=1
        elif h>=5 and i[5]>e:
            h-=5
            e+=1
        elif h>=2 and i[2]>f:
            h-=2
            f+=1
        elif h>=1 and i[1]>g:
            h-=1
            g+= 1
        else:
            from home import homepage
            print('not enough coin to refund, please retake the payment')
            homepage()
            return
    print('refund: $10 x',d,',$5 x',e,',$2 x',f,',$1 x',g)
    user113e(a,d,e,f,g)




#receipt, def on user113d
#change coin, def on