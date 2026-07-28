"""
----------------------------------------------------------
Sistema de Matriculación UAE
Módulo: vista/ventana_principal.py

Interfaz gráfica de usuario (GUI) - Entrega Final (Taller 14).
Construida con Tkinter, organizada en pestañas (ttk.Notebook)
que cubren el 100% de las funcionalidades del sistema:

  Pestaña "Estudiantes" -> Registrar, Ver (ordenados), Buscar
                            (lineal/binaria), Actualizar, Eliminar.
  Pestaña "Matrícula"    -> Cola de espera FIFO, atender siguiente
                            y ver el historial de atenciones.
  Pestaña "Materias"     -> Crear/ver/eliminar materias y
                            matricular estudiantes en ellas.

Toda la lógica de negocio vive en el Controlador
(controlador/matricula_controlador.py); esta vista solo se
encarga de la presentación y de leer/mostrar datos.

Grupo 6
DAYANNA MUÑOZ
JESSICA GUAMAN
Gabriel Coello Rosado
GEOVANNY CHIRIBOGA
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from tkinter import ttk, messagebox

from controlador.matricula_controlador import MatriculaControlador


# Instancia única del controlador que usará toda la interfaz
controlador = MatriculaControlador()


# ================================================================
# PESTAÑA 1: ESTUDIANTES
# ================================================================

def construir_pestana_estudiantes(notebook):
    pestana = ttk.Frame(notebook)
    notebook.add(pestana, text="Estudiantes")

    # ---- Formulario de registro / edición ----
    frame_formulario = ttk.LabelFrame(pestana, text="Registrar / Actualizar estudiante")
    frame_formulario.pack(fill="x", padx=10, pady=10)

    ttk.Label(frame_formulario, text="Cédula:").grid(row=0, column=0, sticky="e", padx=5, pady=3)
    entry_cedula = ttk.Entry(frame_formulario)
    entry_cedula.grid(row=0, column=1, pady=3, sticky="we")

    ttk.Label(frame_formulario, text="Nombre:").grid(row=1, column=0, sticky="e", padx=5, pady=3)
    entry_nombre = ttk.Entry(frame_formulario)
    entry_nombre.grid(row=1, column=1, pady=3, sticky="we")

    ttk.Label(frame_formulario, text="Carrera:").grid(row=2, column=0, sticky="e", padx=5, pady=3)
    entry_carrera = ttk.Entry(frame_formulario)
    entry_carrera.grid(row=2, column=1, pady=3, sticky="we")

    ttk.Label(frame_formulario, text="Semestre:").grid(row=3, column=0, sticky="e", padx=5, pady=3)
    entry_semestre = ttk.Entry(frame_formulario)
    entry_semestre.grid(row=3, column=1, pady=3, sticky="we")

    frame_formulario.columnconfigure(1, weight=1)

    def limpiar_formulario():
        entry_cedula.delete(0, tk.END)
        entry_nombre.delete(0, tk.END)
        entry_carrera.delete(0, tk.END)
        entry_semestre.delete(0, tk.END)

    def leer_semestre_o_none():
        texto = entry_semestre.get().strip()
        if not texto:
            return None
        try:
            return int(texto)
        except ValueError:
            messagebox.showwarning("Dato inválido", "El semestre debe ser un número.")
            return "ERROR"

    def accion_registrar():
        cedula = entry_cedula.get().strip()
        nombre = entry_nombre.get().strip()
        carrera = entry_carrera.get().strip()

        if not cedula or not nombre or not carrera:
            messagebox.showwarning("Datos incompletos", "Cédula, nombre y carrera son obligatorios.")
            return

        semestre = leer_semestre_o_none()
        if semestre == "ERROR":
            return
        semestre = semestre or 1

        try:
            controlador.registrar_estudiante(cedula, nombre, carrera, semestre)
        except ValueError as error:
            messagebox.showerror("Error al registrar", str(error))
            return

        messagebox.showinfo(
            "Registro exitoso",
            f"{nombre} fue guardado en la base de datos\ny añadido a la cola de matrícula.",
        )
        limpiar_formulario()
        refrescar_tabla()

    def accion_actualizar():
        cedula = entry_cedula.get().strip()
        if not cedula:
            messagebox.showwarning("Dato requerido", "Ingresa la cédula del estudiante a actualizar.")
            return

        nombre = entry_nombre.get().strip() or None
        carrera = entry_carrera.get().strip() or None
        semestre = leer_semestre_o_none()
        if semestre == "ERROR":
            return

        try:
            controlador.actualizar_estudiante(cedula, nombre=nombre, carrera=carrera, semestre=semestre)
        except ValueError as error:
            messagebox.showerror("Error al actualizar", str(error))
            return

        messagebox.showinfo("Actualizado", f"El estudiante {cedula} fue actualizado.")
        limpiar_formulario()
        refrescar_tabla()

    def accion_eliminar():
        cedula = entry_cedula.get().strip()
        if not cedula:
            messagebox.showwarning("Dato requerido", "Ingresa la cédula del estudiante a eliminar.")
            return

        if not messagebox.askyesno("Confirmar", f"¿Eliminar al estudiante con cédula {cedula}?"):
            return

        eliminado = controlador.eliminar_estudiante(cedula)
        if eliminado:
            messagebox.showinfo("Eliminado", "El estudiante fue eliminado correctamente.")
        else:
            messagebox.showwarning("No encontrado", "No existe un estudiante con esa cédula.")
        limpiar_formulario()
        refrescar_tabla()

    frame_botones = ttk.Frame(pestana)
    frame_botones.pack(fill="x", padx=10)

    ttk.Button(frame_botones, text="Registrar", command=accion_registrar).pack(side="left", padx=3)
    ttk.Button(frame_botones, text="Actualizar", command=accion_actualizar).pack(side="left", padx=3)
    ttk.Button(frame_botones, text="Eliminar", command=accion_eliminar).pack(side="left", padx=3)
    ttk.Button(frame_botones, text="Limpiar campos", command=limpiar_formulario).pack(side="left", padx=3)

    # ---- Búsqueda ----
    frame_busqueda = ttk.LabelFrame(pestana, text="Buscar estudiante por cédula")
    frame_busqueda.pack(fill="x", padx=10, pady=10)

    entry_busqueda = ttk.Entry(frame_busqueda)
    entry_busqueda.pack(side="left", padx=5, pady=5, fill="x", expand=True)

    def accion_buscar_lineal():
        cedula = entry_busqueda.get().strip()
        estudiante = controlador.buscar_estudiante_lineal(cedula)
        mensaje = estudiante.mostrar_datos() if estudiante else "No se encontró ningún estudiante."
        messagebox.showinfo("Búsqueda lineal", mensaje)

    def accion_buscar_binaria():
        cedula = entry_busqueda.get().strip()
        estudiante = controlador.buscar_estudiante_binaria(cedula)
        mensaje = estudiante.mostrar_datos() if estudiante else "No se encontró ningún estudiante."
        messagebox.showinfo("Búsqueda binaria", mensaje)

    ttk.Button(frame_busqueda, text="Búsqueda lineal", command=accion_buscar_lineal).pack(side="left", padx=3)
    ttk.Button(frame_busqueda, text="Búsqueda binaria", command=accion_buscar_binaria).pack(side="left", padx=3)

    # ---- Tabla de estudiantes ----
    frame_tabla = ttk.LabelFrame(pestana, text="Estudiantes registrados")
    frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

    columnas = ("cedula", "nombre", "carrera", "semestre")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=8)
    for col, titulo in zip(columnas, ("Cédula", "Nombre", "Carrera", "Semestre")):
        tabla.heading(col, text=titulo)
    tabla.pack(fill="both", expand=True, side="left")

    scroll = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
    tabla.configure(yscrollcommand=scroll.set)
    scroll.pack(side="right", fill="y")

    def al_seleccionar_fila(event):
        seleccion = tabla.selection()
        if not seleccion:
            return
        valores = tabla.item(seleccion[0], "values")
        limpiar_formulario()
        entry_cedula.insert(0, valores[0])
        entry_nombre.insert(0, valores[1])
        entry_carrera.insert(0, valores[2])
        entry_semestre.insert(0, valores[3])

    tabla.bind("<<TreeviewSelect>>", al_seleccionar_fila)

    def refrescar_tabla():
        for fila in tabla.get_children():
            tabla.delete(fila)
        for estudiante in controlador.listar_estudiantes_por_nombre():
            tabla.insert("", tk.END, values=(
                estudiante.get_cedula(),
                estudiante.get_nombre(),
                estudiante.get_carrera(),
                estudiante.get_semestre(),
            ))

    ttk.Button(pestana, text="Ordenar por semestre (quicksort)",
               command=lambda: mostrar_por_semestre()).pack(pady=(0, 10))

    def mostrar_por_semestre():
        estudiantes = controlador.listar_estudiantes_por_semestre()
        texto = "\n".join(e.mostrar_datos() for e in estudiantes) or "No hay estudiantes registrados."
        messagebox.showinfo("Estudiantes ordenados por semestre", texto)

    refrescar_tabla()
    return refrescar_tabla


# ================================================================
# PESTAÑA 2: MATRÍCULA (cola de espera + historial)
# ================================================================

def construir_pestana_matricula(notebook, refrescar_estudiantes):
    pestana = ttk.Frame(notebook)
    notebook.add(pestana, text="Matrícula")

    frame_cola = ttk.LabelFrame(pestana, text="Cola de espera (FIFO - lista enlazada)")
    frame_cola.pack(fill="both", expand=True, padx=10, pady=10)

    lista_cola = tk.Listbox(frame_cola, height=8)
    lista_cola.pack(fill="both", expand=True, side="left", padx=(5, 0), pady=5)

    scroll_cola = ttk.Scrollbar(frame_cola, orient="vertical", command=lista_cola.yview)
    lista_cola.configure(yscrollcommand=scroll_cola.set)
    scroll_cola.pack(side="right", fill="y")

    def refrescar_cola():
        lista_cola.delete(0, tk.END)
        for estudiante in controlador.cola_actual():
            lista_cola.insert(tk.END, estudiante.mostrar_datos())

    frame_atender = ttk.Frame(pestana)
    frame_atender.pack(fill="x", padx=10)

    ttk.Label(frame_atender, text="Materia a matricular:").pack(side="left", padx=5)
    entry_materia_cola = ttk.Entry(frame_atender)
    entry_materia_cola.insert(0, "Materia General")
    entry_materia_cola.pack(side="left", padx=5, fill="x", expand=True)

    def accion_atender():
        materia = entry_materia_cola.get().strip() or "Materia General"
        estudiante = controlador.atender_siguiente(materia)
        if estudiante is None:
            messagebox.showinfo("Cola de matrícula", "No hay estudiantes en espera.")
            return
        messagebox.showinfo("Matrícula procesada", f"Se atendió a:\n{estudiante.mostrar_datos()}")
        refrescar_cola()
        refrescar_historial()

    ttk.Button(frame_atender, text="Atender siguiente", command=accion_atender).pack(side="left", padx=5)

    frame_historial = ttk.LabelFrame(pestana, text="Historial de atenciones (lista doblemente enlazada)")
    frame_historial.pack(fill="both", expand=True, padx=10, pady=10)

    lista_historial = tk.Listbox(frame_historial, height=8)
    lista_historial.pack(fill="both", expand=True, side="left", padx=(5, 0), pady=5)

    scroll_hist = ttk.Scrollbar(frame_historial, orient="vertical", command=lista_historial.yview)
    lista_historial.configure(yscrollcommand=scroll_hist.set)
    scroll_hist.pack(side="right", fill="y")

    def refrescar_historial():
        lista_historial.delete(0, tk.END)
        for estudiante, materia in controlador.historial_atenciones():
            lista_historial.insert(tk.END, f"{estudiante.mostrar_datos()} -> {materia}")

    refrescar_cola()
    refrescar_historial()

    return refrescar_cola


# ================================================================
# PESTAÑA 3: MATERIAS
# ================================================================

def construir_pestana_materias(notebook):
    pestana = ttk.Frame(notebook)
    notebook.add(pestana, text="Materias")

    frame_form = ttk.LabelFrame(pestana, text="Crear materia")
    frame_form.pack(fill="x", padx=10, pady=10)

    ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky="e", padx=5, pady=3)
    entry_nombre_materia = ttk.Entry(frame_form)
    entry_nombre_materia.grid(row=0, column=1, pady=3, sticky="we")

    ttk.Label(frame_form, text="Créditos:").grid(row=1, column=0, sticky="e", padx=5, pady=3)
    entry_creditos = ttk.Entry(frame_form)
    entry_creditos.grid(row=1, column=1, pady=3, sticky="we")

    frame_form.columnconfigure(1, weight=1)

    frame_tabla = ttk.LabelFrame(pestana, text="Materias registradas")
    frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

    columnas = ("id", "nombre", "creditos")
    tabla_materias = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=6)
    for col, titulo in zip(columnas, ("ID", "Nombre", "Créditos")):
        tabla_materias.heading(col, text=titulo)
    tabla_materias.pack(fill="both", expand=True, side="left")

    scroll_mat = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla_materias.yview)
    tabla_materias.configure(yscrollcommand=scroll_mat.set)
    scroll_mat.pack(side="right", fill="y")

    def refrescar_materias():
        for fila in tabla_materias.get_children():
            tabla_materias.delete(fila)
        for materia in controlador.listar_materias():
            tabla_materias.insert("", tk.END, values=(
                materia.get_id_materia(),
                materia.get_nombre_materia(),
                materia.get_creditos(),
            ))

    def accion_crear_materia():
        nombre = entry_nombre_materia.get().strip()
        creditos_texto = entry_creditos.get().strip()

        if not nombre or not creditos_texto:
            messagebox.showwarning("Datos incompletos", "Ingresa el nombre y los créditos de la materia.")
            return

        try:
            creditos = int(creditos_texto)
        except ValueError:
            messagebox.showwarning("Dato inválido", "Los créditos deben ser un número.")
            return

        controlador.crear_materia(nombre, creditos)
        entry_nombre_materia.delete(0, tk.END)
        entry_creditos.delete(0, tk.END)
        refrescar_materias()

    def accion_eliminar_materia():
        seleccion = tabla_materias.selection()
        if not seleccion:
            messagebox.showwarning("Selecciona una materia", "Selecciona una materia de la tabla para eliminarla.")
            return
        id_materia = tabla_materias.item(seleccion[0], "values")[0]
        controlador.eliminar_materia(id_materia)
        refrescar_materias()

    frame_botones_materia = ttk.Frame(pestana)
    frame_botones_materia.pack(fill="x", padx=10)
    ttk.Button(frame_botones_materia, text="Crear materia", command=accion_crear_materia).pack(side="left", padx=3)
    ttk.Button(frame_botones_materia, text="Eliminar seleccionada", command=accion_eliminar_materia).pack(side="left", padx=3)

    # ---- Matricular estudiante en una materia ----
    frame_matricular = ttk.LabelFrame(pestana, text="Matricular estudiante en una materia")
    frame_matricular.pack(fill="x", padx=10, pady=10)

    ttk.Label(frame_matricular, text="Cédula del estudiante:").grid(row=0, column=0, sticky="e", padx=5, pady=3)
    entry_cedula_matricula = ttk.Entry(frame_matricular)
    entry_cedula_matricula.grid(row=0, column=1, pady=3, sticky="we")
    frame_matricular.columnconfigure(1, weight=1)

    def accion_matricular():
        seleccion = tabla_materias.selection()
        cedula = entry_cedula_matricula.get().strip()

        if not seleccion:
            messagebox.showwarning("Selecciona una materia", "Selecciona una materia de la tabla.")
            return
        if not cedula:
            messagebox.showwarning("Dato requerido", "Ingresa la cédula del estudiante.")
            return

        valores = tabla_materias.item(seleccion[0], "values")
        id_materia, nombre_materia = valores[0], valores[1]

        try:
            controlador.matricular_en_materia(cedula, id_materia, nombre_materia=nombre_materia)
        except ValueError as error:
            messagebox.showerror("Error al matricular", str(error))
            return

        messagebox.showinfo("Matrícula registrada", f"Estudiante {cedula} matriculado en {nombre_materia}.")

    ttk.Button(frame_matricular, text="Matricular en la materia seleccionada",
               command=accion_matricular).grid(row=1, column=0, columnspan=2, pady=5)

    def accion_ver_materias_estudiante():
        cedula = entry_cedula_matricula.get().strip()
        if not cedula:
            messagebox.showwarning("Dato requerido", "Ingresa la cédula del estudiante.")
            return
        materias = controlador.materias_de_estudiante(cedula)
        if not materias:
            messagebox.showinfo("Materias matriculadas", "Este estudiante no tiene materias matriculadas.")
            return
        texto = "\n".join(f"{nombre} ({creditos} créditos)" for nombre, creditos in materias)
        messagebox.showinfo("Materias matriculadas", texto)

    ttk.Button(frame_matricular, text="Ver materias del estudiante",
               command=accion_ver_materias_estudiante).grid(row=2, column=0, columnspan=2, pady=(0, 5))

    refrescar_materias()
    return refrescar_materias


# ================================================================
# CONSTRUCCIÓN DE LA VENTANA PRINCIPAL
# ================================================================

def construir_ventana():
    ventana = tk.Tk()
    ventana.title("Sistema de Matriculación UAE - Entrega Final (100%)")
    ventana.geometry("640x640")

    titulo = ttk.Label(
        ventana,
        text="Sistema de Matriculación\nUniversidad Agraria del Ecuador",
        font=("Arial", 13, "bold"),
        justify="center",
    )
    titulo.pack(pady=10)

    notebook = ttk.Notebook(ventana)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    refrescar_estudiantes = construir_pestana_estudiantes(notebook)
    construir_pestana_matricula(notebook, refrescar_estudiantes)
    construir_pestana_materias(notebook)

    return ventana


if __name__ == "__main__":
    ventana = construir_ventana()
    ventana.mainloop()
