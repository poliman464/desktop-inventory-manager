#----- file's libraries -----#
import sqlite3

#----- file's constants -----#

INVALID_DB_CHAR = " "

#----- file's functions -----#

def valid_str (invalid_par, msg):

    us_str = input(msg)

    while invalid_par in us_str:
            us_str = input("Error. Introduzca nuevamente: ")

    return us_str


def create_db (name):
    
    if not name.endswith(".db"):
        name = name + ".db"

    conn = sqlite3.connect(name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            prod_id INTEGER PRIMARY KEY AUTOINCREMENT,
            prod_code TEXT NOT NULL UNIQUE,
            prod_stock INTEGER NOT NULL DEFAULT 0 CHECK (prod_stock >= 0),
            prod_price REAL NOT NULL DEFAULT 0 CHECK (prod_price >= 0),
            prod_desc TEXT NOT NULL DEFAULT 'unspecified'
        )
    """)

    conn.commit()
    conn.close()

    return name

#----- main file's program -----#
name = valid_str(INVALID_DB_CHAR, "Introduzca el nombe de su archivo sin espacios: ")

data_base = create_db(name)

print(data_base)