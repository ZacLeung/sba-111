from sqbase import conn, cursor
from admin114a import *
def admin114():
    print("\nreport:")
    cursor.execute('''SELECT products.name, COUNT(transactions.tid) 
    as sales_count,SUM(transactions.paid - transactions.change) as 
    total_revenue FROM transactions JOIN products ON transactions.pid = products.pid 
    GROUP BY products.name;''')
    b = cursor.fetchall()
    g = 0
    if b:
        for row in b:
            c = row['name']
            d = row['sales_count']
            e = row['total_revenue']
            g += e
            print(f"item: {c: <10} | sold: {d} | income: ${e}")
        print("-" * 40)
        print(f"total sale: ${g}")
    else:
        print("no record")
    a=input('check remain with low i?\n 1=true 2=false')
    if a=='1':
        admin114a()
    else:
        return
