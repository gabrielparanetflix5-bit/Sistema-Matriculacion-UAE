"""
----------------------------------------------------------
Sistema de Matriculación UAE
Módulo: base_datos/matricula_dao.py

Gestiona la relación N a N entre estudiantes y materias:
qué materias tiene matriculadas cada estudiante.
----------------------------------------------------------
"""

import os
import sys
import sqlite3

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "universidad.db")


def obtener_conexion():
    """Crea y devuelve una conexión con la base de datos."""
    return sqlite3.connect(DB_PATH)


def inicializar_tabla_matricula():
    """Crea la tabla matricula (relación estudiante-materia) si no existe."""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matricula(
            id_matricula INTEGER PRIMARY KEY AUTOINCREMENT,
            id_estudiante INTEGER NOT NULL,
            id_materia INTEGER NOT NULL,
            FOREIGN KEY (id_estudiante) REFERENCES estudiante(id_estudiante),
            FOREIGN KEY (id_materia) REFERENCES materia(id_materia)
        )
    """)

    conexion.commit()
    conexion.close()


def matricular_estudiante_en_materia(cedula_estudiante, id_materia):
    """Registra en la BD que un estudiante (por cédula) quedó
    matriculado en una materia (por id). (Operación CREATE)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # Busca el id interno del estudiante a partir de su cédula
    cursor.execute(
        "SELECT id_estudiante FROM estudiante WHERE cedula = ?",
        (cedula_estudiante,),
    )
    fila = cursor.fetchone()

    if fila is None:
        conexion.close()
        raise ValueError(f"No existe un estudiante con la cédula {cedula_estudiante}")

    id_estudiante = fila[0]

    cursor.execute(
        "INSERT INTO matricula (id_estudiante, id_materia) VALUES (?, ?)",
        (id_estudiante, id_materia),
    )

    conexion.commit()
    conexion.close()


def listar_materias_de_estudiante(cedula_estudiante):
    """Devuelve una lista de tuplas (nombre_materia, creditos) con
    las materias matriculadas por un estudiante. (Operación READ)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT m.nombre_materia, m.creditos
        FROM matricula mt
        JOIN materia m ON mt.id_materia = m.id_materia
        JOIN estudiante e ON e.id_estudiante = mt.id_estudiante
        WHERE e.cedula = ?
    """, (cedula_estudiante,))

    resultado = cursor.fetchall()
    conexion.close()

    return resultado


def eliminar_matricula(cedula_estudiante, id_materia):
    """Retira a un estudiante de una materia. (Operación DELETE)"""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM matricula
        WHERE id_materia = ?
        AND id_estudiante = (SELECT id_estudiante FROM estudiante WHERE cedula = ?)
    """, (id_materia, cedula_estudiante))

    filas_afectadas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return filas_afectadas > 0


# ---------------------------------------------------
# Bloque de pruebas del módulo
# ---------------------------------------------------
if __name__ == "__main__":
    from base_datos.estudiante_dao import inicializar_base_datos, existe_estudiante, crear_estudiante
    from base_datos.materia_dao import inicializar_tabla_materia, crear_materia
    from modelo.estudiante import Estudiante, Materia

    inicializar_base_datos()
    inicializar_tabla_materia()
    inicializar_tabla_matricula()

    if not existe_estudiante("0999999999"):
        crear_estudiante(Estudiante("0999999999", "Prueba Matricula", "Ciencias de la Computación", 1))

    id_materia = crear_materia(Materia("Programación Web", 4))

    matricular_estudiante_en_materia("0999999999", id_materia)

    print("Materias matriculadas por el estudiante de prueba:")
    for nombre, creditos in listar_materias_de_estudiante("0999999999"):
        print(f"- {nombre} ({creditos} créditos)")
