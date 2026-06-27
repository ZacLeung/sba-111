from sqbase import conn, cursor
cursor.execute("SELECT price FROM products WHERE pid = ?", (1,))
product = cursor.fetchone()
if product:111
print(f"價格是: {product['price']}")