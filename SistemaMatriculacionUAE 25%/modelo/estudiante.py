"""
Requisito número 2 taller 12
Clase del dominio: Estudiante
Sistema de Matriculación UAE
"""

class Estudiante: #Creamos una clase llamada Estudiante

    # Constructor de la clase
    def __init__(self, cedula, nombre, carrera):
        # Atributos privados (encapsulamiento)
        self.__cedula = cedula
        self.__nombre = nombre
        self.__carrera = carrera

    # Método para obtener la cédula
    def get_cedula(self):
        return self.__cedula

    # Método para modificar la cédula
    def set_cedula(self, nueva_cedula):
        self.__cedula = nueva_cedula

    # Método para obtener el nombre
    def get_nombre(self):
        return self.__nombre

    # Método para modificar el nombre
    def set_nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    # Método para obtener la carrera
    def get_carrera(self):
        return self.__carrera

    # Método para modificar la carrera
    def set_carrera(self, nueva_carrera):
        self.__carrera = nueva_carrera

    # Método para mostrar la información del estudiante
    def mostrar_datos(self):
        print("Cédula:", self.__cedula)
        print("Nombre:", self.__nombre)
        print("Carrera:", self.__carrera)

    # Prueba de la clase

estudiante1 = Estudiante(
    "0923456789",
    "Gabriel Coello",
    "Ingeniería en Ciencias de la Computación"
)

estudiante1.mostrar_datos()

