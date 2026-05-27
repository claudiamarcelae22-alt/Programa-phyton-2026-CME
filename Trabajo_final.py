# Definir la matriz de recursos con horas trabajadas por día
# Formato: [Nombre del Recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
recursos = [
    ["Juan", 8, 8, 9, 7, 8],
    ["Maria", 10, 9, 8, 10, 9],
    ["Pedro", 7, 7, 6, 7, 7],
    ["Ana", 8, 8, 8, 8, 8]
]

umbral_horas_estandar = 40

# función para calcular el total de horas y clasificar la jornada

def calcular_y_clasificar_jornada(recurso_dato, umbral):
    
    nombre = recurso_dato[0]
    horas_diarias = recurso_dato[1:]
    total_horas = sum(horas_diarias)

    if total_horas > umbral:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion

# Procesar cada recurso y mostrar la salida
for r in recursos:
    nombre, total_horas, clasificacion = calcular_y_clasificar_jornada(r, umbral_horas_estandar)
    print(f"Recurso: {nombre}, Horas Semanales: {total_horas}, Jornada: {clasificacion}")