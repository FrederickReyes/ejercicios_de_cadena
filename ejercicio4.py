#Crear una función que reciba como parámetro una cadena y suprima los
#caracteres repetidos.


def suprimir_repetidos(cadena):

    resultado = ""

    for caracter in cadena:

        repetido = False

        for letra in resultado:

            if caracter == letra:
                repetido = True

        if repetido == False:
            resultado += caracter

    return resultado


texto = input("Ingrese una cadena: ")

resultado = suprimir_repetidos(texto)

print(resultado)