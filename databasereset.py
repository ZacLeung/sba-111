import os
import sqlite3

def reset_database():
    """重設數據庫：使用 `vending.sql` 重新建立數據庫 `vending.db`。

    行為：
    - 若 `vending.sql` 不存在，會顯示錯誤並中止，不會改動數據庫。
    - 若 `vending.sql` 存在，會刪除舊的數據庫 `vending.db`（若存在），然後根據 SQL 檔案建立新的數據庫。
    """

    # 將外部 1)數據庫檔 及 2) SQL檔 定義為變數，方便後續使用
    db_file = 'vending.db'
    sql_file = 'vending.sql'

    # 檢查 SQL檔 是否存在，若不存在則不會重設
    if not os.path.exists(sql_file):
        print(f"錯誤：找不到初始化 SQL 檔案 {sql_file}。請提供該檔以重設資料庫。")
        return

    # 若舊的 數據庫檔 存在, 刪除它以確保完全重置
    if os.path.exists(db_file):
        os.remove(db_file)
        print(f"已刪除舊的資料庫檔案：{db_file}")

    # 建立對數據庫的連線
    conn = None
    conn = sqlite3.connect(db_file)
    
    # 建立 cursor 以執行 SQL 指令
    cursor = conn.cursor()

    # 讀取 .sql 檔案內容，並建立表格及插入數據
    with open(sql_file, 'r', encoding='utf-8') as f:
        sql_script = f.read()

    # 執行 SQL 指令來建立表格及插入數據
    cursor.executescript(sql_script)
    conn.commit()
    print(f"成功從 {sql_file} 建立表格及插入數據到資料庫 {db_file}。")

    # 關閉數據庫連線
    if conn:
        conn.close()

# 運行
if __name__ == "__main__":
    reset_database()