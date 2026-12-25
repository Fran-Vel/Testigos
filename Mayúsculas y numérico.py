import tkinter as tk
import ctypes

def capslock_activado():
    return bool(ctypes.windll.user32.GetKeyState(0x14) & 1)

def tecla_activada(codigo):
    return bool(ctypes.windll.user32.GetKeyState(codigo) & 1)

def actualizar():
    # BLOQUEO NUMÉRICO
    if tecla_activada(0x90):
        etiqueta_num.config(text="Teclado numérico activo", bg="#2E7D32", fg="white")
    else:
        etiqueta_num.config(text="Teclado numérico desactivado",bg="#4C4C4A", fg="white")
        
    # BLOQUEO MAYÚSCULAS
    if tecla_activada(0x14):
        etiqueta_mayus.config(text="Teclado en mayúsculas", bg="#7030A0", fg="white")
    else:
        etiqueta_mayus.config(text="Teclado en minúsculas", bg="#2660AA", fg="white")
    ventana.after(200, actualizar)


# Crear ventana
ventana = tk.Tk()

# Siempre visible
ventana.attributes("-topmost", True)

# Sin bordes
ventana.overrideredirect(True)

# Dimensiones
ancho = 210
alto_indicador = 30
alto_total = alto_indicador * 2

# Obtener resolución
pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

# Mantener el indicador de mayúsculas en su posición original
x = pantalla_ancho - ancho - 30
y = pantalla_alto - alto_indicador - 95 - alto_indicador

ventana.geometry(f"{ancho}x{alto_total}+{x}+{y}")

# Indicador numérico (ARRIBA)
etiqueta_num    = tk.Label(ventana, font=("Arial", 9, "bold"), fg="white")
etiqueta_num.pack(fill="both", expand=True)

# Indicador mayúsculas (ABAJO)
etiqueta_mayus = tk.Label(ventana, font=("Arial", 9, "bold"), fg="white")
etiqueta_mayus.pack(fill="both", expand=True)

# Iniciar
actualizar()

ventana.mainloop()
def actualizar():
    if capslock_activado():
        etiqueta.config(text="Teclado en mayúsculas", bg="#B52A29", fg="white")
        ventana.configure(bg="#C62828")
    else:
        etiqueta.config(text="Teclado en minúsculas", bg="#2E7D32", fg="white") 
        ventana.configure(bg="#2E7D32")
    ventana.after(200, actualizar)

# Crear ventana
ventana = tk.Tk()

# Siempre visible
ventana.attributes("-topmost", True)

# Sin bordes
ventana.overrideredirect(True)

# Dimensiones del indicador
ancho = 170
alto = 30

# Obtener resolución de pantalla
pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

# Posicionar en esquina inferior derecha
x = pantalla_ancho - ancho - 30
y = pantalla_alto - alto - 95

ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# Etiqueta
etiqueta = tk.Label(ventana, font=("Arial", 9, "bold"), fg="white")
etiqueta.pack(expand=True, fill="both")

# Iniciar actualización
actualizar()
ventana.mainloop()