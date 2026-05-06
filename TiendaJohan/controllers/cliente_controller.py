from database.conexion import conectar

def crear_cliente(nombre, apellidos, email, historial):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, apellidos, email, historial_compras) VALUES (%s,%s,%s,%s)",
        (nombre, apellidos, email, historial)
    )
    conn.commit()
    conn.close()

def obtener_clientes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes")
    datos = cursor.fetchall()
    conn.close()
    return datos

def eliminar_cliente(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id=%s", (id,))
    conn.commit()
    conn.close()