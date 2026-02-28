import csv
from collections import Counter

numeros = Counter()
estrellas = Counter()
numerosPos2 = Counter()
numerosPos3 = Counter()
numerosPos4 = Counter()
numerosPos5 = Counter()
segundaEstrella = Counter()
completo = [0, 0, 0, 0, 0]
estrellaFinal = [0, 0]

def frecuenteSig(target_previo, indice_columna_previa, counter, datos):
    col_sig = indice_columna_previa + 1
    
    for fila in datos:
        try:
            if len(fila) > col_sig:
                val_previo = fila[indice_columna_previa].strip()
                val_actual = fila[col_sig].strip()
                
                if val_previo.isdigit() and val_actual.isdigit():
                    if int(val_previo) == target_previo:
                        counter[int(val_actual)] += 1
        except ValueError:
            continue

with open("datos_euromillon.csv", encoding="utf-8") as f:
    lector = csv.reader(f)
    next(lector) 
    todos_los_datos = list(lector)

for fila in todos_los_datos:
    if len(fila) > 1:
        n = fila[1].strip()
        if n.isdigit():
            numeros[int(n)] += 1

    if len(fila) > 7:
        e = fila[7].strip() 
        if e.isdigit():
            estrellas[int(e)] += 1

print("PRIMER DÍGITO MÁS FRECUENTE")
if numeros:
    for num, veces in numeros.most_common(1):
        print(num, "→", veces)
        completo[0] = num

frecuenteSig(completo[0], 1, numerosPos2, todos_los_datos)

print("SEGUNDO DÍGITO MÁS FRECUENTE con el", completo[0], "delante")
if numerosPos2:
    for num, veces in numerosPos2.most_common(1):
        print(num, "→", veces)
        completo[1] = num

frecuenteSig(completo[1], 2, numerosPos3, todos_los_datos)

print("TERCER DÍGITO MÁS FRECUENTE con el", completo[1], "delante")
if numerosPos3:
    for num, veces in numerosPos3.most_common(1): 
        print(num, "→", veces)
        completo[2] = num

frecuenteSig(completo[2], 3, numerosPos4, todos_los_datos)

print("CUARTO DÍGITO MÁS FRECUENTE con el", completo[2], "delante")
if numerosPos4:
    for num, veces in numerosPos4.most_common(1): 
        print(num, "→", veces)
        completo[3] = num

frecuenteSig(completo[3], 4, numerosPos5, todos_los_datos)

print("QUINTO DÍGITO MÁS FRECUENTE con el", completo[3], "delante")
if numerosPos5:
    for num, veces in numerosPos5.most_common(1): 
        print(num, "→", veces)
        completo[4] = num

print("ESTRELLAS MÁS FRECUENTES")
if estrellas:
    for num, veces in estrellas.most_common(1):
        print(num, "→", veces)
        estrellaFinal[0] = num

frecuenteSig(estrellaFinal[0], 7, segundaEstrella, todos_los_datos)

print("SEGUNDA ESTRELLA MÁS FRECUENTE con el", estrellaFinal[0], "delante")
if segundaEstrella:
    for num, veces in segundaEstrella.most_common(1): 
        print(num, "→", veces)
        estrellaFinal[1] = num
     
print()
print("Número más probable")
print(completo)
print("Estrellas más probables")
print(estrellaFinal)