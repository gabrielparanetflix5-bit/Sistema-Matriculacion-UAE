"""
Requisito número 1 - Taller 13
Clases principales del sistema: Persona, Estudiante y Docente.
Se implementan los conceptos de encapsulamiento, herencia y polimorfismo.
Sistema de Matriculación UAE.
"""


class Persona:
    """Clase base que almacena la información común de todas las personas."""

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

    # Muestra los datos básicos de la persona
    def mostrar_datos(self):
        return f"Cédula: {self.__cedula} | Nombre: {self.__nombre}"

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

    # Agrega una materia a la lista de matrícula
    def matricular_materia(self, nombre_materia):
        self.__materias_matriculadas.append(nombre_materia)

    # Devuelve las materias matriculadas
    def get_materias(self):
        return self.__materias_matriculadas

    # Sobrescribe el método mostrar_datos de Persona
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

    # Sobrescribe el método mostrar_datos de Persona
    def mostrar_datos(self):
        datos_base = super().mostrar_datos()
        return f"{datos_base} | Título: {self.__titulo_academico} | Materia asignada: {self.__materia_asignada}"


# Prueba del funcionamiento de las clases
if __name__ == "__main__":

    # Lista de objetos de diferentes tipos
    personas = [
        Estudiante(
            "0923456789",
            "Gabriel Coello",
            "Ingeniería en Ciencias de la Computación",
            3
        ),
        Docente(
            "0912345678",
            "Ing. Bryan Vélez",
            "Máster en Ciencias",
            "Lenguaje de Programación 2"
        ),
    ]

    # Ejecuta mostrar_datos según el tipo de objeto
    for persona in personas:
        print(persona.mostrar_datos())
