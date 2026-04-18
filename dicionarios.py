persona1 = {
    "nombre": "Arnulfo",
    "edad": 25,
    "es_estudiante": True
}

persona2 = {
    "nombre": "Rosiwar",
    "edad": 59,
    "es_estudiante": False
}

persona3 = {
    "nombre": "Yuyeimi",
    "edad": 110,
    "es_estudiante": True
}

persona4 = {
    "nombre": "Agnelio",
    "edad": 15,
    "es_estudiante": True
}

personas = [persona1, persona2, persona3, persona4]

# 1. Cuántos estudiantes hay
cantidad = [
    personas[0]["es_estudiante"],
    personas[1]["es_estudiante"],
    personas[2]["es_estudiante"],
    personas[3]["es_estudiante"]
].count(True)

print("Estudiantes:", cantidad)

# 2. Modificar edad posiciones 1 y 3
personas[1]["edad"] = 60
personas[3]["edad"] = 16

# 3. Agregar campo altura posiciones 0 y 2
personas[0]["altura"] = 1.70
personas[2]["altura"] = 1.65

print(personas)
