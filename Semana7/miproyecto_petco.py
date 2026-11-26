# ==========================================================
# ALUMNO: Diego Fernando Hernández Barrón
# ASIGNATURA: Fundamentos de programacion
# SISTEMA DE REGISTRO DE PACIENTES DE PETCO
# ==========================================================

import time
import os

servicios = [
    "Bano",
    "Corte de unas",
    "Corte de pelo",
    "Consulta",
    "Vacuna"
]

menu = [
    ["Bano", 150],
    ["Corte de unas", 80],
    ["Corte de pelo", 200],
    ["Consulta", 250],
    ["Vacuna", 300]
]

precios = {
    "Bano": 150,
    "Corte de unas": 80,
    "Corte de pelo": 200,
    "Consulta": 250,
    "Vacuna": 300
}

estados = ("Feliz", "Triste", "Emocionado", "Satisfecho")

Fecha = (1, 1, 2026)

def pantalla_carga():
    print("\nIniciando sistema Petco...")

    for i in range(1, 6):
        print("Cargando", i * 20, "%")
        time.sleep(0.2)

    print("Sistema listo.\n")