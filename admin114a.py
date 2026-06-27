from sqbase import conn, cursor
def admin114a():
    print("\ncheck low stock:")
    a= 10 
    cursor.execute('''
        SELECT name, quantity 
        FROM products 
        WHERE quantity < ?;
    ''', (a,))
    product_rows = cursor.fetchall()
    if product_rows:
        print(f"\nitem stock lowser than {a}:")
        for row in product_rows:
            print(f"{row['name']} remain {row['quantity']})")
    else:
        print("\nno item low stock")
    b = 20  
    cursor.execute('''
        SELECT face, remain 
        FROM coins 
        WHERE remain < ? 
        ORDER BY face DESC;
    ''', (b,))
    c = cursor.fetchall()
    if c:
        print(f"\ncoin stock lower than {b}:")
        for row in c:
            print(f" ${row['face']} remain {row['remain']})")
    else:
        print("\nno coin low stock")
