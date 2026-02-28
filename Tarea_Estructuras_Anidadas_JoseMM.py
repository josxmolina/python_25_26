again = "si"

while again == "si":
    suma = 0
    nombre = input("Nombre del alumno: ")
    
    for i in range(1, 4):
        bien = "false"
        while bien == "false":
            try:
                print()
                nota = float(input("Ingresa nota "+ str(i) +" del alumno: "))
                if 0 <= nota <= 10:
                    bien = "true"
                else:
                    print("Nota incorrecta. Debe estar entre 0 y 10.")
            except ValueError:
                print("Error: eso no es un número válido.")
        
        suma += nota

    media = suma / 3
    media = round(media, 2)
    print()
    print("La media del alumno es:", media)
    
    if media >= 6:
        print("El alumno", nombre, "aprobó")
    else:
        print("El alumno", nombre, "debe ir a la recuperación")
    
    print()
    repetir = input("¿Desea repetir (SI/NO)? ")
    again = repetir.lower()
