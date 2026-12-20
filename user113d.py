from sqbase import conn, cursor
def user113d(pid, change, paid):
    cursor.execute(
        "INSERT INTO transactions (pid, paid, change, tdate) VALUES (?, ?, ?, CURRENT_TIMESTAMP);",
        (pid, paid, change),
    )
    conn.commit()
    cursor.execute(
        """
        SELECT products.name, transactions.paid, transactions.change, transactions.tdate
        FROM transactions
        JOIN products ON transactions.pid = products.pid
        ORDER BY transactions.tid DESC
        LIMIT 1;
        """
    )
    last_record = cursor.fetchone()
    if last_record:
        record = list(last_record)
        print(
            f"\n=== RECEIPT ===\nItem   : {record[0]}\nPaid   : ${record[1]}\n Change : ${record[2]}\nTime   : {record[3]}\n===============\n"
        )