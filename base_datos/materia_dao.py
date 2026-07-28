"""
----------------------------------------------------------
Sistema de Matriculación UAE
Módulo: base_datos/materia_dao.py

Gestiona las operaciones CRUD de las materias (asignaturas)
del sistema en la base de datos SQLite.
----------------------------------------------------------
"""

import os
import sys
import sqlite3

# Agrega la ruta principal del proyecto para poder importar módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modelo.estudiante import Materia

# La base de datos es la misma que usa estudiante_dao.py
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "universidad.db")


def obtener_conexion():
    """Crea y devuelve una conexión con la base de datos."""
    return sqlite3.connect(DB_PATH)


def inicializar_tabla_materia():
    """Crea la tabla materia si aún no existe."""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS materia(
            id_materia INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_materia TEXT,
            creditos INTEGER
        )
    """)

    conexion.commit()
    conexion.close()


def crear_materia(materia: Materia):
    """Registra una nueva materia. (Operación CREATE)
    Devuelve el id autogenerado de la materia creada."""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO materia (nombre_materia, creditos) VALUES (?, ?)",
        (materia.get_nombre_materia(), materia.get_creditos()),
    )

    conexion.commit()
    id_generado = cursor.lastrowid
    conexion.close()

    return id_generado


def leer_materias():
    """Recupera todas las materias registradas. (Operación READ)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT id_materia, nombre_materia, creditos FROM materia")
    filas = cursor.fetchall()

    conexion.close()

    return [
        Materia(nombre, creditos, id_materia)
        for id_materia, nombre, creditos in filas
    ]


def actualizar_materia(id_materia, nombre_materia=None, creditos=None):
    """Actualiza los datos de una materia existente. (Operación UPDATE)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    if nombre_materia is not None:
        cursor.execute(
            "UPDATE materia SET nombre_materia = ? WHERE id_materia = ?",
            (nombre_materia, id_materia),
        )

    if creditos is not None:
        cursor.execute(
            "UPDATE materia SET creditos = ? WHERE id_materia = ?",
            (creditos, id_materia),
        )

    conexion.commit()
    conexion.close()


def eliminar_materia(id_materia):
    """Elimina una materia de la base de datos. (Operación DELETE)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM materia WHERE id_materia = ?", (id_materia,))
    filas_afectadas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return filas_afectadas > 0


# ---------------------------------------------------
# Bloque de pruebas del módulo
# ---------------------------------------------------
if __name__ == "__main__":

    inicializar_tabla_materia()

    id_nueva = crear_materia(Materia("Programación Orientada a Objetos", 5))
    print(f"Materia creada con id {id_nueva}")

    print("\nMaterias registradas:")
    for m in leer_materias():
        print(m.mostrar_datos())

    actualizar_materia(id_nueva, creditos=6)
    print("\nDespués de actualizar créditos:")
    for m in leer_materias():
        if m.get_id_materia() == id_nueva:
            print(m.mostrar_datos())

    eliminada = eliminar_materia(id_nueva)
    print("\nMateria de prueba eliminada:" , eliminada)
