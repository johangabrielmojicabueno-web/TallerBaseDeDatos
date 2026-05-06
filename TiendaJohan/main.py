import tkinter as tk
from views.producto_view import ventana_productos
from views.cliente_view import ventana_clientes
from utils.reportes import *

def mostrar_reportes():
    rep = tk.Toplevel()
    rep.title("Reportes")

    tk.Label(rep, text=f"Total Inventario: {total_inventario()}").pack()
    tk.Label(rep, text=f"Stock Bajo: {stock_bajo()}").pack()
    tk.Label(rep, text=f"Total Compras Clientes: {total_clientes()}").pack()

    for cat, val in total_por_categoria():
        tk.Label(rep, text=f"{cat}: {val}").pack()

root = tk.Tk()
root.title("Sistema Tienda")

tk.Button(root, text="Productos", command=ventana_productos).pack()
tk.Button(root, text="Clientes", command=ventana_clientes).pack()
tk.Button(root, text="Reportes", command=mostrar_reportes).pack()

root.mainloop()