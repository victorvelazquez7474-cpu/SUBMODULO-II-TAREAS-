# MATEMATICAS
print("MATEMATICAS")
examen = float(input("Examen: "))
tareas = (float(input("T1: ")) + float(input("T2: ")) + float(input("T3: "))) / 3
mat = examen * 0.90 + tareas * 0.10

# FISICA
print("\nFISICA")
examen = float(input("Examen: "))
tareas = (float(input("T1: ")) + float(input("T2: "))) / 2
fis = examen * 0.80 + tareas * 0.20

# QUIMICA
print("\nQUIMICA")
examen = float(input("Examen: "))
tareas = (float(input("T1: ")) + float(input("T2: ")) + float(input("T3: "))) / 3
qui = examen * 0.85 + tareas * 0.15

# PROMEDIO GENERAL
general = (mat + fis + qui) / 3

print("\nRESULTADOS")
print("Matematicas:", mat)
print("Fisica:", fis)
print("Quimica:", qui)
print("Promedio general:", general)