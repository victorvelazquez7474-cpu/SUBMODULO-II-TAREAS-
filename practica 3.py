presion = float(input("Ingresa la presión: "))
volumen = float(input("Ingresa el volumen: "))
temperatura = float(input("Ingresa la temperatura: "))

masa = (presion * volumen) / (0.37 * (temperatura + 460))

print("La masa es:", masa)