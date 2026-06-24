#Crear una función que reciba como parámetro una cadena y determine la
#cantidad de vocales que hay de cada una (individualmente). La función
#retornará una matriz indicando en la columna 1 cada vocal, y en la columna 2
#la cantidad.


def contar_vocales(cadena):
    cadena = cadena.lower()
    vocales = "aeiou"
    matriz = []

    for vocal in vocales:
        contador = 0
        for caracter in cadena:
            if caracter == vocal:
                contador += 1
        matriz.append([vocal, contador])

    return matriz

texto = input("Ingrese una cadena: ")

resultado = contar_vocales(texto)

for fila in resultado:
    print(fila[0], fila[1])