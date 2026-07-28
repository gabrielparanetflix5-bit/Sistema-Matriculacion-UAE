"""
----------------------------------------------------------
Sistema de Matriculación UAE
Módulo: modelo/estudiante.py

Clases del dominio del problema: Persona (clase abstracta),
Estudiante, Docente y Materia.

Conceptos de Programación Orientada a Objetos aplicados:
  - Encapsulamiento -> atributos privados (__) con getters/setters.
  - Herencia        -> Estudiante y Docente heredan de Persona.
  - Polimorfismo    -> mostrar_datos() y obtener_rol() se comportan
                        distinto según la subclase que los invoque.
  - Abstracción     -> Persona es una clase abstracta (ABC) que no
                        puede instanciarse directamente y obliga a
                        sus subclases a implementar obtener_rol().
  - Sobrecarga de métodos -> Estudiante.matricular_materia() acepta
                        tanto un nombre de materia (str) como un
                        objeto Materia, mediante @singledispatchmethod.
----------------------------------------------------------
"""

from abc import ABC, abstractmethod
from functools import singledispatchmethod


class Materia:
    """Representa una materia/asignatura del pensum académico."""

    # Constructor de la clase Materia
    def __init__(self, nombre_materia, creditos, id_materia=None):
        self.__id_materia = id_materia
        self.__nombre_materia = nombre_materia
        self.__creditos = creditos

    # ---- Getters y setters (encapsulamiento) ----
    def get_id_materia(self):
        return self.__id_materia

    def set_id_materia(self, nuevo_id):
        self.__id_materia = nuevo_id

    def get_nombre_materia(self):
        return self.__nombre_materia

    def set_nombre_materia(self, nuevo_nombre):
        self.__nombre_materia = nuevo_nombre

    def get_creditos(self):
        return self.__creditos

    def set_creditos(self, nuevos_creditos):
        self.__creditos = nuevos_creditos

    def mostrar_datos(self):
        return f"Materia: {self.__nombre_materia} | Créditos: {self.__creditos}"

    def __str__(self):
        return self.mostrar_datos()


class Persona(ABC):
    """Clase base ABSTRACTA que almacena la información común de
    todas las personas del sistema. No puede instanciarse
    directamente: cada subclase debe definir su propio rol."""

    # Constructor de la clase
    def __init__(self, cedula, nombre):

        # Datos privados de la persona
        self.__cedula = cedula
        self.__nombre = nombre

    # Devuelve la cédula registrada
    def get_cedula(self):
        return self.__cedula

    # Actualiza la cédula
    def set_cedula(self, nueva_cedula):
        self.__cedula = nueva_cedula

    # Devuelve el nombre registrado
    def get_nombre(self):
        return self.__nombre

    # Actualiza el nombre
    def set_nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    # Método abstracto: obliga a cada subclase concreta a indicar
    # cuál es su rol dentro del sistema (Estudiante, Docente, etc.)
    @abstractmethod
    def obtener_rol(self):
        """Cada subclase concreta debe implementar este método."""
        raise NotImplementedError

    # Muestra los datos básicos de la persona (comportamiento común)
    def mostrar_datos(self):
        return f"Cédula: {self.__cedula} | Nombre: {self.__nombre} | Rol: {self.obtener_rol()}"

    # Permite mostrar el objeto como texto
    def __str__(self):
        return self.mostrar_datos()


class Estudiante(Persona):
    """Representa a un estudiante que hereda de Persona."""

    def __init__(self, cedula, nombre, carrera, semestre=1):

        # Inicializa los atributos heredados de Persona
        super().__init__(cedula, nombre)

        # Datos propios del estudiante
        self.__carrera = carrera
        self.__semestre = semestre
        self.__materias_matriculadas = []

    # Devuelve la carrera del estudiante
    def get_carrera(self):
        return self.__carrera

    # Actualiza la carrera del estudiante
    def set_carrera(self, nueva_carrera):
        self.__carrera = nueva_carrera

    # Devuelve el semestre actual
    def get_semestre(self):
        return self.__semestre

    # Actualiza el semestre del estudiante
    def set_semestre(self, nuevo_semestre):
        self.__semestre = nuevo_semestre

    # Implementación del método abstracto de Persona (polimorfismo)
    def obtener_rol(self):
        return "Estudiante"

    # -----------------------------------------------------------
    # SOBRECARGA DE MÉTODOS (method overloading)
    # Python no soporta sobrecarga nativa como Java/C++, por lo que
    # se implementa mediante @singledispatchmethod: el método que se
    # ejecuta depende del TIPO del argumento recibido.
    #   - matricular_materia("Cálculo I")   -> versión para str
    #   - matricular_materia(objeto_Materia) -> versión para Materia
    # -----------------------------------------------------------
    @singledispatchmethod
    def matricular_materia(self, materia):
        # Versión genérica: se ejecuta si el tipo no coincide con
        # ninguna de las sobrecargas registradas abajo.
        raise TypeError(
            f"No se puede matricular un objeto de tipo {type(materia).__name__}"
        )

    @matricular_materia.register
    def _(self, materia: str):
        # Sobrecarga para cuando se recibe únicamente el nombre de la materia
        if materia and materia not in self.__materias_matriculadas:
            self.__materias_matriculadas.append(materia)

    @matricular_materia.register
    def _(self, materia: Materia):
        # Sobrecarga para cuando se recibe un objeto Materia completo
        nombre = materia.get_nombre_materia()
        if nombre and nombre not in self.__materias_matriculadas:
            self.__materias_matriculadas.append(nombre)

    # Devuelve las materias matriculadas
    def get_materias(self):
        return self.__materias_matriculadas

    # Sobrescribe el método mostrar_datos de Persona (polimorfismo)
    def mostrar_datos(self):
        datos_base = super().mostrar_datos()
        return f"{datos_base} | Carrera: {self.__carrera} | Semestre: {self.__semestre}"


class Docente(Persona):
    """Representa a un docente que hereda de Persona."""

    def __init__(self, cedula, nombre, titulo_academico, materia_asignada):

        # Inicializa los atributos heredados de Persona
        super().__init__(cedula, nombre)

        # Datos propios del docente
        self.__titulo_academico = titulo_academico
        self.__materia_asignada = materia_asignada

    # Devuelve el título académico
    def get_titulo(self):
        return self.__titulo_academico

    # Devuelve la materia asignada
    def get_materia_asignada(self):
        return self.__materia_asignada

    # Actualiza la materia asignada
    def set_materia_asignada(self, nueva_materia):
        self.__materia_asignada = nueva_materia

    # Implementación del método abstracto de Persona (polimorfismo)
    def obtener_rol(self):
        return "Docente"

    # Sobrescribe el método mostrar_datos de Persona (polimorfismo)
    def mostrar_datos(self):
        datos_base = super().mostrar_datos()
        return f"{datos_base} | Título: {self.__titulo_academico} | Materia asignada: {self.__materia_asignada}"


# Prueba del funcionamiento de las clases
if __name__ == "__main__":

    # Intentar instanciar Persona directamente debe fallar (es abstracta)
    try:
        Persona("0000000000", "Nadie")
    except TypeError as error:
        print(f"[OK] Persona es abstracta y no se puede instanciar -> {error}")

    # Lista de objetos de diferentes tipos (polimorfismo)
    estudiante = Estudiante(
        "0923456789",
        "Gabriel Coello",
        "Ingeniería en Ciencias de la Computación",
        3,
    )

    docente = Docente(
        "0912345678",
        "Ing. Bryan Vélez",
        "Máster en Ciencias",
        "Lenguaje de Programación 2",
    )

    # Demostración de la sobrecarga de métodos (mismo nombre, distinto tipo)
    estudiante.matricular_materia("Estructuras de Datos")            # versión str
    estudiante.matricular_materia(Materia("Bases de Datos II", 4))   # versión Materia

    personas = [estudiante, docente]

    # Ejecuta mostrar_datos según el tipo de objeto
    for persona in personas:
        print(persona.mostrar_datos())

    print("Materias matriculadas:", estudiante.get_materias())
