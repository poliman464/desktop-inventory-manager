#----- file's libraries -----#
import sqlite3

#----- file's constants -----#

INVALID_DB_CHAR = " "
VALID_COLUMNS = ["prod_id", "prod_code", "prod_stock", "prod_price", "prod_desc"]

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

def add_prod (cursor, prod_code, prod_stock, prod_price, prod_desc):
    cursor.execute("INSERT INTO productos (prod_code, prod_stock, prod_price, prod_desc) VALUES(?,?,?,?)", (prod_code, int(prod_stock), float(prod_price), prod_desc))

def del_prod (cursor, prod_code):
    cursor.execute("DELETE FROM productos WHERE prod_code = ?", (prod_code,))

def check_add (db):

    fail = 1

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    while fail:

        prod_code = input("Ingrese el codigo de su producto: ")
        prod_stock = input("Ingrese el stock de su producto: ")
        prod_price = input("Ingrese el precio de su producto: ")
        prod_desc = input("Ingrese una descripción para su producto: ")

        prod_code = prod_code.strip()
        prod_desc = prod_desc.strip()

        try:
            if not prod_code or not prod_desc:
                raise ValueError
            add_prod(cursor, prod_code, prod_stock, prod_price, prod_desc)
            fail = 0
        except (sqlite3.IntegrityError, ValueError):
            print("Hubo un error...")

    conn.commit()
    conn.close()

def check_del (db):

    fail = 1

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    prod_code = ""

    while fail and prod_code != "salir":

        prod_code = input("Seleccione el producto a eliminar o 'salir' para cancelar operación: ")
        prod_code = prod_code.strip()

        if prod_code != "salir":
            del_prod(cursor, prod_code)

            if cursor.rowcount > 0:
                fail = 0
            else:
                print("Producto no encontrado. No se borraron productos...")

    conn.commit()
    conn.close()

#----- main file's program -----#
name = valid_str(INVALID_DB_CHAR, "Introduzca el nombe de su archivo sin espacios: ")

data_base = create_db(name)

print(data_base)