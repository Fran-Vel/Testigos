import tkinter as tk
import ctypes

def capslock_activado():
    return bool(ctypes.windll.user32.GetKeyState(0x14) & 1)

def actualizar():
    if capslock_activado():
        if not ventana.winfo_viewable():
            ventana.deiconify()
        etiqueta.config(
            text="Teclado en mayúsculas",
            bg="#B52A29",
            fg="white"
        )
    else:
        ventana.withdraw()

    ventana.after(200, actualizar)


# Crear ventana
ventana = tk.Tk()

# Siempre visible y sin bordes
ventana.attributes("-topmost", True)
ventana.overrideredirect(True)

# Dimensiones
ancho = 210
alto = 30

# Obtener resolución
pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

# Posición inferior derecha
x = pantalla_ancho - ancho - 30
y = pantalla_alto - alto - 95

ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# Etiqueta
etiqueta = tk.Label(
    ventana,
    text="Teclado en mayúsculas",
    font=("Arial", 9, "bold"),
    bg="#B52A29",
    fg="white"
)
etiqueta.pack(fill="both", expand=True)

# Iniciar actualización
actualizar()

ventana.mainloop()