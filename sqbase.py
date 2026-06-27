import sqlite3

class DatabaseManager:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.reconnect()

    def reconnect(self):
        # 加上 check_same_thread=False 防止多檔案執行時的執行緒錯誤
        self.conn = sqlite3.connect('vending.db', check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def ping(self):
        """測試連線是否存活，死了就立刻急救"""
        try:
            self.conn.execute("SELECT 1")
        except:
            self.reconnect()

# 建立一個隱藏的資料庫管理員
_db = DatabaseManager()

class SafeConnection:
    def __getattr__(self, item):
        _db.ping()
        # 👑 關鍵殺手鐧：攔截其他檔案的 close() 指令，讓它變成「假動作」！
        if item == 'close':
            return lambda: None 
        return getattr(_db.conn, item)

class SafeCursor:
    def __getattr__(self, item):
        _db.ping()
        # 同樣攔截 cursor 的 close
        if item == 'close':
            return lambda: None
        # 將 execute, fetchall 等指令，動態轉交給「真正活著的」cursor
        return getattr(_db.cursor, item)

# 匯出安全分身，完美欺騙其他檔案 (user112.py 等)
conn = SafeConnection()
cursor = SafeCursor()