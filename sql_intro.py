import sqlite3

#conn = sqlite3.connect("inventory.db")
conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS items ( id INTEGER PRIMARY KEY, name TEXT, price REAL)")
cur.execute("INSERT INTO items (name, price) VALUES (?, ?)", ("Сталевий меч", "8.5"))
cur.execute("INSERT INTO items (name, price) VALUES ('Велике зілля', 3.2)")
cur.execute("INSERT INTO items (name, price) VALUES ('Щит', 5.0)")
conn.commit()

for row in cur.execute("SELECT * FROM items"):
    print(" ", row, end="\t")

print()
print("Дорожчі за 4, від дешевших до дорожчих:")
for row in cur.execute("SELECT name, price FROM items WHERE price > 4 ORDER BY price"):
    print(" ", row, end="\t")

print()

conn.close()

conn = sqlite3.connect("first.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS products")
cur.execute(
    "CREATE TABLE products (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, price REAL, source TEXT)"
)

cur.execute("INSERT INTO products (title, price, source) VALUES (?,?,?)",
            ("A Light in the Attic", 51.77, "books"))
cur.execute("INSERT INTO products (title, price, source) VALUES (?,?,?)",
            ("Silver Pines", 22.26, "deals"))
cur.execute("INSERT INTO products (title, price, source) VALUES (?,?,?)",
            ("Soumission", 50.10, "books"))
conn.commit()

cur.execute("SELECT * FROM products")
for row in cur.fetchall():
    print(row)

cur.close()
conn.close()

import sqlite3

DB_PATH = "deals.db"


def connect(path=DB_PATH):
    return sqlite3.connect(path)


def create_tables(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            title     TEXT NOT NULL,
            price     REAL NOT NULL,
            currency  TEXT,
            old_price REAL,
            rating    REAL,
            source    TEXT
        )
        """
    )
    conn.commit()


def save_products(conn, products):
    conn.execute("DELETE FROM products")
    rows = [(p.title, p.price, p.currency, p.old_price, p.rating, p.source) for p in products]
    conn.executemany(
        "INSERT INTO products (title, price, currency, old_price, rating, source) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()
    return len(rows)

