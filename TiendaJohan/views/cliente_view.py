import tkinter as tk
from tkinter import ttk
from controllers.cliente_controller import *

def ventana_clientes():
    ventana = tk.Toplevel()
    ventana.title("Clientes")

    nombre = tk.Entry(ventana)
    apellidos = tk.Entry(ventana)
    email = tk.Entry(ventana)
    historial = tk.Entry(ventana)

    tk.Label(ventana, text="Nombre").grid(row=0, column=0)
    nombre.grid(row=0, column=1)

    tk.Label(ventana, text="Apellidos").grid(row=1, column=0)
    apellidos.grid(row=1, column=1)

    tk.Label(ventana, text="Email").grid(row=2, column=0)
    email.grid(row=2, column=1)

    tk.Label(ventana, text="Historial").grid(row=3, column=0)
    historial.grid(row=3, column=1)

    tree = ttk.Treeview(ventana, columns=("ID","Nombre","Apellidos","Email","Historial"), show="headings")
    for col in ("ID","Nombre","Apellidos","Email","Historial"):
        tree.heading(col, text=col)
    tree.grid(row=6, column=0, columnspan=2)

    def cargar():
        for i in tree.get_children():
            tree.delete(i)
        for c in obtener_clientes():
            tree.insert("", tk.END, values=c)

    def guardar():
        crear_cliente(nombre.get(), apellidos.get(), email.get(), float(historial.get()))
        cargar()

    def eliminar():
        item = tree.selection()
        if item:
            id = tree.item(item)["values"][0]
            eliminar_cliente(id)
            cargar()

    tk.Button(ventana, text="Guardar", command=guardar).grid(row=4, column=0)
    tk.Button(ventana, text="Eliminar", command=eliminar).grid(row=4, column=1)
    tk.Button(ventana, text="Cargar", command=cargar).grid(row=5, column=0)

    cargar()