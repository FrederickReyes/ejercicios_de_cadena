# Crear una función que reciba como parámetro una cadena y determine si la
#misma es o no un palíndromo. Deberá retornar un valor booleano indicando
#lo sucedido.

def es_palindromo(cadena):
    cadena = cadena.lower().replace(" ", "")
    return cadena == cadena[::-1]

cadena = input("Ingrese una cadena: ")

resultado = es_palindromo(cadena)

print(resultado)