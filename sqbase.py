import sqlite3
class DatabaseManager:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.reconnect()
    def reconnect(self):
        self.conn = sqlite3.connect('vending.db', check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
    def ping(self):
        try:
            self.conn.execute('SELECT 1')
        except:
            self.reconnect()
_db = DatabaseManager()
class SafeConnection:
    def __getattr__(self, item):
        _db.ping()
        if item == 'close':
            return lambda: None 
        return getattr(_db.conn, item)
class SafeCursor:
    def __getattr__(self, item):
        _db.ping()
        if item == 'close':
            return lambda: None
        return getattr(_db.cursor, item)
conn = SafeConnection()
cursor = SafeCursor()

