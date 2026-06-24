#Crear una función para contar cuántas veces aparece una subcadena dentro
#de una cadena.
#Ej: Si recibe la cadena “El pan del panadero” y la subcadena “pan” deberá
#retornar el valor 2.

def contar_subcadena(cadena, subcadena):
    contador = 0
    subcadena_length = len(subcadena)

    for i in range(len(cadena) - subcadena_length + 1):
        if cadena[i:i + subcadena_length] == subcadena:
            contador += 1

    return contador

cadena = input("Ingrese una cadena: ")
subcadena = input("Ingrese una subcadena: ")

resultado = contar_subcadena(cadena, subcadena)

print(resultado)