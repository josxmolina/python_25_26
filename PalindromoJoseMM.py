# Ejercicio Palindromo

def invertirComprobar(palabra):
    inversa = ""
    for i in range(len(palabra)-1,-1,-1):
        inversa += palabra[i]
    if(inversa.lower() == palabra.lower()):
        print("La cadena introducida es un palíndromo")
        print()
    else:
        print("La palabra no es un palíndromo")
        print()
        

repetir = "si"
while(repetir.lower() == "si"):
    palabra = input("Ingrese palabra o cadena: ")
    invertirComprobar(palabra)
    repetir = input("¿Quiere repetir? (si/no)")
    print()
    
    
        

    
    