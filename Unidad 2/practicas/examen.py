#Entrada y salida esperada Matriz de entrada Fila 1:1, 2 Fila 2:3, 4
#Salida esperada La suma total de la matriz es 10

def SumaMatrizRecursiva(matriz, fila=0, columna=0):

    
    if fila >= len(matriz):
        return 0
    
    if columna >= len(matriz[fila]):
        return SumaMatrizRecursiva(matriz, fila + 1, 0)
    
    return matriz[fila][columna] + SumaMatrizRecursiva(matriz, fila, columna + 1)

matrizEntada= [[1, 2],[3, 4]]

sumaTotal = SumaMatrizRecursiva(matrizEntada)
print(f"La suma total de la matriz es {sumaTotal}")