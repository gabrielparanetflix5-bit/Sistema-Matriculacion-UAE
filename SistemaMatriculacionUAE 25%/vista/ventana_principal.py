"""Requisito numero 5
   Grupo 6
   Gabriel Coello Rosado
"""

#Importamos la libreria tkinter para poder usar funciones para crear graficas 
import tkinter as tk #Libreria para crear graficas y le asignamos un apodo tk

#Primeros pasos para la interfaz grafica
ventana = tk.Tk() #Creamos la ventana principal del programa
ventana.title("U3 S12 Taller 12 Avance del 25%") #Titulo de la ventana
ventana.geometry("500x300") #Ancho por alto de la ventana

titulo = tk.Label(ventana,text="Sistema de Matriculacion\nUniversidad Agraria del Ecuador") #Creamos un cuadro de texto dentro de la ventana
titulo.pack(pady=20) #Mostramos lo que contiene titulo y le damos un espacio de 20 pixeles verticales desde el borde superior



btn_estudiantes = tk.Button(ventana,text="Registrar Estudiante")
btn_estudiantes.pack(pady=5)

btn_materias = tk.Button(ventana,text="Gestionar Materias")
btn_materias.pack(pady=5)

btn_matriculas = tk.Button(ventana,text="Realizar Matricula")
btn_matriculas.pack(pady=5)

ventana.mainloop() #Mantenemos la ventana abierta en espera de acciones"""
