#----- file's libraries -----#
import sqlite3
import funcs

#----- file's constants -----#

INVALID_DB_CHAR = " "
VALID_COLUMNS = ["prod_id", "prod_code", "prod_stock", "prod_price", "prod_desc"]

#----- file's functions -----#

def valid_str (invalid_par, msg):

    us_str = funcs.iv_str(msg, "No se permiten nombres vacios. Ingrese nuevamente: ")

    while invalid_par in us_str:
            us_str = input("Error. Introduzca nuevamente: ")

    return us_str

def par_sel (col):
    if col == "prod_stock":
        param = funcs.iv_int(0, "Ingrese el stock: ", "Valor de stock inválido. Ingrese nuevamente: ")
    elif col == "prod_price":
        param = funcs.iv_float(0, "Ingrese el precio: ", "Valor de precio inválido. Ingrese nuevamente: ")
    elif col == "prod_desc":
        param = funcs.iv_str("Ingrese la descripción del producto: ", "Inválido. Ingrese neuvamente: ")
    elif col == "prod_code":
        param = funcs.iv_str("Ingrese el identificador del producto: ", "Inválido. Ingrese neuvamente: ")
    else:
        param = funcs.iv_int(1, "Ingrese el ID del producto: ", "ID inválido. Ingrese nuevamente:")

    return param 

def show_rows (rows):
    for row in rows:
        print(f"id: {row[0]}\n code: {row[1]}\nstock: {row[2]}\nprice: {row[3]}\ndescription: {row[4]}\n")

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

def visualize_whole_table(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")
    my_list = cursor.fetchall()
    
    conn.close()

    return my_list

def update_prod (cursor, upd_col, upd_par, cond_par):
    cursor.execute(f"UPDATE productos SET {upd_col} = ? WHERE prod_code = ?", (upd_par, cond_par))

    return cursor.rowcount

def check_add (db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    prod_code = funcs.iv_str("Ingrese el código de su producto: ", "Error. Ingrese nuevamente: ")
    prod_stock = funcs.iv_int(0, "Ingrese el stock disponible de su producto: ", "Error. Ingrese nuevamente: ")
    prod_price = funcs.iv_float(0, "Ingrese el precio de su producto: ", "Error. Ingrese nuevamente: ")
    prod_desc = funcs.iv_str("Ingrese la descripción de su producto: ", "Error. Ingrese nuevamente: ")

    try:
        add_prod(cursor, prod_code, prod_stock, prod_price, prod_desc)
        print("Producto agregado con éxito...")
    except (sqlite3.IntegrityError, ValueError):
        print("Hubo un error...")

    conn.commit()
    conn.close()

def check_del (db):

    fail = 0

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    prod_code = funcs.iv_str("Ingrese el código del producto que desea eliminar: ", "Error. Ingrese nuevamente: ")
    prod_code = prod_code.strip()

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

    column_par = funcs.iv_str("Ingrese la el dato por el cual filtrar: ", "Inválido. Ingrese nuevamente: ")

    if column_par in VALID_COLUMNS:

        parameter = par_sel(column_par)
        rows = srchs_prod(cursor, column_par, parameter)

        if len(rows) <= 0:
            print("Producto no encontrado...")
        else:
            show_rows(rows)

    else:
        print("El filtro elegido no existe...")

    conn.close()

    return rows

def check_upd (db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    ccol = funcs.iv_str("Ingrese la columna que desea cambiar: ", "Inválido. Ingrese nuevamente: ")
    if ccol in VALID_COLUMNS and ccol != "prod_id":

        parameter = par_sel(ccol)

        condition = funcs.iv_str("Ingrese el código de producto: ", "Error. Ingrese nuevamente: ")

        try:
            fail = update_prod(cursor, ccol, parameter, condition)
            if fail > 0:
                print("Producto actualizado con éxito...")
            else:
                print("El producto ingresado no existe. No se actualizaron productos...")
        except sqlite3.IntegrityError:
            print("Ese código ya existe, no se permiten repetidos...")

    elif ccol == "prod_id":
        print("No se puede modificar el ID del producto...")
    else:
        print("La columna elegida no existe...")

    conn.commit()
    conn.close()

#----- main file's program -----#