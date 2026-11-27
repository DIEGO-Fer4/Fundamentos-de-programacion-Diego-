# ==========================================
# PROYECTO PETCO
# Registro de pacientes y citas
# Diego Fernando Hernández Barrón
# Fundamentos de Programación
# ==========================================

import time           # Importar time para pausas de pantalla de carga
import os             # Importar os para usar carpetas y archivos

os.chdir(os.path.dirname(os.path.abspath(__file__)))   # Guardar los txt en la misma carpeta del proyecto

print("Los archivos se guardaran en:")
print(os.getcwd())

Fecha = ("", "", "")   # Tupla que guarda la fecha como lo dicta el profesor
usuario = ""           # Guarda el nombre del usuario que registra la cita

servicios = {                          # Diccionario para guardar los servicios de PETCO
    "1": ("Ducha", 150),
    "2": ("Corte de unas", 100),
    "3": ("Ducha y corte", 220),
    "4": ("Consulta", 250),
    "5": ("Vacunacion", 350)
}

def validar_nombre(nombre):        # Función donde se acepta solo letra para el nombre

    nombre = nombre.strip()

    nombre_sin_espacios = nombre.replace(" ", "")
    nombre_sin_espacios = nombre_sin_espacios.replace("-", "")

    if nombre == "":
        return False

    if nombre_sin_espacios == "":
        return False

    if nombre_sin_espacios.isalpha():
        return True

    return False

def capturar_nombre(mensaje):              # Función con condición para validar el nombre

    while True:

        nombre = input(mensaje).strip()

        if validar_nombre(nombre):
            return nombre

        else:
            print("Error: escribe un nombre valido.")
            print("Solo se permiten letras, espacios")

def pantalla_carga():     # Función que muestra la pantalla de carga

    print("\n================================")
    print("       BIENVENIDO A PETCO")
    print("================================")
    print("Iniciando sistema...\n")

    for porcentaje in range(0, 101, 20):

        print("Cargando Patitas:", porcentaje, "%")
        time.sleep(0.5)                              # Hace una pausa de 0.5 para la carga de pantalla

    print("\nSistema listo, adelante.")

def capturar_fecha():         # Función que solicita la fecha en el formato

    while True:

        fecha = input(
            "Ingresa la fecha de la cita (DD/MM/AAAA): "
        ).strip()

        datos = fecha.split("/")

        if len(datos) == 3:

            if (
                len(datos[0]) == 2
                and len(datos[1]) == 2
                and len(datos[2]) == 4
            ):

                if (
                    datos[0].isdigit()
                    and datos[1].isdigit()
                    and datos[2].isdigit()
                ):

                    dia = int(datos[0])
                    mes = int(datos[1])
                    anio = int(datos[2])

                    if anio >= 2020 and anio <= 2100:

                        if mes >= 1 and mes <= 12:

                            dias_mes = 31

                            if mes == 4 or mes == 6 or mes == 9 or mes == 11:
                                dias_mes = 30

                            elif mes == 2:

                                if (
                                    anio % 4 == 0
                                    and (
                                        anio % 100 != 0
                                        or anio % 400 == 0
                                    )
                                ):
                                    dias_mes = 29

                                else:
                                    dias_mes = 28

                            if dia >= 1 and dia <= dias_mes:

                                return (dia, mes, anio)

        print("Fecha incorrecta.")
        print("Utiliza el formato DD/MM/AAAA.")
        print("Ejemplo: 27/06/2026")

def fecha_texto():                    # Función que convierte la fecha en tupla

    dia = str(Fecha[0]).zfill(2)      # zfill, agrega cero cuando el dia o mes tien u  sólo número
    mes = str(Fecha[1]).zfill(2)
    anio = str(Fecha[2])

    return dia + "/" + mes + "/" + anio

def preparar_archivos():        # Función que crea los archivos de PETCO

    try:

        archivo = open("pacientes.txt", "a")
        archivo.close()

        archivo = open("citas.txt", "a")
        archivo.close()

        archivo = open("registros.txt", "a")
        archivo.close()

        archivo = open("reporte.txt", "a")
        archivo.close()

        archivo = open("servicios.txt", "w")   # se abren en "w" para escribir una vez mas la lista de servicios

        archivo.write("SERVICIOS DE PETCO\n")
        archivo.write("==================\n")

        for clave in servicios:

            nombre = servicios[clave][0]
            precio = servicios[clave][1]

            archivo.write(
                clave + ". " + nombre
                + " - $" + str(precio) + "\n"
            )

        archivo.close()

        print("\nArchivos TXT creados correctamente.")

    except OSError:

        print("Error al crear los archivos.")
        print("Revisa la carpeta del proyecto.")

def capturar_edad():        # Función que captura la edad del perro de 0 a 20 años maximo

    while True:

        try:

            edad = int(
                input("Ingresa la edad del perro: ")
            )

            if edad >= 0 and edad <= 20:
                return edad

            else:
                print("La edad debe estar entre 0 y 20.")

        except ValueError:

            print("Error: ingresa una edad numerica.")

def capturar_motivo():      # Función que captura algun motivo de la cita

    while True:

        motivo = input(
            "Motivo de consulta: "
        ).strip()

        if motivo != "":
            return motivo

        else:
            print("El motivo no puede estar vacio.")

def seleccionar_servicio():  # función que le muestra los servicios al cliente solo del 1 al 5

    while True:

        print("\n========== SERVICIOS ==========")

        for clave in servicios:

            nombre = servicios[clave][0]
            precio = servicios[clave][1]

            print(
                clave + ") " + nombre
                + " - $" + str(precio)
            )

        opcion = input(
            "Selecciona un servicio: "
            ).strip()

        if opcion in servicios:

            return servicios[opcion]

        else:

            print("Opcion incorrecta.")
            print("Selecciona un servicio del 1 al 5.")

def guardar_paciente(nombre_perro, nombre_dueno, edad):  # Función que guarda datos previamente puestos

    try:

        archivo = open("pacientes.txt", "a")

        archivo.write(
            "Perro: " + nombre_perro
            + " | Dueno: " + nombre_dueno
            + " | Edad: " + str(edad)
            + "\n"
        )

        archivo.close()

    except OSError:

        print("Error al guardar el paciente.")

def guardar_cita(    # Guarda todos los datos de la cita en un archivo de texto
    usuario,
    nombre_perro,
    nombre_dueno,
    edad,
    motivo,
    servicio,
    precio
):

    try:

        archivo = open("citas.txt", "a")

        archivo.write(
            "Usuario que registro la cita: " + usuario
            + " | Fecha: " + fecha_texto()
            + " | Perro: " + nombre_perro
            + " | Dueno: " + nombre_dueno
            + " | Edad: " + str(edad)
            + " | Motivo: " + motivo
            + " | Servicio: " + servicio
            + " | Precio: $" + str(precio)
            + "\n"
        )

        archivo.close()

    except OSError:

        print("Error al guardar la cita.")

def guardar_registro(usuario, nombre_perro, servicio, precio):   # funcion que guarda el registro de la cita en un archivo de texto

    try:

        archivo = open("registros.txt", "a")

        archivo.write(
            "Usuario: " + usuario
            + " | Fecha: " + fecha_texto()
            + " | Paciente: " + nombre_perro
            + " | Servicio: " + servicio
            + " | Total: $" + str(precio)
            + "\n"
        )

        archivo.close()

    except OSError:

        print("Error al guardar el registro.")

def mostrar_comprobante(  # Función que muestra el comprobante de la cita en pantalla y así ve sus datos
    usuario,
    nombre_perro,
    nombre_dueno,
    edad,
    motivo,
    servicio,
    precio
):

    print("\n")
    print("================================")
    print("       COMPROBANTE DE PETCO")
    print("================================")

    print("\nDATOS DE LA CITA")
    print("----------------")

    print("Usuario que registro la cita:", usuario)
    print("Fecha:", fecha_texto())

    print("\nDATOS DEL PACIENTE")
    print("------------------")

    print("Nombre del perro:", nombre_perro)
    print("Nombre del dueño:", nombre_dueno)
    print("Edad:", edad, "anos")

    print("\nINFORMACION DEL SERVICIO")
    print("-----------------------")

    print("Motivo de consulta:", motivo)
    print("Servicio seleccionado:", servicio)
    print("Precio del servicio: $", precio)

    print("\nRESUMEN DEL PAGO")
    print("----------------")

    print("Total a pagar: $", precio)

    print("\nRegistro realizado correctamente.")
    print("================================")

def guardar_reporte(    # Función que guarda el reporte de la cita en un archivo de texto
    usuario,
    nombre_perro,
    nombre_dueno,
    edad,
    motivo,
    servicio,
    precio
):

    try:

        archivo = open("reporte.txt", "a")

        archivo.write("\n")
        archivo.write("COMPROBANTE DE PETCO\n")
        archivo.write("====================\n")

        archivo.write(
            "Usuario: " + usuario + "\n"
        )

        archivo.write(
            "Fecha: " + fecha_texto() + "\n"
        )

        archivo.write(
            "Nombre del perro: " + nombre_perro + "\n"
        )

        archivo.write(
            "Nombre del dueño: " + nombre_dueno + "\n"
        )

        archivo.write(
            "Edad: " + str(edad) + " anos\n"
        )

        archivo.write(
            "Motivo de consulta: " + motivo + "\n"
        )

        archivo.write(
            "Servicio: " + servicio + "\n"
        )

        archivo.write(
            "Precio: $" + str(precio) + "\n"
        )

        archivo.write(
            "Total a pagar: $" + str(precio) + "\n"
        )

        archivo.write(
            "Registro realizado correctamente.\n"
        )

        archivo.write("====================\n")

        archivo.close()

    except OSError:

        print("Error al guardar el comprobante.")

def registrar_paciente():    # Función que registra un paciente y guarda la información en archivos de texto

    print("\n========== REGISTRO DE PACIENTE ==========")

    nombre_perro = capturar_nombre(
        "Nombre del perro: "
    )

    nombre_dueno = capturar_nombre(
        "Nombre del dueño: "
    )

    edad = capturar_edad()

    motivo = capturar_motivo()

    servicio_datos = seleccionar_servicio()

    servicio = servicio_datos[0]
    precio = servicio_datos[1]

    guardar_paciente(
        nombre_perro,
        nombre_dueno,
        edad
    )

    guardar_cita(
        usuario,
        nombre_perro,
        nombre_dueno,
        edad,
        motivo,
        servicio,
        precio
    )

    guardar_registro(
        usuario,
        nombre_perro,
        servicio,
        precio
    )

    guardar_reporte(
        usuario,
        nombre_perro,
        nombre_dueno,
        edad,
        motivo,
        servicio,
        precio
    )

    mostrar_comprobante(
        usuario,
        nombre_perro,
        nombre_dueno,
        edad,
        motivo,
        servicio,
        precio
    )

def consultar_pacientes():     # Función que permite consultar pacientes registrados en el archivo de texto

    print("\n========== CONSULTA DE PACIENTES ==========")

    nombre = capturar_nombre(
        "Nombre del perro que deseas consultar: "
    )

    encontrado = False

    try:

        archivo = open("pacientes.txt", "r")

        for linea in archivo:

            if nombre.lower() in linea.lower():

                print(linea)
                encontrado = True

        archivo.close()

        if encontrado == False:

            print("No se encontro ese paciente.")

    except OSError:

        print("Error al consultar pacientes.")

def agregar_observacion():    # Función que permite agregar observaciones a un paciente registrado en el archivo de texto

    print("\n========== AGREGAR OBSERVACION ==========")

    nombre = capturar_nombre(
        "Nombre del perro: "
    )

    while True:

        observacion = input(
            "Escribe la observacion: "
        ).strip()

        if observacion != "":
            break

        else:
            print("La observacion no puede estar vacia.")

    try:

        archivo = open("citas.txt", "a")

        archivo.write(
            "Usuario: " + usuario
            + " | Observacion para " + nombre
            + ": " + observacion
            + "\n"
        )

        archivo.close()

        print("Observacion guardada correctamente.")

    except OSError:

        print("Error al guardar la observacion.")

def mostrar_archivos():     # Funcion que muestra el contenido de los archivos de texto del sistema de PETCO

    print("\n========== ARCHIVOS DEL SISTEMA ==========")

    archivos = [
        "pacientes.txt",
        "citas.txt",
        "registros.txt",
        "reporte.txt",
        "servicios.txt"
    ]

    for nombre_archivo in archivos:

        print("\nArchivo:", nombre_archivo)
        print("--------------------------------")

        try:

            archivo = open(nombre_archivo, "r")

            contenido = archivo.read()

            if contenido == "":
                print("El archivo esta vacio.")

            else:
                print(contenido)

            archivo.close()

        except OSError:

            print("No se pudo abrir este archivo.")

def confirmar_continuar():

    while True:

        respuesta = input(
            "\nDeseas continuar usando el sistema? (s/n): "
        ).lower().strip()

        if respuesta == "s":

            return True

        elif respuesta == "n":

            return False

        else:

            print("Respuesta incorrecta.")
            print("Escribe s o n.")

def menu_principal():  # Función que muestra el menu principal y permite seleccionar opciones

    continuar = True

    while continuar:

        print("\n")
        print("================================")
        print("        MENU PRINCIPAL")
        print("================================")

        print("Usuario:", usuario)

        print("1. Registrar paciente")
        print("2. Consultar paciente")
        print("3. Agregar observacion")
        print("4. Mostrar archivos")
        print("5. Salir")

        print("================================")

        opcion = input(
            "Selecciona una opcion: "
        ).strip()

        if opcion == "1":

            registrar_paciente()

        elif opcion == "2":

            consultar_pacientes()

        elif opcion == "3":

            agregar_observacion()

        elif opcion == "4":

            mostrar_archivos()

        elif opcion == "5":

            print("\nGracias por utilizar PETCO, a seguir movimiento la colita.")  # Mensaje de despedida al salir del sistema
            print("WOOF!")

            continuar = False

        else:

            print("Opcion incorrecta.")
            print("Selecciona una opcion del 1 al 5.")

        if opcion != "5" and opcion in ["1", "2", "3", "4"]:

            continuar = confirmar_continuar()

    print("\nSistema finalizado, Woof!")

pantalla_carga()    # Se muestra la pantalla de carga

preparar_archivos()

print("\n========== IDENTIFICACION DEL USUARIO ==========")

usuario = capturar_nombre(             # Se solicita el nombre que hara la cita
    "Ingresa tu nombre de usuario para realizar la cita: "
)

print("\nBienvenido/a", usuario)
print("Gracias por utilizar el sistema de PETCO, a seguir moviendo la colita.")

print("\n========== FECHA DE LA CITA ==========")

Fecha = capturar_fecha()      # Se solicita y registra la fecha

print("\nFecha registrada:", fecha_texto())

menu_principal()    # Se muestra el menu principal y se inicia el sistema de registro de pacientes y citas en PETCO