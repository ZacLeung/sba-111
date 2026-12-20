
import sqlite3
from admin011 import *
from admin011a import *
from user111 import*
from sqbase import conn, cursor
def homepage():
    admin011a()
    u=int(input("admin mod:1 \n user mod:2 \n mod:"))
    if u==1:
        admin011()
    elif u==2:
        user111()
    homepage() 
conn.close()

