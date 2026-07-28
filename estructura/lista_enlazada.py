"""
Requisito número 2 - Taller 13
Implementación de una cola de espera para la gestión de matrículas.
La estructura trabaja directamente con objetos de la clase Estudiante.
"""

import os
import sys

# Permite importar módulos de otras carpetas del proyecto
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modelo.estudiante import Estudiante


# Representa cada elemento almacenado en la cola
class Nodo:

    # Inicializa el nodo con un estudiante
    def __init__(self, estudiante):

        # Guarda el objeto Estudiante
        self.estudiante = estudiante

        # Referencia al siguiente nodo
        self.siguiente = None


# Gestiona la cola de estudiantes en espera de matrícula
class ColaEspera:

    # Inicializa una cola vacía
    def __init__(self):

        # Primer elemento de la cola
        self.frente = None

        # Último elemento de la cola
        self.final = None

    # Agrega un estudiante al final de la cola
    def encolar(self, estudiante):

        # Verifica que el dato recibido sea un Estudiante
        if not isinstance(estudiante, Estudiante):
            raise TypeError("Solo se pueden encolar objetos de tipo Estudiante")

        # Crea un nuevo nodo con el estudiante
        nuevo = Nodo(estudiante)

        # Si la cola está vacía, el nodo será el primero y el último
        if self.frente is None:
            self.frente = nuevo
            self.final = nuevo

        # Si ya existen elementos, se agrega al final
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    # Atiende al estudiante que se encuentra al frente
    def desencolar(self, materia=None):

        # Verifica si la cola está vacía
        if self.frente is None:
            return None

        # Guarda el estudiante que será atendido
        estudiante = self.frente.estudiante

        # Avanza el frente al siguiente nodo
        self.frente = self.frente.siguiente

        # Si ya no quedan elementos, la cola queda vacía
        if self.frente is None:
            self.final = None

        # Registra la materia matriculada
        if materia:
            estudiante.matricular_materia(materia)

        # Retorna el estudiante atendido
        return estudiante

    # Devuelve el primer estudiante de la cola
    def primero(self):

        # Retorna el estudiante del frente
        if self.frente:
            return self.frente.estudiante

        # Retorna None si la cola está vacía
        return None

    # Comprueba si la cola tiene elementos
    def esta_vacia(self):

        # Devuelve True o False según el estado de la cola
        return self.frente is None

    # Muestra todos los estudiantes de la cola
    def mostrar(self):

        # Comienza desde el primer nodo
        actual = self.frente

        # Recorre la cola completa
        while actual:

            # Muestra la información del estudiante
            print(actual.estudiante.mostrar_datos())

            # Avanza al siguiente nodo
            actual = actual.siguiente

    # Devuelve la cola como una lista de Python (útil para la GUI)
    def a_lista(self):
        elementos = []
        actual = self.frente
        while actual:
            elementos.append(actual.estudiante)
            actual = actual.siguiente
        return elementos


# -----------------------------------------------------------------
# Requisito número 2 (ampliado) - Taller 14
# Lista DOBLEMENTE enlazada que registra el HISTORIAL de matrículas
# ya atendidas, permitiendo recorrerlo hacia adelante y hacia atrás.
# -----------------------------------------------------------------

class NodoDoble:
    """Nodo de la lista doblemente enlazada de historial."""

    def __init__(self, estudiante, materia):
        self.estudiante = estudiante
        self.materia = materia
        self.anterior = None
        self.siguiente = None


class HistorialAtenciones:
    """Lista doblemente enlazada que guarda, en orden cronológico,
    cada matrícula que ya fue atendida (estudiante + materia)."""

    def __init__(self):
        self.cabeza = None   # primer nodo del historial
        self.cola = None     # último nodo agregado

    # Agrega una atención al final del historial (O(1))
    def agregar(self, estudiante, materia):
        nuevo = NodoDoble(estudiante, materia)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

    # Comprueba si el historial está vacío
    def esta_vacio(self):
        return self.cabeza is None

    # Recorre el historial de la más antigua a la más reciente
    def listar_adelante(self):
        resultado = []
        actual = self.cabeza
        while actual:
            resultado.append((actual.estudiante, actual.materia))
            actual = actual.siguiente
        return resultado

    # Recorre el historial de la más reciente a la más antigua
    # (esto es lo que aprovecha el doble enlace: no habría que
    # recorrer toda la lista desde el inicio para ir hacia atrás)
    def listar_atras(self):
        resultado = []
        actual = self.cola
        while actual:
            resultado.append((actual.estudiante, actual.materia))
            actual = actual.anterior
        return resultado


# Prueba de funcionamiento de la cola
if __name__ == "__main__":

    # Crea una nueva cola vacía
    cola = ColaEspera()

    # Agrega estudiantes a la cola
    cola.encolar(Estudiante("0923456781", "Gabriel Coello", "Ciencias de la Computación", 3))
    cola.encolar(Estudiante("0923456782", "Geovanny Pérez", "Ciencias de la Computación", 2))
    cola.encolar(Estudiante("0923456783", "Dayanara Ruiz", "Agronomía", 4))
    cola.encolar(Estudiante("0923456784", "Carlota Salazar", "Ciencias de la Computación", 1))

    # Muestra todos los estudiantes en espera
    print("Cola de espera para matrícula:")
    cola.mostrar()

    # Muestra quién será atendido primero
    print("\nSiguiente estudiante a atender:")
    print(cola.primero().mostrar_datos())

    # Atiende al primer estudiante de la cola
    print("\nAtendiendo matrícula de:")
    atendido = cola.desencolar(materia="Estructuras de Datos")

    # Muestra los datos del estudiante atendido
    print(atendido.mostrar_datos())
    print("Materias matriculadas:", atendido.get_materias())

    # Muestra la cola después de la atención
    print("\nCola después de atender:")
    cola.mostrar()

    # Prueba de la lista doblemente enlazada de historial
    print("\nHistorial de atenciones (adelante):")
    historial = HistorialAtenciones()
    historial.agregar(atendido, "Estructuras de Datos")
    for est, mat in historial.listar_adelante():
        print(f"{est.mostrar_datos()} -> {mat}")

    print("\nHistorial de atenciones (hacia atrás):")
    for est, mat in historial.listar_atras():
        print(f"{est.mostrar_datos()} -> {mat}")
