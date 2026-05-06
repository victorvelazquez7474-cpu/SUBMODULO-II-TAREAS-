#Dada una cantidad en pesos, obtener la equivalencia en dolares, asumiendo que la unidad cambiaria es un dato desconocido
#fecha 16/04/2026

pesos = float(input("Ingresa la cantidad en pesos: "))
tipo_cambio = float(input("Ingresa el tipo de cambio (pesos por dólar): "))

dolares = pesos / tipo_cambio

print("La cantidad en dólares es:", dolares)