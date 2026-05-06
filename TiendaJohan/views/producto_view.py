import tkinter as tk
from tkinter import ttk
from controllers.producto_controller import *

def ventana_productos():
    ventana = tk.Toplevel()
    ventana.title("Productos")

    nombre = tk.Entry(ventana)
    precio = tk.Entry(ventana)
    stock = tk.Entry(ventana)
    categoria = tk.Entry(ventana)

    tk.Label(ventana, text="Nombre").grid(row=0, column=0)
    nombre.grid(row=0, column=1)

    tk.Label(ventana, text="Precio").grid(row=1, column=0)
    precio.grid(row=1, column=1)

    tk.Label(ventana, text="Stock").grid(row=2, column=0)
    stock.grid(row=2, column=1)

    tk.Label(ventana, text="Categoria").grid(row=3, column=0)
    categoria.grid(row=3, column=1)

    tree = ttk.Treeview(ventana, columns=("ID","Nombre","Precio","Stock","Categoria"), show="headings")
    for col in ("ID","Nombre","Precio","Stock","Categoria"):
        tree.heading(col, text=col)
    tree.grid(row=6, column=0, columnspan=2)

    def cargar():
        for i in tree.get_children():
            tree.delete(i)
        for p in obtener_productos():
            tree.insert("", tk.END, values=p)

    def guardar():
        crear_producto(nombre.get(), float(precio.get()), int(stock.get()), categoria.get())
        cargar()

    def eliminar():
        item = tree.selection()
        if item:
            id = tree.item(item)["values"][0]
            eliminar_producto(id)
            cargar()

    tk.Button(ventana, text="Guardar", command=guardar).grid(row=4, column=0)
    tk.Button(ventana, text="Eliminar", command=eliminar).grid(row=4, column=1)
    tk.Button(ventana, text="Cargar", command=cargar).grid(row=5, column=0)

    cargar()