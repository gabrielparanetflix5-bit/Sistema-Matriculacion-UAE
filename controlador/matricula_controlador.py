"""
----------------------------------------------------------
Sistema de Matriculación UAE
Módulo: controlador/matricula_controlador.py

Capa CONTROLADORA (patrón MVC): es el punto único que la
interfaz gráfica (vista) utiliza para comunicarse con el
resto del sistema (modelo, estructuras de datos, algoritmos
y base de datos). Así la vista no necesita conocer los
detalles de SQLite, ni de la cola de espera, ni de los
algoritmos de ordenamiento/búsqueda.
----------------------------------------------------------
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modelo.estudiante import Estudiante, Materia
from estructura.lista_enlazada import ColaEspera, HistorialAtenciones

from ordenamiento.ordenamiento import (
    ordenar_burbuja_por_nombre,
    ordenar_quicksort_por_semestre,
    ordenar_insercion_por_cedula,
    busqueda_lineal_por_cedula,
    busqueda_binaria_por_cedula,
)

from base_datos.estudiante_dao import (
    inicializar_base_datos,
    existe_estudiante,
    crear_estudiante,
    leer_estudiantes,
    actualizar_estudiante,
    eliminar_estudiante,
)

from base_datos.materia_dao import (
    inicializar_tabla_materia,
    crear_materia,
    leer_materias,
    eliminar_materia,
)

from base_datos.matricula_dao import (
    inicializar_tabla_matricula,
    matricular_estudiante_en_materia,
    listar_materias_de_estudiante,
)


class MatriculaControlador:
    """Fachada (Facade) que centraliza toda la lógica de negocio
    del Sistema de Matriculación UAE."""

    def __init__(self):
        # Se asegura de que todas las tablas necesarias existan
        inicializar_base_datos()
        inicializar_tabla_materia()
        inicializar_tabla_matricula()

        # Estructuras de datos en memoria
        self.cola_matricula = ColaEspera()
        self.historial = HistorialAtenciones()

    # ---------------------------------------------------------
    # Gestión de estudiantes (CRUD + estructura de datos)
    # ---------------------------------------------------------

    def registrar_estudiante(self, cedula, nombre, carrera, semestre):
        """Crea un nuevo estudiante, lo guarda en la BD y lo agrega
        a la cola de espera para matrícula."""

        if existe_estudiante(cedula):
            raise ValueError(f"Ya existe un estudiante con la cédula {cedula}")

        nuevo_estudiante = Estudiante(cedula, nombre, carrera, semestre)
        crear_estudiante(nuevo_estudiante)
        self.cola_matricula.encolar(nuevo_estudiante)

        return nuevo_estudiante

    def listar_estudiantes_por_nombre(self):
        """Devuelve todos los estudiantes ordenados alfabéticamente
        (ordenamiento básico: burbuja)."""
        return ordenar_burbuja_por_nombre(leer_estudiantes())

    def listar_estudiantes_por_semestre(self):
        """Devuelve todos los estudiantes ordenados por semestre
        (ordenamiento avanzado: quicksort)."""
        return ordenar_quicksort_por_semestre(leer_estudiantes())

    def buscar_estudiante_lineal(self, cedula):
        """Búsqueda lineal sobre todos los estudiantes."""
        return busqueda_lineal_por_cedula(leer_estudiantes(), cedula)

    def buscar_estudiante_binaria(self, cedula):
        """Búsqueda binaria: primero ordena por cédula (inserción)
        y luego aplica la búsqueda binaria sobre esa lista."""
        estudiantes_ordenados = ordenar_insercion_por_cedula(leer_estudiantes())
        return busqueda_binaria_por_cedula(estudiantes_ordenados, cedula)

    def actualizar_estudiante(self, cedula, nombre=None, carrera=None, semestre=None):
        actualizar_estudiante(cedula, nombre=nombre, carrera=carrera, semestre=semestre)

    def eliminar_estudiante(self, cedula):
        return eliminar_estudiante(cedula)

    # ---------------------------------------------------------
    # Cola de matrícula (lista enlazada simple) e historial
    # (lista doblemente enlazada)
    # ---------------------------------------------------------

    def cola_actual(self):
        return self.cola_matricula.a_lista()

    def atender_siguiente(self, materia_nombre="Materia General"):
        if self.cola_matricula.esta_vacia():
            return None

        estudiante_atendido = self.cola_matricula.desencolar(materia=materia_nombre)
        self.historial.agregar(estudiante_atendido, materia_nombre)

        return estudiante_atendido

    def historial_atenciones(self):
        return self.historial.listar_adelante()

    # ---------------------------------------------------------
    # Gestión de materias y matrícula por materia (relación N a N)
    # ---------------------------------------------------------

    def crear_materia(self, nombre_materia, creditos):
        return crear_materia(Materia(nombre_materia, creditos))

    def listar_materias(self):
        return leer_materias()

    def eliminar_materia(self, id_materia):
        return eliminar_materia(id_materia)

    def matricular_en_materia(self, cedula_estudiante, id_materia, nombre_materia=None):
        matricular_estudiante_en_materia(cedula_estudiante, id_materia)

        # También actualiza el objeto en memoria (demuestra la
        # sobrecarga de métodos matricular_materia de Estudiante)
        if nombre_materia:
            estudiante = self.buscar_estudiante_lineal(cedula_estudiante)
            if estudiante:
                estudiante.matricular_materia(nombre_materia)

    def materias_de_estudiante(self, cedula_estudiante):
        return listar_materias_de_estudiante(cedula_estudiante)


# ---------------------------------------------------
# Bloque de pruebas del módulo
# ---------------------------------------------------
if __name__ == "__main__":

    controlador = MatriculaControlador()

    print("Estudiantes ordenados por nombre:")
    for e in controlador.listar_estudiantes_por_nombre():
        print(e.mostrar_datos())

    print("\nCreando una materia de prueba...")
    id_materia = controlador.crear_materia("Inteligencia Artificial", 5)
    print("Materias registradas:")
    for m in controlador.listar_materias():
        print(m.mostrar_datos())

    controlador.eliminar_materia(id_materia)
