# 需匯入 sqlite3 模組, 讓程式能使用 SQL 功能
import sqlite3
from admin011 import *
from admin011a import *
from user111 import*
from sqbase import conn, cursor

# ... 在這裡執行你的 SQL 指令 ...
def homepage():
    admin011a()
    u=int(input("admin mod:1 \n user mod:2 \n mod:"))
    if u==1:
        admin011() #login
    elif u==2:
        user111() #run user mod
    homepage() #rerun def
conn.close() # 完成後必須關閉連線