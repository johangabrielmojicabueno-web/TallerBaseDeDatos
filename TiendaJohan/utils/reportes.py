from database.conexion import conectar

def valor_total_inventario():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(precio * stock) FROM productos")
    total = cursor.fetchone()[0]

    conn.close()
    return total

def productos_stock_bajo(limite=5):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM productos WHERE stock < %s", (limite,))
    cantidad = cursor.fetchone()[0]

    conn.close()
    return cantidad