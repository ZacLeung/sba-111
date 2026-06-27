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

-- 1. 建立商品表
CREATE TABLE IF NOT EXISTS products (
    pid INTEGER PRIMARY KEY AUTOINCREMENT,
    name varchar(114514),                          -- 貨品名稱
    price REAL,                                     -- 貨品價格 (以整數表示，單位為元)                    
    quantity INT                                   -- 庫存量
);

-- 2. 建立硬幣表
CREATE TABLE IF NOT EXISTS coins (
    cid INTEGER PRIMARY KEY AUTOINCREMENT,
    face varchar(114514) UNIQUE,                   -- 硬幣面值
    remain   INT                                   -- 硬幣數量
);

-- 3. 建立交易表 (包含外鍵)
CREATE TABLE IF NOT EXISTS transactions (
    tid INTEGER PRIMARY KEY AUTOINCREMENT,
    pid INT,                                       -- 外鍵碼，連結至 products.pid
    paid TINYINT,                                  -- 支付金額
    change TINYINT,                                -- 找零金額
    tdate DATETIME,                                -- 交易日期及時間
    FOREIGN KEY (pid) REFERENCES products(pid)     -- 建立外鍵碼連結至 products.pid
);

-- 4. 插入初始測試數據
INSERT INTO products (name, price, quantity) VALUES ('Lemon Tea', 8, 20);
INSERT INTO products (name, price, quantity) VALUES ('milk Tea',15, 20);
INSERT INTO products (name, price, quantity) VALUES ('cola',7, 30);
INSERT INTO coins (face, remain) VALUES (1, 100);
INSERT INTO coins (face, remain) VALUES (2, 100);
INSERT INTO coins (face, remain) VALUES (5, 80);
INSERT INTO coins (face, remain) VALUES (10, 50);