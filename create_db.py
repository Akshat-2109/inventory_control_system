import sqlite3

def create_db():

    con = sqlite3.connect("ics.db", timeout=10)
    cur = con.cursor()

    # ================= EMPLOYEE =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS employee(
        eid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        gender TEXT,
        contact TEXT,
        dob TEXT,
        doj TEXT,
        password TEXT,
        utype TEXT,
        address TEXT,
        salary REAL
    )
    """)

    # ================= SUPPLIER =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS supplier(
        sid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        contact TEXT,
        description TEXT
    )
    """)

    # ================= CATEGORY =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS category(
        cid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """)

    # ================= PRODUCT =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS product(
        pid INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER,
        supplier_id INTEGER,
        name TEXT,
        price REAL,
        qty INTEGER,
        status TEXT,
        FOREIGN KEY (category_id) REFERENCES category(cid),
        FOREIGN KEY (supplier_id) REFERENCES supplier(sid)
    )
    """)

    # ================= SALES =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sales(
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_no TEXT,
        pid INTEGER,
        price REAL,
        qty INTEGER,
        date TEXT,
        FOREIGN KEY (pid) REFERENCES product(pid)
    )
    """)

    con.commit()
    con.close()

    print("Database and tables created successfully")


create_db()