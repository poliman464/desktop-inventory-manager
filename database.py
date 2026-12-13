#----- file's libraries -----#
import sqlite3
import funcs

#----- file's constants -----#

INVALID_DB_CHAR = " "
VALID_COLUMNS = ["prod_id", "prod_code", "prod_stock", "prod_price", "prod_desc"]

#----- file's functions -----#

def valid_str (invalid_par, msg):

    us_str = input(msg)

    while invalid_par in us_str:
            us_str = input("Error. Introduzca nuevamente: ")

    return us_str

def par_sel (col):
    if col == "prod_stock":
        param = funcs.iv_int(-1, "Ingrese el stock: ", "Valor de stock inválido. Ingrese nuevamente: ")
    elif col == "prod_price":
        param = funcs.iv_float(-1, "Ingrese el precio: ", "Valor de precio inválido. Ingrese nuevamente: ")
    elif col == "prod_desc":
        param = funcs.iv_str("Ingrese la descripción del producto", "Inválido. Ingrese neuvamente: ")
    elif col == "prod_code":
        param = funcs.iv_str("Ingrese el identificador del producto", "Inválido. Ingrese neuvamente: ")
    else:
        param = funcs.iv_int(0, "Ingrese el ID del producto", "ID inválido. Ingrese nuevamente:")

    return param 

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

    return cursor.rowcount

def srchs_prod (cursor, col_par, srch_par):
    cursor.execute(f"SELECT * FROM productos WHERE {col_par} = ?", (srch_par,))

    return cursor.fetchall()

def update_prod (cursor, upd_par, upd_col, col_cond, par_cond):
    cursor.execute(f"UPDATE productos SET {upd_col} = ? WHERE {col_cond} = ?", (upd_par, par_cond))

    return cursor.rowcount

def check_add (db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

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
    except (sqlite3.IntegrityError, ValueError):
        print("Hubo un error...")

    conn.commit()
    conn.close()

def check_del (db):

    fail = 0

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    prod_code = input("Seleccione el producto a eliminar o 'salir' para cancelar operación: ")
    prod_code = prod_code.strip()

    if prod_code != "salir":
        fail = del_prod(cursor, prod_code)

        if fail > 0:
            print("Producto eliminado con éxito...")
        else:
            print("Producto no encontrado. No se borraron productos...")

    conn.commit()
    conn.close()

def check_srch (db):

    rows = []

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    column_par = funcs.iv_str("Ingrese la el dato por el cual filtrar", "Inválido. Ingrese nuevamente: ")

    if column_par in VALID_COLUMNS:

        parameter = par_sel(column_par)
        rows = srchs_prod(cursor, column_par, parameter)

        if len(rows) <= 0:
            print("Producto no encontrado...")

    else:
        print("El filtro elegido no existe...")

    conn.close()

    return rows

#----- main file's program -----#
name = valid_str(INVALID_DB_CHAR, "Introduzca el nombe de su archivo sin espacios: ")

data_base = create_db(name)

print(data_base)