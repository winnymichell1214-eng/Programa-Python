"""
Problema 1 - Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación - Código: 213022
Universidad Nacional Abierta y a Distancia - UNAD

Descripción:
    Una matriz almacena datos de sesiones de clientes con el formato:
    [ID Cliente, Duración (segundos), Eventos Clics].
    El programa evalúa el nivel de compromiso de cada sesión y genera
    un informe con la clasificación de cada cliente.

Lógica de clasificación:
    - Alto : Duración > 180s  Y  Clics > 8
    - Bajo : Duración < 60s   O  Clics < 3
    - Medio: todos los demás casos
"""

# ─── DATOS INICIALES ────────────────────────────────────────────────────────
# Matriz con formato: [ID Cliente, Duración (segundos), Eventos Clics]
SESIONES = [
    [1001, 210, 12],
    [1002,  45,  5],
    [1003, 130,  7],
    [1004, 200,  3],
    [1005,  90, 10],
    [1006,  30,  1],
    [1007, 195, 11],
]

# Índices de columna para mayor legibilidad
IDX_ID       = 0
IDX_DURACION = 1
IDX_CLICS    = 2


# ─── MÓDULOS (FUNCIONES) ────────────────────────────────────────────────────

def clasificar_compromiso(duracion, clics):
    """
    Calcula el nivel de compromiso de una sesión basándose en su
    duración (segundos) y número de clics.

    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics    (int): número de eventos clic registrados.

    Retorna:
        str: "Alto", "Bajo" o "Medio" según la lógica de negocio.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """
    Recorre la matriz de sesiones, clasifica cada una y muestra
    el informe final en pantalla.

    Parámetros:
        sesiones (list): matriz con los datos de sesiones de clientes.
    """
    print("=" * 50)
    print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 50)
    print(f"{'ID Cliente':<12} {'Duración (s)':<14} {'Clics':<8} {'Compromiso'}")
    print("-" * 50)

    for sesion in sesiones:
        id_cliente = sesion[IDX_ID]
        duracion   = sesion[IDX_DURACION]
        clics      = sesion[IDX_CLICS]

        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<12} {duracion:<14} {clics:<8} {nivel}")

    print("=" * 50)
    print(f"Total de sesiones analizadas: {len(sesiones)}")
    print("=" * 50)


# ─── PROGRAMA PRINCIPAL ─────────────────────────────────────────────────────

def main():
    """
    Función principal. Ejecuta el análisis de sesiones y muestra
    el informe de compromiso por cliente.
    """
    generar_informe(SESIONES)


if __name__ == "__main__":
    main()
