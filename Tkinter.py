import tkinter as tk
from tkinter import messagebox

# --- Funciones ---
def agregar_dato():
    dato = entrada.get().strip()
    if dato:  # Si no está vacío
        lista_datos.insert(tk.END, dato)  # Añade al final de la lista
        entrada.delete(0, tk.END)  # Limpia el campo de texto
    else:
        messagebox.showwarning("Advertencia", "Por favor, ingrese un dato antes de agregar.")

def limpiar_dato():
    # Si hay algún elemento seleccionado en la lista, se borra
    seleccion = lista_datos.curselection()
    if seleccion:
        lista_datos.delete(seleccion)
    else:
        # Si no hay selección, solo limpia el campo de texto
        entrada.delete(0, tk.END)

# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Gestor de Datos")
ventana.geometry("400x300")  # Tamaño de la ventana

# --- Etiqueta ---
label = tk.Label(ventana, text="Ingrese un dato:")
label.pack(pady=5)

# --- Campo de texto ---
entrada = tk.Entry(ventana, width=40)
entrada.pack(pady=5)

# --- Botón Agregar ---
btn_agregar = tk.Button(ventana, text="Agregar", command=agregar_dato)
btn_agregar.pack(pady=5)

# --- Lista para mostrar datos ---
lista_datos = tk.Listbox(ventana, width=40, height=10)
lista_datos.pack(pady=5)

# --- Botón Limpiar ---
btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_dato)
btn_limpiar.pack(pady=5)

# --- Iniciar la aplicación ---
ventana.mainloop()

