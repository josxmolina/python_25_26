import os
from datetime import datetime

print("Ejecutando app de gestion de pings")
host = ["google.com","wikipedia.org","moodle.iespablopicasso.es","0.0.0.7"]

file = open ("direcciones.txt","a")
fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S" + "\n")
file.write("Analisis ejecutado: " + fecha)
file.write("--------\n")

for h in host:
    print(h)
    response = os.popen("ping "+ h).read()
    if("Error general." in response):
        responseWrite = (h + " ---> El host esta down \n")
    else:
        responseWrite = (h + " ---> El host esta up \n")
    file.write(responseWrite)
file.write("--------\n\n")

print("\nLa app ha terminado")
file.close()

