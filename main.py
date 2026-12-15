import os
import funcs
import database
import time

dbs = []

for f in os.listdir("."):
    if f.endswith(".db"):
        dbs.append(f)

print("-----Bienvenido al sistema de inventarios Bertuzzo's-----\n\n")

if len(dbs) == 0:
    name = database.valid_str(" ", "Ingrese el nombre de su base de datos: ")
    db = database.create_db(name)
else:
    db = dbs[0]

op = funcs.iv_int(0, "\nIngrese 0 para salir\n 1 para añadir producto\n 2 para visualizar producto\n 3 para actualizar producto\n 4 para eliminar producto\n--> ", "Opción fuera de rango")

while op:
    if op == 1:
        database.check_add(db)
    elif op == 2:
        database.check_srch(db)
    elif op == 3:
        database.check_upd(db)
    elif op == 4:
        database.check_del(db)

    time.sleep(1)
    rows = database.visualize_whole_table(db)
    print("")
    database.show_rows(rows)
    input("\nPresione enter para continuar...")

    op = funcs.iv_int(0, "\nIngrese 0 para salir\n 1 para añadir producto\n 2 para visualizar producto\n 3 para actualizar producto\n 4 para eliminar producto\n--> ", "Opción fuera de rango")