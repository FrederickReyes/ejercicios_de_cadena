#2) Crear una función que reciba una cadena y un caracter. La función deberá
#devolver el índice en el que se encuentre la primera incidencia de dicho
#caracter, o-1 en caso de que no esté.

def indice_primer_caracter(cadena, caracter):
    for i in range(len(cadena)):
        if cadena[i] == caracter:
            return i
    return -1


caadena = input("Ingrese una cadena: ")
caracter = input("Ingrese un caracter: ")

resultado = indice_primer_caracter(caadena, caracter)

print(resultado)