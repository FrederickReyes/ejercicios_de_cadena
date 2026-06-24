#Ejercicio 2: Desarrollar una función que reciba una cadena y dos índices.  
#Se debe retornar la cadena que va entre las posiciones indicadas por los índices.  
#Si las posiciones no son válidas se debe informar.

def cadena_entre_indices(cadena, indice1, indice2):
        if indice1 < 0 or indice1 >= len(cadena) or indice2 < 0 or indice2 >= len(cadena):
            return "Posiciones no válidas"
        if indice1 > indice2:
            return "Posiciones no válidas"

        return cadena[indice1:indice2+1]
    
texto = input("Ingrese una cadena: ")

inicio = int(input("Ingrese índice inicial: "))
fin = int(input("Ingrese índice final: "))

resultado = cadena_entre_indices(texto, inicio, fin)

print(resultado)