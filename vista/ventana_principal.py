"""
Requisito número 5 - Taller 13
Avance de la interfaz gráfica: permite ejecutar la mayoría de las
funcionalidades principales del sistema, integrando las clases del
dominio (Estudiante), la estructura de datos (ColaEspera), el
algoritmo de ordenamiento y la base de datos SQLite.

Grupo 6
DAYANNA MUÑOZ
JESSICA GUAMAN
Gabriel Coello Rosado
GEOVANNY CHIRIBOGA
"""

import os #gestiona la rutas de archivos y carpetas del sistema operativo 

import sys # manipula la configuraciones como la ruta de búsqueda de módulos

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# `sys.path.append` agrega esa raiz a Python para poder importar carpetas de otros modulos.
# El primer `os.path.dirname` obtiene la carpeta donde esta el script.
# El segundo `os.path.dirname` sube un nivel a la raiz del proyecto.
# `os.path.abspath` la convierte en una ruta absoluta en el disco.
# `__file__` obtiene la ruta de este archivo script.


import tkinter as tk # Importa la libreria grafica nativa Tkinter asignandole el alias corto 'tk'
from tkinter import messagebox # Importa el submódulo 'messagebox' para mostrar ventanas emergentes de alerta/información

from modelo.estudiante import Estudiante # Importa la clase 'Estudiante' desde el paquete 'modelo'
from estructura.lista_enlazada import ColaEspera # Importa la estructura de datos 'ColaEspera' desde 'estructura'
from ordenamiento.ordenamiento import ordenar_burbuja_por_nombre # Importa el algoritmo de ordenamiento por nombre
from base_datos.estudiante_dao import inicializar_base_datos, crear_estudiante, leer_estudiantes # Importa las funciones DAO de la BD


# Cola de espera para matrícula (vive mientras esté abierto el programa)
cola_matricula = ColaEspera()


# ---------- Funciones que conectan los botones con la lógica ----------

def registrar_estudiante(entry_cedula, entry_nombre, entry_carrera, entry_semestre):
    cedula = entry_cedula.get().strip()# Lee el texto del campo cédula y elimina espacios al inicio/final
    nombre = entry_nombre.get().strip()# Lee el texto del campo nombre y elimina espacios sobrantes
    carrera = entry_carrera.get().strip()# Lee el texto del campo carrera y elimina espacios sobrantes
    semestre_texto = entry_semestre.get().strip()# Lee el texto del campo semestre y elimina espacios sobrantes



    if not cedula or not nombre or not carrera:# Comprueba si alguno de los campos requeridos esta totalmente vacio
        messagebox.showwarning("Datos incompletos", "Cédula, nombre y carrera son obligatorios.")# Despliega ventana emergente de advertencia
        return # Cancela la ejecucion de la funcion para no guardar datos incompletos


    try:#inicia un bloque de prueba
        semestre = int(semestre_texto) if semestre_texto else 1# Intenta convertir el semestre a numero entero; si esta vacio asigna 1 por defecto
    except ValueError:# Se activa si la conversion falla porque el usuario ingreso letras u otros caracteres no numericos
        messagebox.showwarning("Dato inválido", "El semestre debe ser un número.")# Muestra mensaje de error por tipo de dato invalido
        return # Cancela la ejecucion de la funcion para corregir el dato



    nuevo_estudiante = Estudiante(cedula, nombre, carrera, semestre)# Crea un nuevo objeto de la clase Estudiante

    
    crear_estudiante(nuevo_estudiante)# Guarda el registro en la base de datos mediante la función DAO

    
    cola_matricula.encolar(nuevo_estudiante)# Inserta al estudiante al final de la cola enlazada en memoria

    messagebox.showinfo(# Muestra ventana emergente de confirmación
        "Registro exitoso",# Titulo de la ventana emergente
        f"{nombre} fue guardado en la base de datos\ny añadido a la cola de matrícula."# Muestra un Mensaje personalizado usando una f-string

    )

    entry_cedula.delete(0, tk.END)# Limpia el texto del campo cédula
    entry_nombre.delete(0, tk.END)# Limpia el texto del campo nombre
    entry_carrera.delete(0, tk.END)# Limpia el texto del campo carrera
    entry_semestre.delete(0, tk.END)# Limpia el texto del campo semestre


def ver_estudiantes():
    estudiantes = leer_estudiantes()# Consulta y obtiene la lista completa de estudiantes desde la base de datos 

    if not estudiantes:# Evalua si la lista devuelta por la base de datos esta vacia
        messagebox.showinfo("Estudiantes registrados", "Todavía no hay estudiantes registrados.")# Avisa que no hay datos
        return# Finaliza la funcion ya que no hay registros que mostrar

    estudiantes_ordenados = ordenar_burbuja_por_nombre(estudiantes) # Aplica el algoritmo burbuja para ordenar la lista por nombre

    texto = "\n".join(e.mostrar_datos() for e in estudiantes_ordenados)# Formatea los datos de cada estudiante separados por salto de línea
    messagebox.showinfo("Estudiantes registrados (ordenados por nombre)", texto)# Muestra la lista formateada en pantalla


def atender_matricula():#define la función que contiene la lógica para procesar y atender al siguiente estudiante que se encuentra en la cola de espera según el orden de llegada.
    if cola_matricula.esta_vacia():# Verifica si la cola de espera no tiene elementos
        messagebox.showinfo("Cola de matrícula", "No hay estudiantes en espera.")# Alerta de que la cola está vacía
        return# Cancela la ejecución si no hay nadie que atender

    estudiante_atendido = cola_matricula.desencolar(materia="Materia General")# Remueve y retorna al primer estudiante segun regla FIFO
    messagebox.showinfo("Matrícula procesada", f"Se atendió a:\n{estudiante_atendido.mostrar_datos()}")# Informa quien fue atendido


def gestionar_materias():#sirve como un contenedor de código
    messagebox.showinfo("Gestionar materias", "Módulo en desarrollo para la entrega final.")# Muestra aviso de modulo pendiente


# ---------- Construcción de la ventana ----------

def construir_ventana():
    inicializar_base_datos()# Verifica y crea las tablas de la base de datos en caso de no existir aun

    ventana = tk.Tk()# Crea el objeto ventana principal de la aplicación

    ventana.title("Sistema de Matriculación UAE - Avance 60%")# Define el texto que aparece en la barra superior
    ventana.geometry("420x520")# Establece las dimensiones fijas de la ventana en pixeles (ancho x alto)


    titulo = tk.Label(# Crea un componente de etiqueta para el titulo principal
        ventana,# Asigna la ventana principal como padre contenedor
        text="Sistema de Matriculación\nUniversidad Agraria del Ecuador",# Texto visible
        font=("Arial", 12, "bold"),# Define la fuente Arial, de tamaño 12 y en negrita
        justify="center",# Alinea el texto al centro
    )
    titulo.pack(pady=15)# Coloca la etiqueta en la ventana dejando 15 pixeles de espacio vertical

    frame_formulario = tk.Frame(ventana)# Crea un marco interno para agrupar visualmente las cajas de texto
    frame_formulario.pack(pady=5)# Coloca el marco en la ventana principal dejando 5 pixeles de margen

    tk.Label(frame_formulario, text="Cédula:").grid(row=0, column=0, sticky="e", padx=5, pady=3)# Etiqueta "Cedula" alineada a la derecha en fila 0, col 0
    entry_cedula = tk.Entry(frame_formulario)# Campo de entrada de texto para la cedula
    entry_cedula.grid(row=0, column=1, pady=3)# Ubica el campo de entrada en la fila 0, columna 1

    tk.Label(frame_formulario, text="Nombre:").grid(row=1, column=0, sticky="e", padx=5, pady=3)# Etiqueta "Nombre" alineada a la derecha en fila 1, col 0
    entry_nombre = tk.Entry(frame_formulario)# Campo de entrada de texto para el nombre
    entry_nombre.grid(row=1, column=1, pady=3)# Ubica el campo de entrada en la fila 1, columna 1

    tk.Label(frame_formulario, text="Carrera:").grid(row=2, column=0, sticky="e", padx=5, pady=3)# Etiqueta "Carrera" alineada a la derecha en fila 2, col 0
    entry_carrera = tk.Entry(frame_formulario)# Campo de entrada de texto para la carrera
    entry_carrera.grid(row=2, column=1, pady=3)# Ubica el campo de entrada en la fila 2, columna 1


    tk.Label(frame_formulario, text="Semestre:").grid(row=3, column=0, sticky="e", padx=5, pady=3)# Etiqueta "Semestre" alineada a la derecha en fila 3, col 0
    entry_semestre = tk.Entry(frame_formulario)# Campo de entrada de texto para el semestre
    entry_semestre.grid(row=3, column=1, pady=3)# Ubica el campo de entrada en la fila 3, columna 1

    btn_registrar = tk.Button(# Crea el boton para guardar datos
        ventana,# Contenedor padre
        text="Registrar Estudiante",# Texto del botón
        command=lambda: registrar_estudiante(entry_cedula, entry_nombre, entry_carrera, entry_semestre),# Ejecuta la función al hacer clic pasando los parámetros
    )
    btn_registrar.pack(pady=8)# Empaqueta el botón con separación vertical de 8 píxeles
    btn_ver = tk.Button(ventana, text="Ver Estudiantes Registrados", command=ver_estudiantes)# Botón para ver lista de estudiantes
    btn_ver.pack(pady=5)# Empaqueta el botón con margen vertical de 5 píxeles

    btn_atender = tk.Button(# Boton para procesar el turno en cola
        ventana, text="Atender Siguiente en Cola de Matrícula", command=atender_matricula# Llama a la funcion atender_matricula
    )
    btn_atender.pack(pady=5)# Agrega el boton a la ventana

    btn_materias = tk.Button(ventana, text="Gestionar Materias", command=gestionar_materias)# Boton secundario de materias
    btn_materias.pack(pady=5)# Agrega el boton a la ventana


    return ventana # Devuelve el objeto de la ventana configurada


if __name__ == "__main__":# Comprueba si el script se está ejecutando directamente como programa principal
    ventana = construir_ventana()# Llama a la función que arma la interfaz gráfica y retorna la ventana
    ventana.mainloop()# Inicia el bucle de eventos para mantener la ventana abierta y escuchando la interacción del usuario
