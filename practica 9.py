persona1 = float(input("Dinero de la persona 1: "))
persona2 = float(input("Dinero de la persona 2: "))
persona3 = float(input("Dinero de la persona 3: "))

total = persona1 + persona2 + persona3

porcentaje1 = (persona1 * 100) / total
porcentaje2 = (persona2 * 100) / total
porcentaje3 = (persona3 * 100) / total

print("Porcentaje persona 1:", porcentaje1, "%")
print("Porcentaje persona 2:", porcentaje2, "%")
print("Porcentaje persona 3:", porcentaje3, "%")