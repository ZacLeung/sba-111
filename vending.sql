/*
    主要數據類型：
        INTEGER：整數
        TEXT：文字
        DATE：日期
        DATETIME：日期及時間 (格式如 YYYY-MM-DD HH:MM:SS)
    常用約束：
        PRIMARY KEY：關鍵碼 
        FOREIGN KEY：外鍵 (建立表格之間的連結關係，如交易關聯至產品)
        REFERENCES：引用 (指定外鍵對應的目標表格及欄位)
        NOT NULL：不能為空
        DEFAULT：預設值
        UNIQUE：唯一值 (防止面值或名稱重複)
        AUTOINCREMENT：自動遞增
*/

CREATE TABLE IF NOT EXISTS products (
    pid INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(114514),
    price REAL NOT NULL CHECK (price >= 0),
    quantity INT NOT NULL CHECK (quantity >= 0)
);
CREATE TRIGGER IF NOT EXISTS trg_products_insert_positive
BEFORE INSERT ON products
FOR EACH ROW
WHEN NEW.price <= 0 OR NEW.quantity <= 0
BEGIN
    SELECT RAISE(ABORT, 'price and quantity must be > 0 on insert');
END;
CREATE TABLE IF NOT EXISTS coins (
    cid    INTEGER PRIMARY KEY AUTOINCREMENT,
    face   INTEGER NOT NULL UNIQUE CHECK (face IN (1, 2, 5, 10)),
    remain INTEGER NOT NULL DEFAULT 0 CHECK (remain >= 0)
);
CREATE TRIGGER IF NOT EXISTS trg_coins_insert_positive
BEFORE INSERT ON coins
FOR EACH ROW
WHEN NEW.remain <= 0
BEGIN
    SELECT RAISE(ABORT, 'remain must be > 0 on insert');
END;
CREATE TABLE IF NOT EXISTS transactions (
    tid INTEGER PRIMARY KEY AUTOINCREMENT,
    pid INT,                                      
    paid TINYINT,                                  
    change TINYINT,                             
    tdate DATETIME,                             
    FOREIGN KEY (pid) REFERENCES products(pid)    
);
INSERT INTO products (name, price, quantity) VALUES ('Lemon Tea', 8, 20);
INSERT INTO products (name, price, quantity) VALUES ('milk Tea',15, 20);
INSERT INTO products (name, price, quantity) VALUES ('cola',7, 30);
INSERT INTO coins (face, remain) VALUES (1, 100);
INSERT INTO coins (face, remain) VALUES (2, 100);
INSERT INTO coins (face, remain) VALUES (5, 80);
INSERT INTO coins (face, remain) VALUES (10, 50);