
import sqlite3
import csv
from pathlib import Path
from lista_doble import ListaDoble


# ==========================================
# RUTA DE LA BASE DE DATOS
# ==========================================

RUTA_BD = Path(__file__).with_name("banco.db")


# ==========================================
# REGISTRAR UN NUEVO CLIENTE
# ==========================================

def registrar_cliente():

    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()

    print("\n--- REGISTRAR NUEVO CLIENTE ---")

    documento = input("Documento: ").strip()
    nombre = input("Nombre: ").strip()
    apellidos = input("Apellidos: ").strip()
    telefono = input("Telefono (opcional): ").strip()
    correo = input("Correo (opcional): ").strip()

    if not documento or not nombre or not apellidos:
        print("Error: los campos obligatorios no pueden estar vacios.")
        conexion.close()
        return

    cursor.execute(
        "SELECT id FROM clientes WHERE documento = ?",
        (documento,)
    )

    if cursor.fetchone() is not None:
        print("Ya existe un cliente con ese documento.")
        conexion.close()
        return

    cursor.execute("""
        INSERT INTO clientes
        (documento, nombre, apellidos, telefono, correo)
        VALUES (?, ?, ?, ?, ?)
    """, (
        documento,
        nombre,
        apellidos,
        telefono or None,
        correo or None
    ))

    conexion.commit()

    cliente_id = cursor.lastrowid

    nuevo_cliente = (
        cliente_id,
        documento,
        nombre,
        apellidos,
        telefono or None,
        correo or None
    )

    lista.agregar(nuevo_cliente)

    print("\nCliente registrado correctamente.")
    print("ID asignado:", cliente_id)
    print("Cliente agregado a la lista doble.")
    print("Total de clientes en memoria:", lista.tamano)

    conexion.close()


# ==========================================
# REGISTRAR UNA NUEVA CUENTA
# ==========================================

def registrar_cuenta():

    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()

    print("\n--- REGISTRAR NUEVA CUENTA ---")

    cliente_id = input("ID del cliente: ").strip()

    cursor.execute(
        "SELECT id, nombre, apellidos FROM clientes WHERE id = ?",
        (cliente_id,)
    )

    cliente = cursor.fetchone()

    if cliente is None:
        print("No existe un cliente con ese ID.")
        conexion.close()
        return

    print("Cliente:", cliente[1], cliente[2])

    numero_cuenta = input("Numero de cuenta: ").strip()

    if not numero_cuenta:
        print("El numero de cuenta es obligatorio.")
        conexion.close()
        return

    cursor.execute(
        "SELECT id FROM cuentas WHERE numero_cuenta = ?",
        (numero_cuenta,)
    )

    if cursor.fetchone() is not None:
        print("Ese numero de cuenta ya existe.")
        conexion.close()
        return

    tipo = input("Tipo (AHORROS/CORRIENTE): ").strip().upper()

    if tipo not in ("AHORROS", "CORRIENTE"):
        print("Tipo de cuenta no valido.")
        conexion.close()
        return

    try:
        saldo = float(input("Saldo inicial: "))

        if saldo < 0:
            print("El saldo no puede ser negativo.")
            conexion.close()
            return

    except ValueError:
        print("El saldo debe ser un numero valido.")
        conexion.close()
        return

    cursor.execute("""
        INSERT INTO cuentas
        (cliente_id, numero_cuenta, tipo, saldo)
        VALUES (?, ?, ?, ?)
    """, (cliente_id, numero_cuenta, tipo, saldo))

    conexion.commit()

    print("Cuenta registrada correctamente.")
    print("ID de cuenta:", cursor.lastrowid)

    conexion.close()


# ==========================================
# ELIMINAR UN CLIENTE
# ==========================================

def eliminar_cliente():

    conexion = sqlite3.connect(RUTA_BD)
    conexion.execute("PRAGMA foreign_keys = ON")

    cursor = conexion.cursor()

    print("\n--- ELIMINAR CLIENTE ---")

    documento = input("Documento del cliente: ").strip()

    cursor.execute("""
        SELECT id, nombre, apellidos
        FROM clientes
        WHERE documento = ?
    """, (documento,))

    cliente = cursor.fetchone()

    if cliente is None:
        print("No existe un cliente con ese documento.")
        conexion.close()
        return

    cliente_id, nombre, apellidos = cliente

    cursor.execute("""
        SELECT COUNT(*)
        FROM cuentas
        WHERE cliente_id = ?
    """, (cliente_id,))

    cantidad_cuentas = cursor.fetchone()[0]

    print("\nCliente encontrado:")
    print("Nombre:", nombre, apellidos)
    print("ID:", cliente_id)
    print("Cuentas asociadas:", cantidad_cuentas)

    confirmacion = input(
        "\n¿Desea eliminar este cliente y sus cuentas? (S/N): "
    ).strip().upper()

    if confirmacion == "S":

        cursor.execute(
            "DELETE FROM clientes WHERE id = ?",
            (cliente_id,)
        )

        conexion.commit()

        eliminado = lista.eliminar_por_id(cliente_id)

        print("\nCliente eliminado correctamente.")

        if cantidad_cuentas > 0:
            print("Tambien se eliminaron sus cuentas asociadas.")

        if eliminado:
            print("Nodo eliminado de la lista doble.")
        else:
            print("El cliente no estaba en la lista en memoria.")

        print("Total de clientes en memoria:", lista.tamano)

    else:
        print("Operacion cancelada. No se eliminaron los datos.")

    conexion.close()


# ==========================================
# CONSULTAR CUENTAS Y SALDOS DE UN CLIENTE
# ==========================================

def consultar_cuentas_cliente():

    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()

    print("\n--- CONSULTAR CUENTAS DEL CLIENTE ---")

    documento = input("Documento del cliente: ").strip()

    cursor.execute("""
        SELECT
            clientes.id,
            clientes.nombre,
            clientes.apellidos,
            cuentas.numero_cuenta,
            cuentas.tipo,
            cuentas.saldo,
            cuentas.activa
        FROM clientes
        LEFT JOIN cuentas
            ON clientes.id = cuentas.cliente_id
        WHERE clientes.documento = ?
    """, (documento,))

    resultados = cursor.fetchall()
    conexion.close()

    if not resultados:
        print("No se encontro el cliente.")
        return

    cliente = resultados[0]

    print("\n--- INFORMACION DEL CLIENTE ---")
    print("ID:", cliente[0])
    print("Nombre:", cliente[1], cliente[2])

    print("\n--- CUENTAS ASOCIADAS ---")

    tiene_cuentas = False

    for cuenta in resultados:

        if cuenta[3] is not None:

            tiene_cuentas = True

            estado = "Activa" if cuenta[6] == 1 else "Inactiva"

            print("\nNumero de cuenta:", cuenta[3])
            print("Tipo:", cuenta[4])
            print("Saldo: ${:,.2f}".format(cuenta[5]))
            print("Estado:", estado)

    if not tiene_cuentas:
        print("Este cliente no tiene cuentas registradas.")


# ==========================================
# CARGAR CLIENTES DESDE SQLITE
# ==========================================

conexion = sqlite3.connect(RUTA_BD)
cursor = conexion.cursor()

lista = ListaDoble()

cursor.execute("""
    SELECT id, documento, nombre, apellidos, telefono, correo
    FROM clientes
""")

clientes = cursor.fetchall()

for cliente in clientes:
    lista.agregar(cliente)

conexion.close()


# ==========================================
# MOSTRAR CLIENTES
# ==========================================

print("\n--- CLIENTES CARGADOS DESDE SQLITE ---")
lista.mostrar()

print("\nTotal de clientes:", lista.tamano)


# ==========================================
# RECORRIDO INVERSO
# ==========================================

print("\n--- RECORRIDO INVERSO ---")
lista.mostrar_inverso()


# ==========================================
# COMPARACION DE BUSQUEDAS
# ==========================================

print("\n--- COMPARACION DE BUSQUEDAS ---")

documentos = []
actual = lista.cabeza

while actual is not None:
    documentos.append(str(actual.cliente[1]).strip())
    actual = actual.siguiente

if len(documentos) == 0:

    print("No hay clientes para realizar las pruebas.")

else:

    documentos_prueba = [
        ("Primer cliente", documentos[0]),
        ("Cliente del medio", documentos[len(documentos) // 2]),
        ("Ultimo cliente", documentos[-1]),
        ("Cliente inexistente", "DOCUMENTO_INEXISTENTE")
    ]

    for descripcion, documento in documentos_prueba:

        print("\n========================================")
        print(descripcion)
        print("Documento buscado:", documento)

        print("\n--- BUSQUEDA LINEAL ---")

        resultado_lineal = lista.buscar_lineal(documento)

        if resultado_lineal is not None:
            print("Registro:", resultado_lineal)

        print("\n--- BUSQUEDA BINARIA ---")

        resultado_binario = lista.buscar_binaria(documento)

        if resultado_binario is not None:
            print("Registro:", resultado_binario)


# ==========================================
# ORDENAMIENTO MERGE SORT
# ==========================================

print("\n--- ORDENAMIENTO MERGE SORT ---")

lista.merge_sort()

print("\nClientes ordenados alfabeticamente por apellidos y nombre:")
lista.mostrar()

print("\nTotal de clientes:", lista.tamano)


# ==========================================
# EXPORTAR CLIENTES A CSV
# ==========================================

print("\n--- EXPORTAR CLIENTES A CSV ---")

ruta_csv = Path(__file__).with_name("clientes.csv")

with open(ruta_csv, "w", newline="", encoding="utf-8-sig") as archivo:

    escritor = csv.writer(archivo)

    escritor.writerow([
        "ID",
        "Documento",
        "Nombre",
        "Apellidos",
        "Telefono",
        "Correo"
    ])

    actual = lista.cabeza

    while actual is not None:
        escritor.writerow(actual.cliente)
        actual = actual.siguiente

print("Clientes exportados correctamente a clientes.csv")


# ==========================================
# MENU DE OPERACIONES
# ==========================================

print("\n--- OPERACIONES DEL BANCO ---")
print("1. Registrar cliente")
print("2. Registrar cuenta")
print("3. Eliminar cliente")
print("4. Consultar cuentas y saldos de un cliente")
print("0. Salir")

opcion = input("Seleccione una opcion: ")

if opcion == "1":

    registrar_cliente()

elif opcion == "2":

    registrar_cuenta()

elif opcion == "3":

    eliminar_cliente()

elif opcion == "4":

    consultar_cuentas_cliente()

elif opcion == "0":

    print("Programa finalizado.")

else:

    print("Opcion no valida.")
