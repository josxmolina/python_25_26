# Realiza un programa que permita a un jugador adivinar un número en "X rondas" un número aleatorio generado por el ordenador.
# 
# El programa mostrará el número de rondas totales hasta adivinar el número. También puede dar pistas sobre si el número es mayor o menor.
# 
# El programa generará un log.txt donde irá guardando el resultado de cada ronda.

import random

print("Bienvenido al juego de adivinar el número secreto entre 1 y 100")
rondas = int(input("Ingresa el número de rondas que quieres jugar(min 1 maximo 20):"))

while (rondas < 1 or rondas > 20):
    print("El número de rondas debe estar entre 1 y 20.")
    rondas = int(input("Ingresa el número de rondas que quieres jugar(min 1 maximo 20):"))
    
secreto = random.randint(1, 100)
file = open("log.txt","w")

for i in range(rondas):
    
    print("\nRondas restantes: ",rondas-i)
    numero = int(input("Ingresa un numero: "))
    if(numero < secreto):
        print("El numero",numero,"es menor que el secreto")
        file.write("Ronda "+ str(i)+": El numero "+str(numero)+" es menor que el secreto\n")
    
    elif(numero > secreto):
        print("El numero",numero,"es mayor que el secreto")
        file.write("Ronda "+str(i)+": El numero "+str(numero)+" es mayor que el secreto\n")
    
    elif(numero == secreto):
        print("Bien hecho, has ganado!!")
        file.write("Ronda "+ str(i)+": Bien hecho, has ganado!!\n")
        break
        
    else:
        print("El número debe ser válido")
        i -= i
        
print("\nEl numero secreto era: ",secreto)
file.write("El numero secreto era: "+str(secreto)+"\n")
file.close()

    