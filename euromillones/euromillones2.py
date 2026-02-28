import csv
from collections import Counter

with open("datos_euromillon.csv", encoding="utf-8") as f:
    lector = csv.reader(f)
    next(lector)
    todos_los_datos = list(lector)

sorteos_numeros = []
sorteos_estrellas = []

for fila in todos_los_datos:
    if len(fila) < 8:
        continue

    nums = set()
    for col in range(1, 6):
        val = fila[col].strip()
        if val.isdigit():
            nums.add(int(val))

    estrs = set()
    for col in range(7, 9):
        val = fila[col].strip()
        if val.isdigit():
            estrs.add(int(val))

    if len(nums) == 5:
        sorteos_numeros.append(nums)
    if len(estrs) == 2:
        sorteos_estrellas.append(estrs)


def siguiente_mas_frecuente(ya_elegidos, sorteos, excluir=None):
    if excluir is None:
        excluir = set()
    excluir = set(excluir) | set(ya_elegidos)

    contador = Counter()
    for sorteo in sorteos:
        if set(ya_elegidos).issubset(sorteo):
            for num in sorteo:
                if num not in excluir:
                    contador[num] += 1

    return contador


completo = []

todos_nums = Counter()
for sorteo in sorteos_numeros:
    for n in sorteo:
        todos_nums[n] += 1

num1, v1 = todos_nums.most_common(1)[0]
completo.append(num1)
print(f"1er número más frecuente: {num1}  ({v1} veces)")

c2 = siguiente_mas_frecuente(completo, sorteos_numeros)
num2, v2 = c2.most_common(1)[0]
completo.append(num2)
print(f"2º número más frecuente junto a {completo[:-1]}: {num2}  ({v2} veces)")

c3 = siguiente_mas_frecuente(completo, sorteos_numeros)
num3, v3 = c3.most_common(1)[0]
completo.append(num3)
print(f"3er número más frecuente junto a {completo[:-1]}: {num3}  ({v3} veces)")

c4 = siguiente_mas_frecuente(completo, sorteos_numeros)
num4, v4 = c4.most_common(1)[0]
completo.append(num4)
print(f"4º número más frecuente junto a {completo[:-1]}: {num4}  ({v4} veces)")

c5 = siguiente_mas_frecuente(completo, sorteos_numeros)
num5, v5 = c5.most_common(1)[0]
completo.append(num5)
print(f"5º número más frecuente junto a {completo[:-1]}: {num5}  ({v5} veces)")


estrellaFinal = []

todos_estrs = Counter()
for sorteo in sorteos_estrellas:
    for e in sorteo:
        todos_estrs[e] += 1

estr1, ve1 = todos_estrs.most_common(1)[0]
estrellaFinal.append(estr1)
print(f"\n1ª estrella más frecuente: {estr1}  ({ve1} veces)")

c_e2 = siguiente_mas_frecuente(estrellaFinal, sorteos_estrellas)
estr2, ve2 = c_e2.most_common(1)[0]
estrellaFinal.append(estr2)
print(f"2ª estrella más frecuente junto a {estrellaFinal[:-1]}: {estr2}  ({ve2} veces)")


print("\n" + "="*40)
print("COMBINACIÓN MÁS PROBABLE")
print("Números: ", sorted(completo))
print("Estrellas:", sorted(estrellaFinal))
print("="*40)