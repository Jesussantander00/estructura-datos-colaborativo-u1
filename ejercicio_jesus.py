import random

# --- SECCIÓN 1: ARREGLOS (10 enteros aleatorios) ---
# Declaración e inicialización [cite: 369, 370, 371]
mi_arreglo = [random.randint(1, 100) for _ in range(10)]
print(f"Arreglo original: {mi_arreglo}")

# Recorrido con for clásico e impresión [cite: 373]
print("Recorrido con for clásico:")
for i in range(len(mi_arreglo)):
    print(f"Índice {i}: {mi_arreglo[i]}")

# Modificación: impares a cero y multiplicar por índice [cite: 376, 377]
for i in range(len(mi_arreglo)):
    if mi_arreglo[i] % 2 != 0:
        mi_arreglo[i] = 0
    mi_arreglo[i] *= i
print(f"Arreglo modificado: {mi_arreglo}")

# Búsqueda lineal [cite: 379]
valor_a_buscar = 0
for i in range(len(mi_arreglo)):
    if mi_arreglo[i] == valor_a_buscar:
        print(f"Encontrado valor {valor_a_buscar} en índice {i}")
        break

# --- SECCIÓN 2: MATRICES (3x3) ---
# Declaración con valores del 1 al 9 [cite: 390, 391, 392]
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Imprimir en forma de tabla [cite: 394]
print("\nMatriz 3x3:")
for fila in matriz:
    print(fila)

# Sumar todos los elementos e intercambiar filas [cite: 397, 398]
suma = sum(sum(f) for f in matriz)
print(f"Suma total de la matriz: {suma}")

matriz[0], matriz[2] = matriz[2], matriz[0] # Intercambio fila 1 y 3
print("Matriz con filas intercambiadas:")
for fila in matriz:
    print(fila)