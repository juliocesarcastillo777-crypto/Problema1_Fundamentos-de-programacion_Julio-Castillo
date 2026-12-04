"""Módulo para evaluar el nivel de compromiso de sesiones en una plataforma digital."""

from typing import List, Tuple

Sesion = Tuple[str, int, int]


def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """Clasifica el nivel de compromiso de una sesión según duración y clics.

    Args:
        duracion_segundos: Duración total de la sesión en segundos.
        numero_clics: Cantidad de clics realizados durante la sesión.

    Returns:
        Nivel de compromiso: "Alto", "Medio" o "Bajo".
    """
    if duracion_segundos < 0 or numero_clics < 0:
        raise ValueError("La duración y el número de clics deben ser valores no negativos.")

    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    if duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    return "Medio"


def generar_informe_compromiso(sesiones: List[Sesion]) -> List[Tuple[str, str]]:
    """Genera el listado de (ID del cliente, clasificación) a partir de la matriz de sesiones."""
    informe: List[Tuple[str, str]] = []
    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        informe.append((id_cliente, nivel))
    return informe


def imprimir_informe(informe: List[Tuple[str, str]]) -> None:
    """Muestra en consola el informe de clasificación por cliente."""
    print("ID del Cliente | Nivel de Compromiso")
    print("-" * 36)
    for id_cliente, nivel in informe:
        print(f"{id_cliente:<13} | {nivel}")


def main() -> None:
    # Matriz de ejemplo con 6 sesiones: [ID del Cliente, Duración (s), Número de clics]
    matriz_sesiones: List[Sesion] = [
        ("CLI-001", 240, 12),  # Alto (>180 s y >8 clics)
        ("CLI-002", 45, 5),    # Bajo (<60 s)
        ("CLI-003", 120, 2),   # Bajo (<3 clics)
        ("CLI-004", 150, 6),   # Medio
        ("CLI-005", 180, 9),   # Medio (duración no es estrictamente > 180)
        ("CLI-006", 310, 15),  # Alto
    ]

    informe = generar_informe_compromiso(matriz_sesiones)
    imprimir_informe(informe)


if __name__ == "__main__":
    main()