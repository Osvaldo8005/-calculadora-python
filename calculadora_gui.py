import tkinter as tk

def convertir_numero(valor):
    """Convierte string a float, aceptando coma o punto como decimal."""
    if not valor or not valor.strip():
        raise ValueError("Campo vacío")
    return float(valor.strip().replace(",", "."))

def calcular():
    try:
        # Leer y limpiar entradas (acepta coma o punto como decimal)
        n1 = convertir_numero(entry1.get())
        n2 = convertir_numero(entry2.get())
        op = operacion_var.get()

        # Realizar operación
        if op == "suma":
            res = n1 + n2
        elif op == "resta":
            res = n1 - n2
        elif op == "multiplicar":
            res = n1 * n2
        elif op == "dividir":
            if n2 == 0:
                resultado_label.config(text="❌ Error: División por cero", fg="red", bg="#e9ecef")
                return
            res = n1 / n2
        else:
            resultado_label.config(text="❌ Operación no válida", fg="red", bg="#e9ecef")
            return

        # Mostrar resultado
        resultado_label.config(
            text=f"✅ {n1} {op} {n2} = {res}",
            fg="darkgreen",
            bg="#e9ecef"
        )

    except ValueError:
        resultado_label.config(text="❌ Error: Ingresa números válidos", fg="red", bg="#e9ecef")

# Crear ventana principal
root = tk.Tk()
root.title("Calculadora Básica con Botones")
root.geometry("400x420")
root.minsize(380, 420)
root.configure(bg="#f8f9fa")
root.lift()  # Traer ventana al frente (útil en Windows)

# Título
tk.Label(
    root,
    text="=== CALCULADORA BÁSICA ===",
    font=("Arial", 14, "bold"),
    bg="#f8f9fa"
).pack(pady=10)

# Primer número
tk.Label(root, text="Primer número:", bg="#f8f9fa").pack()
entry1 = tk.Entry(root, font=("Arial", 12), width=20)
entry1.pack(pady=5)

# Segundo número
tk.Label(root, text="Segundo número:", bg="#f8f9fa").pack()
entry2 = tk.Entry(root, font=("Arial", 12), width=20)
entry2.pack(pady=5)

# Operación (radiobuttons)
operacion_var = tk.StringVar(value="suma")
tk.Label(root, text="Operación:", bg="#f8f9fa").pack()
for op in ["suma", "resta", "multiplicar", "dividir"]:
    tk.Radiobutton(
        root,
        text=op,
        variable=operacion_var,
        value=op,
        bg="#f8f9fa",
        font=("Arial", 10)
    ).pack(anchor="w")

# Botón Calcular
tk.Button(
    root,
    text="Calcular",
    command=calcular,
    bg="#28a745",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(pady=15)

# Zona de resultado (marco visible para que siempre se vea)
frame_resultado = tk.Frame(root, bg="#e9ecef", relief="ridge", bd=2)
frame_resultado.pack(pady=10, padx=20, fill="x")
resultado_label = tk.Label(
    frame_resultado,
    text="El resultado aparecerá aquí",
    font=("Arial", 12, "bold"),
    bg="#e9ecef",
    fg="#6c757d"
)
resultado_label.pack(pady=12, padx=15)

# Iniciar la aplicación
root.mainloop()