# Importamos la librería para trabajar con SQLite
import sqlite3

# PASO 1: Conectar o crear la base de datos
conexion = sqlite3.connect("universidad.db")

# PASO 2: Crear el cursor
cursor = conexion.cursor()

# PASO 3: Crear la tabla de carreras
cursor.execute("""
CREATE TABLE IF NOT EXISTS carrera(
    id_carrera INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_carrera TEXT
)
""")

# PASO 4: Crear la tabla de estudiantes
cursor.execute("""
CREATE TABLE IF NOT EXISTS estudiante(
    id_estudiante INTEGER PRIMARY KEY AUTOINCREMENT,
    cedula TEXT,
    nombre TEXT,
    correo TEXT
)
""")

# PASO 5: Crear la tabla de materias
cursor.execute("""
CREATE TABLE IF NOT EXISTS materia(
    id_materia INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_materia TEXT,
    creditos INTEGER
)
""")

# PASO 6: Insertar datos de prueba
cursor.execute("""
INSERT INTO estudiante (cedula, nombre, correo)
VALUES (?,?,?)
""", ("0923456789", "Gabriel Coello", "gabriel@uagraria.edu.ec"))

# PASO 7: Guardar cambios
conexion.commit()

# PASO 8: Consultar los datos guardados
cursor.execute("SELECT * FROM estudiante")

# PASO 9: Obtener los registros
resultados = cursor.fetchall()

# PASO 10: Mostrar los resultados
print("ESTUDIANTES REGISTRADOS:")

for estudiante in resultados:
    print(estudiante)

# PASO 11: Cerrar la conexión
conexion.close()
