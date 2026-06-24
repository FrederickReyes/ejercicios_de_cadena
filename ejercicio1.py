#Ejercicio 1: Desarrollar una función que reciba una letra y una cadena. 
#Debe retornar las veces que la letra está incluida en el texto.

def contar_letra(letra, texto):
    """
    Recibe una letra y una cadena, retorna las veces que la letra está incluida en el texto.
    
    """

    contador = 0

    for caracter in texto:

        if caracter == letra:

            contador += 1

    return contador
input_letra = input("Ingrese una letra: ")
input_texto = input("Ingrese un texto: ")

resultado = contar_letra(input_letra, input_texto)

print(f"La letra {input_letra} aparece {resultado} veces en el texto.")