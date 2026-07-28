"""
Requisito número 3 - Taller 13 / Taller 14
Algoritmos de ordenamiento y de búsqueda aplicados sobre los datos
del sistema (estudiantes), trabajando directamente con las clases
del dominio.

Contiene:
  - ordenar_burbuja_por_nombre      -> ordenamiento básico
  - ordenar_quicksort_por_semestre  -> ordenamiento avanzado
  - ordenar_insercion_por_cedula    -> ordenamiento básico (auxiliar
                                        para poder aplicar búsqueda binaria)
  - busqueda_lineal_por_cedula      -> búsqueda lineal
  - busqueda_binaria_por_cedula     -> búsqueda binaria
"""

# Importación de módulos necesarios para gestionar rutas
# y permitir importar archivos de otros directorios.
import os
import sys

# Permite importar archivos que están en otras carpetas del proyecto.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importa la clase Estudiante desde el paquete modelo.
from modelo.estudiante import Estudiante


def ordenar_burbuja_por_nombre(lista_estudiantes):
    """Ordena una lista de Estudiante alfabéticamente por nombre,
    usando el algoritmo de burbuja (básico)."""
    lista = list(lista_estudiantes)  # copia, no modifica el original
    n = len(lista)
    
    # Ciclo externo: controla el número de pasadas.
    for i in range(n - 1):
        # Ciclo interno: compara elementos consecutivos.
        for j in range(n - 1 - i):

            # Revisa si los nombres están ordenados.
            # Si no lo están, los cambia de lugar.
            if lista[j].get_nombre().lower() > lista[j + 1].get_nombre().lower():
                # Intercambio de estudiantes.
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    # Devuelve la lista ordenada.
    return lista


def ordenar_quicksort_por_semestre(lista_estudiantes):
    """Ordena una lista de Estudiante por semestre (ascendente),
    usando quicksort (algoritmo más avanzado, O(n log n) en promedio)."""

    # Se crea una copia para evitar modificar la lista original.
    lista = list(lista_estudiantes)

    # una lista vacía o con un solo elemento ya está ordenada.
    if len(lista) <= 1:
        return lista

    # Se selecciona como pivote el elemento central.
    pivote = lista[len(lista) // 2]
    # Lista con estudiantes cuyo semestre es menor al pivote.
    menores = [e for e in lista if e.get_semestre() < pivote.get_semestre()]
    # Lista con estudiantes cuyo semestre es igual al pivote.
    iguales = [e for e in lista if e.get_semestre() == pivote.get_semestre()]
    # Lista con estudiantes cuyo semestre es mayor al pivote.
    mayores = [e for e in lista if e.get_semestre() > pivote.get_semestre()]

    # Aplicación recursiva de Quicksort:
    # Ordena los menores, añade los iguales y luego los mayores.
    return (
        ordenar_quicksort_por_semestre(menores)
        + iguales
        + ordenar_quicksort_por_semestre(mayores)
    )


def ordenar_insercion_por_cedula(lista_estudiantes):
    """Ordena una lista de Estudiante por cédula (ascendente),
    usando el algoritmo de inserción (básico). Se usa como paso
    previo para poder aplicar búsqueda binaria por cédula."""
    lista = list(lista_estudiantes)  # copia, no modifica el original

    # Recorre desde el segundo elemento hacia el final.
    for i in range(1, len(lista)):
        actual = lista[i]
        j = i - 1

        # Desplaza los elementos mayores una posición a la derecha.
        while j >= 0 and lista[j].get_cedula() > actual.get_cedula():
            lista[j + 1] = lista[j]
            j -= 1

        # Inserta el elemento en su posición correcta.
        lista[j + 1] = actual

    return lista


def busqueda_lineal_por_cedula(lista_estudiantes, cedula):
    """Búsqueda LINEAL (O(n)): recorre la lista uno por uno hasta
    encontrar al estudiante con la cédula buscada. No requiere que
    la lista esté ordenada."""

    for estudiante in lista_estudiantes:
        if estudiante.get_cedula() == cedula:
            return estudiante

    # No se encontró ningún estudiante con esa cédula.
    return None


def busqueda_binaria_por_cedula(lista_ordenada_por_cedula, cedula):
    """Búsqueda BINARIA (O(log n)): la lista recibida DEBE estar
    previamente ordenada por cédula (ver ordenar_insercion_por_cedula).
    Divide el espacio de búsqueda a la mitad en cada iteración."""

    izquierda = 0
    derecha = len(lista_ordenada_por_cedula) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        estudiante_medio = lista_ordenada_por_cedula[medio]

        if estudiante_medio.get_cedula() == cedula:
            return estudiante_medio
        elif estudiante_medio.get_cedula() < cedula:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    # No se encontró ningún estudiante con esa cédula.
    return None


# Prueba de los algoritmos
if __name__ == "__main__":
    # Lista de estudiantes de ejemplo para realizar pruebas.
    estudiantes = [
        Estudiante("0923456781", "Geovanny Pérez", "Ciencias de la Computación", 4),
        Estudiante("0923456782", "Ana Zambrano", "Agronomía", 1),
        Estudiante("0923456783", "Dayanara Ruiz", "Agronomía", 3),
        Estudiante("0923456784", "Carlota Salazar", "Ciencias de la Computación", 2),
    ]
    # Muestra los estudiantes ordenados por nombre
    # utilizando el algoritmo Burbuja.
    print("Ordenado por nombre (burbuja):")
    for e in ordenar_burbuja_por_nombre(estudiantes):
        print(e.mostrar_datos())

   # Línea en blanco para mejorar la presentación. 
    print("\nOrdenado por semestre (quicksort):")

    # Muestra la lista de estudiantes ordenada por semestre
    for e in ordenar_quicksort_por_semestre(estudiantes):
        print(e.mostrar_datos())

    # ---- Prueba de búsqueda lineal ----
    print("\nBúsqueda LINEAL de la cédula 0923456783:")
    encontrado = busqueda_lineal_por_cedula(estudiantes, "0923456783")
    print(encontrado.mostrar_datos() if encontrado else "No encontrado")

    # ---- Prueba de búsqueda binaria ----
    # Primero se ordena la lista por cédula (requisito de la búsqueda binaria)
    estudiantes_por_cedula = ordenar_insercion_por_cedula(estudiantes)
    print("\nBúsqueda BINARIA de la cédula 0923456781:")
    encontrado = busqueda_binaria_por_cedula(estudiantes_por_cedula, "0923456781")
    print(encontrado.mostrar_datos() if encontrado else "No encontrado")
