edad: int = 18
#2 proposiciones y el resultado debe ser verdadero o falso
if edad >= 18:
    print("felicitaciones, eres mayor de edad")
    
else:
    
    print("lo siento, eres menor de edad")
# condicionales múltiples       
genero_pelicula: str = input("Ingresa tu género de película favorito: ").lower()

if genero_pelicula == 'terror':
    print("Te gusta el terror")
elif genero_pelicula == 'comedia':
    print("Te gusta la comedia")
elif genero_pelicula == 'drama':
    print("Te gusta el drama")
# respuesta por defecto     
else:
    print("Selecciona un género nuevo")

    x = 0
# No da error de división por cero porque x != 0 es falso
if x != 0 and (10 / x) > 1:
    print("Resultado")
else:
    print("No se evaluó la división")
# Salida: No se evaluó la división
