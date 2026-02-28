print("Prueba 1 Jose Mª Molina Fdez-Crehuet")
nombre = input("Ingrese su nombre: ").strip()
apellidos = input("Ingrese sus 2 apellidos: ").strip()
edad = input("Ingrese su edad: ").strip()
nick1 = nombre[0:3].lower()
nick2 = apellidos.lower().split(" ")
if(edad.isdigit() == 1):
    edad = int(edad)
    nick3 = str(edad + 15)
    nick3 = nick3.zfill(2)
    apellidoLength = len(apellidos)
    nick4 = apellidos[apellidoLength-3:apellidoLength]
    nick4 = nick4.capitalize()
    user = nick1+nick2[0]+nick3+"__"+nick4
    print(user)
else:
    print("La edad debe ser un número entero!!")