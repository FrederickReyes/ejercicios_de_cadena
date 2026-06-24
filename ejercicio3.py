#Ejercicio 3: Desarrollar una función “char_at” que recibe una cadena y un número. 
#Se debe retornar el caracter en la posición indicada por el número si ésta es válida.  
#**IMPORTANTE: **Las posiciones de los caracteres en un string van del 0 hasta el 
#<número de caracteres> - 1. 

def char_at(cadena, indice):
    if indice < 0 or indice >= len(cadena):
        return "Posición no válida"
    
    return cadena[indice]

texto = input("Ingrese una cadena: ")

indice = int(input("Ingrese una posición: "))

resultado = char_at(texto, indice)

print(resultado)