# 1
nombre: str = input("Ingresa tu nombre: ")
nota: float = float(input("Ingresa tu nota de 0 a 100: "))

# 
if nota < 0 or nota > 100:
    print("Nota inválida")
else:
    faltas: int = int(input("Ingresa el número de faltas: "))
    proyecto: str = input("¿Entregaste el proyecto? (True/False): ").lower()

    entrego_proyecto = True if proyecto == "true" else False
if nota >= 90 and nota <= 100:
    clasificacion = "Excelente"
elif nota >= 80 and nota < 90:
    clasificacion = "Muy bueno"
elif nota >= 70 and nota < 80:
    clasificacion = "Bueno"
elif nota >= 60 and nota < 70:
    clasificacion = "Regular"
else:
    clasificacion = "Reprobado"

if faltas > 5:
    paso = False
else:
    paso = nota >= 70 and faltas <= 3 and entrego_proyecto
    resultado_final = "Pasó el curso" if paso else "No pasó el curso"

print("Nombre:", nombre)
print("Clasificación:", clasificacion)
print("Resultado final:", resultado_final)
if nota == 100 and faltas == 0:
        print("Reconocimiento académico por excelencia")