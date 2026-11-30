# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Deylan Tencio
# Fecha entrega: 01/12/2026        Versión: 3.0
# Descripción: Sistema integrado que administra el ciclo completo
#              de una misión de exploración espacial: preparación,
#              autorización, viaje, exploración, regreso y resultados.
# ============================================================

# ------------------------------------------------------------
# Constantes: consumos, reservas y reglas de la misión
# ------------------------------------------------------------
CONSUMO_COMBUSTIBLE_DIA = 8
RESERVA_COMBUSTIBLE = 10
MARGEN_COMBUSTIBLE_MINIMO = 10
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
EMERGENCIA_OXIGENO = 5
CONSUMO_ENERGIA_DIA = 5
ENERGIA_EXPLORACION = 10
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1
PROVISIONES_ADICIONALES = 3

# Niveles de riesgo según el margen de combustible
RIESGO_ALTO = "ALTO"
RIESGO_MEDIO = "MEDIO"
RIESGO_BAJO = "BAJO"

# Estados posibles de la misión
ESTADO_SIN_PREPARAR = "Sin preparar"
ESTADO_PREPARADA = "Preparada"
ESTADO_AUTORIZADA = "Autorizada"
ESTADO_NO_AUTORIZADA = "No autorizada"
ESTADO_EN_DESTINO = "En destino"
ESTADO_FALLIDA = "Fallida"
ESTADO_REGRESO_POSIBLE = "Regreso posible"
ESTADO_VARADA = "Tripulación varada"

# Tipos de incidente que pueden ocurrir durante el viaje
INCIDENTE_NINGUNO = 1
INCIDENTE_FUGA_COMBUSTIBLE = 2
INCIDENTE_FUGA_OXIGENO = 3
INCIDENTE_FALLA_ENERGIA = 4
INCIDENTE_PERDIDA_PROVISIONES = 5

# Opciones de salida de los menús
OPCION_FINALIZAR = 11
OPCION_VOLVER = 4

# ------------------------------------------------------------
# Estructuras de datos fijas (no se modifican durante la ejecución)
# ------------------------------------------------------------
# Tupla: los nombres de los destinos son información fija
DESTINOS = ("Luna", "Marte", "Europa")

# Tupla de diccionarios: cada posición coincide con DESTINOS
# y guarda la información de ese destino con claves descriptivas
INFO_DESTINOS = (
    {"nombre": "Luna", "diasIda": 3, "diasRegreso": 3, "valorCientifico": 30},
    {"nombre": "Marte", "diasIda": 5, "diasRegreso": 5, "valorCientifico": 60},
    {"nombre": "Europa", "diasIda": 7, "diasRegreso": 7, "valorCientifico": 90},
)

# Tupla de diccionarios: actividades de exploración y sus consumos
ACTIVIDADES = (
    {"nombre": "Analizar terreno", "energia": 8, "provisiones": 0, "puntos": 10},
    {"nombre": "Recolectar muestra", "energia": 12, "provisiones": 2, "puntos": 20},
    {"nombre": "Realizar observación", "energia": 5, "provisiones": 0, "puntos": 8},
)
OPCION_FINALIZAR_EXPLORACION = 4
INDICE_RECOLECTAR_MUESTRA = 1
ENERGIA_MINIMA_ACTIVIDAD = 5   # energía de la actividad más barata

# ------------------------------------------------------------
# Funciones de entrada y validación
# ------------------------------------------------------------
def leerEnteroPositivo(mensaje, minimo):
    """
    Propósito: lee un número entero desde el teclado y lo repite
               hasta que sea válido y mayor o igual que el mínimo.
    Parámetros: mensaje (str): texto que se muestra al usuario.
                minimo (int): menor valor aceptado.
    Retorna: numero (int): valor válido ingresado por el usuario.
    """
    numero = minimo - 1
    valido = False  # bandera: se mantiene en el ciclo hasta leer un dato válido

    while not valido:
        texto = input(mensaje).strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo:
                valido = True
            else:
                print(f"El valor debe ser mayor o igual que {minimo}.")
        else:
            print("Dato no válido. Ingrese un número entero.")

    return numero


# ------------------------------------------------------------
# Funciones de destinos: consulta, búsqueda y selección
# ------------------------------------------------------------
def mostrarDestinos():
    """
    Propósito: muestra todos los destinos registrados con su información.
    Parámetros: ninguno.
    Retorna: None.
    """
    print("\n--- Destinos disponibles ---")
    for indice in range(len(INFO_DESTINOS)):
        destino = INFO_DESTINOS[indice]
        print(f"{indice + 1}. {destino['nombre']} | Ida: {destino['diasIda']} días | "
              f"Regreso: {destino['diasRegreso']} días | "
              f"Valor científico: {destino['valorCientifico']} puntos")


def buscarDestino(nombreBuscado):
    """
    Propósito: busca un destino por nombre con búsqueda secuencial
               (sin usar in ni index), sin distinguir mayúsculas.
    Parámetros: nombreBuscado (str): nombre que escribió el usuario.
    Retorna: posicion (int): índice del destino en DESTINOS o -1 si no existe.
    """
    posicion = -1
    indice = 0
    nombreNormalizado = nombreBuscado.strip().lower()

    # Recorre la tupla hasta encontrarlo o llegar al final
    while indice < len(DESTINOS) and posicion == -1:
        if DESTINOS[indice].lower() == nombreNormalizado:
            posicion = indice
        indice = indice + 1

    return posicion


def consultarDestinos():
    """
    Propósito: muestra los destinos y permite buscar uno por nombre.
    Parámetros: ninguno.
    Retorna: None.
    """
    mostrarDestinos()
    nombreBuscado = input("\nIngrese el nombre del destino a buscar: ")
    posicion = buscarDestino(nombreBuscado)

    if posicion == -1:
        print(f"El destino '{nombreBuscado.strip()}' no se encuentra registrado.")
    else:
        destino = INFO_DESTINOS[posicion]
        print(f"Destino encontrado: {destino['nombre']}")
        print(f"Viaje de ida: {destino['diasIda']} días")
        print(f"Viaje de regreso: {destino['diasRegreso']} días")
        print(f"Valor científico: {destino['valorCientifico']} puntos")


def seleccionarDestino():
    """
    Propósito: muestra los destinos y pide al usuario elegir uno válido.
    Parámetros: ninguno.
    Retorna: indiceDestino (int): posición del destino elegido en INFO_DESTINOS.
    """
    mostrarDestinos()
    opcion = 0
    # Se repite mientras la opción esté fuera del rango de destinos
    while opcion < 1 or opcion > len(DESTINOS):
        opcion = leerEnteroPositivo("Seleccione el destino: ", 1)
        if opcion > len(DESTINOS):
            print("Opción de destino no válida.")

    indiceDestino = opcion - 1
    return indiceDestino

# ------------------------------------------------------------
# Funciones de preparación y autorización (Avance 1 y Ej. 5)
# ------------------------------------------------------------
def calcularRecursosRequeridos(diasViaje, tripulantes):
    """
    Propósito: calcula los recursos que necesita la misión.
    Parámetros: diasViaje (int): días del viaje de ida.
                tripulantes (int): cantidad de tripulantes.
    Retorna: requeridos (dict): combustibleIda, combustibleRegreso,
             combustibleTotal, oxigeno, energia y provisiones requeridos.
    """
    combustibleIda = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    combustibleRegreso = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    requeridos = {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleRegreso,
        "combustibleTotal": combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE,
        "oxigeno": diasViaje * tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA + EMERGENCIA_OXIGENO,
        "energia": diasViaje * CONSUMO_ENERGIA_DIA + ENERGIA_EXPLORACION,
        "provisiones": diasViaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
                       + PROVISIONES_ADICIONALES,
    }
    return requeridos


def prepararMision():
    """
    Propósito: solicita los datos de una nueva misión y crea su estado.
    Parámetros: ninguno.
    Retorna: mision (dict): estado inicial completo de la misión.
    """
    print("\n--- Preparar nueva misión ---")
    nombre = input("Nombre de la misión: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacío.")
        nombre = input("Nombre de la misión: ").strip()

    tripulantes = leerEnteroPositivo("Cantidad de tripulantes: ", 1)
    indiceDestino = seleccionarDestino()
    destino = INFO_DESTINOS[indiceDestino]
    combustible = leerEnteroPositivo("Combustible disponible: ", 0)
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ", 0)
    energia = leerEnteroPositivo("Energía disponible: ", 0)
    provisiones = leerEnteroPositivo("Provisiones disponibles: ", 0)

    requeridos = calcularRecursosRequeridos(destino["diasIda"], tripulantes)

    # Diccionario con todo el estado; el combustible de regreso se guarda explícito
    mision = {
        "nombre": nombre,
        "tripulantes": tripulantes,
        "destino": destino["nombre"],
        "diasViaje": destino["diasIda"],
        "combustible": combustible,
        "combustibleIda": requeridos["combustibleIda"],
        "combustibleRegreso": requeridos["combustibleRegreso"],
        "oxigeno": oxigeno,
        "energia": energia,
        "provisiones": provisiones,
        "diasTranscurridos": 0,
        "puntos": 0,
        "muestras": 0,
        "actividades": 0,
        "exploracionRealizada": False,
        "estado": ESTADO_PREPARADA,
        "diasSupervivencia": 0,
        "recursoCritico": "",
    }
    return mision

