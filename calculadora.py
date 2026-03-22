print("===CALCULADORA BÁSICA===")
num1 = float(input("Ingrese el primer número:"))
print("Número guardado:",num1)
num2 = float(input("Ingrese el segundo numero:"))
print("Número 2 guardado:",num2)
operacion = input ("Ingrese la operación(suma,resta,multiplicar,dividir):").strip().lower()
if operacion =="suma":
    resultado = num1 + num2
elif operacion == "resta":
    resultado = num1 - num2
elif operacion == "multiplicar":
    resultado = num1 * num2
elif operacion == "dividir":
    if num2 !=0:
        resultado = num1 / num2
    else:
        print("Error:División entre cero no permitida.")
        resultado = None
else:
    print(f"Operación '{operacion}' no válida. Use: suma, resta,multiplicar, dividir.")
    resultado = None
if resultado is not None:
    print(f"Resultado: {num1} {operacion} {num2} = {resultado}")

    
      
