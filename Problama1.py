# Estudiante: David Santiago Uribe Rios
# Curso: Fundamentos de Programación
# Fase 5 - Problema 1

# Primero creo la matriz (lista de listas) con los datos solicitados.
# Cada fila tiene: [ID del Cliente, Duración en segundos, Número de clics]
datos_sesiones = [
    ["Cliente01", 200, 10],
    ["Cliente02", 45, 2],
    ["Cliente03", 150, 5],
    ["Cliente04", 190, 4],
    ["Cliente05", 50, 12]
]

# Creo la función que se encarga de evaluar la duración y los clics.
# Retorna un texto con el nivel de compromiso.
def evaluar_compromiso(duracion, clics):
    # Si dura mas de 180 y hace mas de 8 clics es Alto
    if duracion > 180 and clics > 8:
        return "Alto"
    # Si dura menos de 60 o hace menos de 3 clics es Bajo
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Si no cumple ninguna de las anteriores, es Medio
    else:
        return "Medio"

# Aquí empieza el programa principal para mostrar el informe
print("--------------------------------------------------")
print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES  ")
print("--------------------------------------------------")

# Uso un ciclo for para recorrer cada fila de la matriz
for sesion in datos_sesiones:
    # Guardo los datos de cada posición en variables para que sea más fácil
    id_cliente = sesion[0]
    tiempo = sesion[1]
    clics_realizados = sesion[2]
    
    # Llamo a la función que hice arriba y guardo el resultado
    resultado = evaluar_compromiso(tiempo, clics_realizados)
    
    # Imprimo el resultado final en pantalla
    print("ID del cliente:", id_cliente, "| Clasificación:", resultado)

print("--------------------------------------------------")
print("Fin del informe.")
