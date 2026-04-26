# 1. Pedimos los datos (input siempre recibe texto)
dato1 = input("Ingresa el primer número: ")
dato2 = input("Ingresa el segundo número: ")

# 2. Convertimos el texto a números enteros (int) para poder sumar
# Si no haces esto, "5" + "5" daría "55" en lugar de 10
numero1 = int(dato1)
numero2 = int(dato2)

# 3. Realizamos la operación
suma = numero1 + numero2

# 4. Mostramos el resultado
print("La suma de los dos datos es:")
print(suma)

resta = numero1 - numero2
print("La resta de los dos datos es:")
print(resta)

