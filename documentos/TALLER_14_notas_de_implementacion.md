# Taller 14 — Notas de la implementación final (100%)
**Sistema de Matriculación UAE — Grupo 6**

Este documento resume qué se agregó sobre el avance del 60% (Taller 13)
para completar el 100% de la implementación, siguiendo la rúbrica del Taller 14.

## 1. Clases del dominio (encapsulamiento, herencia, polimorfismo, sobrecarga, abstracción)
Archivo: `modelo/estudiante.py`
- `Persona` ahora es una **clase abstracta** (`ABC` + `@abstractmethod obtener_rol`).
  No se puede instanciar directamente.
- `Estudiante` y `Docente` heredan de `Persona` e implementan `obtener_rol`
  (polimorfismo).
- `Estudiante.matricular_materia()` está **sobrecargado** con
  `@singledispatchmethod`: acepta un `str` (nombre de materia) o un
  objeto `Materia` completo, ejecutando lógica distinta según el tipo.
- Se agregó la clase `Materia` (encapsulamiento con getters/setters).

## 2. Estructura de datos enlazada
Archivo: `estructura/lista_enlazada.py`
- `ColaEspera`: lista enlazada simple (ya existía) usada como cola FIFO
  de matrícula.
- **Nuevo:** `HistorialAtenciones`, una lista **doblemente enlazada**
  que registra cada matrícula atendida y permite recorrerla hacia
  adelante y hacia atrás.

## 3. Ordenamiento y búsqueda
Archivo: `ordenamiento/ordenamiento.py`
- Ordenamiento básico: burbuja (por nombre) — ya existía.
- Ordenamiento avanzado: quicksort (por semestre) — ya existía.
- **Nuevo:** inserción (por cédula), usado como paso previo a la
  búsqueda binaria.
- **Nuevo:** `busqueda_lineal_por_cedula` y `busqueda_binaria_por_cedula`.

## 4. Conexión y CRUD completo con SQLite
Archivos: `base_datos/estudiante_dao.py`, `base_datos/materia_dao.py`,
`base_datos/matricula_dao.py`
- `estudiante_dao.py`: ya tenía Crear y Leer; se agregaron
  `actualizar_estudiante` (UPDATE) y `eliminar_estudiante` (DELETE),
  además de `obtener_estudiante_por_cedula`.
- **Nuevo** `materia_dao.py`: CRUD completo de materias.
- **Nuevo** `matricula_dao.py`: relación estudiante–materia (tabla
  `matricula`), con inserción, consulta y eliminación.
- El archivo `base_datos/universidad.db` incluye datos de ejemplo en
  las 4 tablas (`carrera`, `estudiante`, `materia`, `matricula`).

## 5. Controlador (patrón MVC)
Archivo: `controlador/matricula_controlador.py` (antes vacío)
- Nueva clase `MatriculaControlador`: centraliza toda la lógica de
  negocio (CRUD, cola de espera, historial, ordenamiento, búsqueda y
  materias) para que la vista (GUI) no dependa directamente de SQLite
  ni de las estructuras de datos.

## 6. Interfaz gráfica (GUI) terminada
Archivo: `vista/ventana_principal.py`
- Reconstruida con `ttk.Notebook` en 3 pestañas:
  1. **Estudiantes**: registrar, actualizar, eliminar, listar
     (ordenado por nombre/semestre) y buscar (lineal y binaria).
  2. **Matrícula**: ver la cola de espera, atender al siguiente
     estudiante y consultar el historial de atenciones.
  3. **Materias**: crear, eliminar y listar materias, además de
     matricular estudiantes en una materia y consultar sus materias.

## Nota sobre el formato de entrega
El Taller 14 solicita un único archivo `.py`. Por acuerdo con el
docente/estructura de nuestro repositorio, se mantiene la
organización modular en carpetas (`modelo/`, `estructura/`,
`ordenamiento/`, `base_datos/`, `controlador/`, `vista/`) tal como se
entregó en el Taller 13, ya que refleja mejor el diseño por capas
(MVC) del sistema. Para ejecutar la aplicación completa, correr:

```
python vista/ventana_principal.py
```
