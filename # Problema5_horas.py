# Programa: Control de horas semanales y clasificacion de jornada
# Problema 5 - Fase 5 Evaluacion Final POA

# Matriz con formato: [Nombre del recurso, Lunes, Martes, Miercoles, Jueves, Viernes]
horas_equipo = [
    ["Camila", 8, 9, 8, 9, 8],
    ["Andres", 8, 8, 8, 8, 8],
    ["Valentina", 9, 9, 9, 9, 8],
    ["Mateo", 7, 8, 8, 7, 8]
]


def evaluar_jornada(horas_dias):
    """Calcula el total de horas semanales y clasifica la jornada laboral."""
    total_horas = sum(horas_dias)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el total de horas y clasificacion de cada recurso."""
    print("=== REPORTE SEMANAL DE HORAS TRABAJADAS ===")
    for fila in matriz:
        nombre = fila[0]
        horas_lunes_a_viernes = fila[1:]
        total, jornada = evaluar_jornada(horas_lunes_a_viernes)
        print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {jornada}")


if _name_ == "_main_":
    mostrar_reporte(horas_equipo)