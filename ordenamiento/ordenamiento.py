"""
Requisito número 3 - Taller 13
Algoritmo(s) de ordenamiento aplicado sobre los datos del sistema
(estudiantes), trabajando directamente con las clases del dominio.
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
