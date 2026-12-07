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

def verificarCombustible(combustible, combustibleIda, combustibleRegreso):
    """
    Propósito: verifica si el combustible cubre ida, regreso y reserva,
               y advierte cuando el margen adicional es bajo.
    Parámetros: combustible (int): combustible disponible.
                combustibleIda (int): combustible para llegar.
                combustibleRegreso (int): combustible para regresar.
    Retorna: tupla (suficiente: bool, combustibleAdicional: int).
    """
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    combustibleAdicional = combustible - combustibleTotal
    suficiente = combustible >= combustibleTotal

    print(f"Combustible disponible: {combustible} unidades")
    print(f"Combustible para llegar: {combustibleIda} unidades")
    print(f"Combustible para regresar: {combustibleRegreso} unidades")
    print(f"Reserva de combustible: {RESERVA_COMBUSTIBLE} unidades")
    print(f"Combustible total requerido: {combustibleTotal} unidades")
    print(f"Combustible adicional: {combustibleAdicional} unidades")

    if suficiente:
        if combustibleAdicional < MARGEN_COMBUSTIBLE_MINIMO:
            print("Advertencia: el margen adicional de combustible es bajo.")
    elif combustible >= combustibleIda:
        # Caso clave: alcanza para llegar pero no para volver
        print("El combustible solo alcanza para llegar al destino, no para regresar.")
    else:
        print("El combustible no alcanza ni siquiera para llegar al destino.")

    return suficiente, combustibleAdicional


def verificarRecursosTripulacion(oxigeno, oxigenoRequerido, provisiones, provisionesRequeridas):
    """
    Propósito: verifica si hay oxígeno y provisiones para la tripulación.
    Parámetros: oxigeno (int), oxigenoRequerido (int),
                provisiones (int), provisionesRequeridas (int).
    Retorna: abastecida (bool): True si ambos recursos alcanzan.
    """
    abastecida = oxigeno >= oxigenoRequerido and provisiones >= provisionesRequeridas

    if abastecida:
        print("La nave posee recursos suficientes para la tripulación.")
    else:
        print("La nave no posee recursos suficientes para la tripulación.")

    return abastecida


def determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida):
    """
    Propósito: clasifica el riesgo de la misión según el margen de combustible
               y el soporte de la tripulación.
    Parámetros: combustibleAdicional (int): combustible sobrante tras cubrir la misión.
                tripulacionAbastecida (bool): resultado de verificarRecursosTripulacion.
    Retorna: nivelRiesgo (str): "ALTO", "MEDIO" o "BAJO".
    """
    if combustibleAdicional < 0 or not tripulacionAbastecida:
        nivelRiesgo = RIESGO_ALTO
    elif combustibleAdicional < MARGEN_COMBUSTIBLE_MINIMO:
        nivelRiesgo = RIESGO_MEDIO
    else:
        nivelRiesgo = RIESGO_BAJO

    return nivelRiesgo


def autorizarLanzamiento(mision, bitacora):
    """
    Propósito: evalúa todas las condiciones de lanzamiento, actualiza el
               estado de la misión y registra el resultado en la bitácora.
    Parámetros: mision (dict): estado de la misión.
                bitacora (list): eventos de la misión.
    Retorna: autorizado (bool): True si el lanzamiento fue autorizado.
    """
    requeridos = calcularRecursosRequeridos(mision["diasViaje"], mision["tripulantes"])

    print(f"\n--- Evaluación de lanzamiento: {mision['nombre']} ---")
    print(f"Destino: {mision['destino']} | Tripulantes: {mision['tripulantes']} | "
          f"Duración del viaje de ida: {mision['diasViaje']} días")
    print(f"Oxígeno requerido: {requeridos['oxigeno']} | disponible: {mision['oxigeno']}")
    print(f"Energía requerida: {requeridos['energia']} | disponible: {mision['energia']}")
    print(f"Provisiones requeridas: {requeridos['provisiones']} | "
          f"disponibles: {mision['provisiones']}")

    combustibleSuficiente, combustibleAdicional = verificarCombustible(
        mision["combustible"], requeridos["combustibleIda"], requeridos["combustibleRegreso"])
    tripulacionAbastecida = verificarRecursosTripulacion(
        mision["oxigeno"], requeridos["oxigeno"],
        mision["provisiones"], requeridos["provisiones"])
    energiaSuficiente = mision["energia"] >= requeridos["energia"]
    if not energiaSuficiente:
        print("La energía disponible no es suficiente.")

    nivelRiesgo = determinarNivelRiesgo(combustibleAdicional, tripulacionAbastecida)
    print(f"Nivel de riesgo: {nivelRiesgo}")

    # Se autoriza solo si se cumplen las tres verificaciones
    autorizado = combustibleSuficiente and tripulacionAbastecida and energiaSuficiente
    if autorizado:
        mision["estado"] = ESTADO_AUTORIZADA
        print("Lanzamiento autorizado.")
        bitacora.append(f"Lanzamiento autorizado. Riesgo {nivelRiesgo}.")
    else:
        mision["estado"] = ESTADO_NO_AUTORIZADA
        print("Lanzamiento no autorizado. La misión debe ser revisada.")
        bitacora.append("Lanzamiento no autorizado.")

    return autorizado

def seleccionarIncidente(diasViaje):
    """
    Propósito: permite indicar si ocurre una situación durante el viaje,
               en qué día y cuántas unidades se pierden.
    Parámetros: diasViaje (int): días del viaje de ida.
    Retorna: incidente (dict): tipo, dia y cantidad del incidente.
    """
    print("\n¿Ocurre alguna situación durante el viaje?")
    print("1. Ninguna")
    print("2. Fuga de combustible")
    print("3. Fuga de oxígeno")
    print("4. Falla de energía")
    print("5. Pérdida de provisiones")
    tipo = 0
    while tipo < INCIDENTE_NINGUNO or tipo > INCIDENTE_PERDIDA_PROVISIONES:
        tipo = leerEnteroPositivo("Seleccione una opción: ", 1)
        if tipo > INCIDENTE_PERDIDA_PROVISIONES:
            print("Opción no válida.")

    incidente = {"tipo": tipo, "dia": 0, "cantidad": 0}
    if tipo != INCIDENTE_NINGUNO:
        dia = 0
        while dia < 1 or dia > diasViaje:
            dia = leerEnteroPositivo(f"Día en que ocurre (1 a {diasViaje}): ", 1)
            if dia > diasViaje:
                print("Día fuera del rango del viaje.")
        incidente["dia"] = dia
        incidente["cantidad"] = leerEnteroPositivo("Unidades perdidas: ", 1)

    return incidente


def simularViaje(mision, bitacora):
    """
    Propósito: simula el viaje día por día, verificando los recursos antes
               de consumirlos y vigilando el combustible de regreso.
    Parámetros: mision (dict): estado de la misión (se actualiza).
                bitacora (list): eventos de la misión.
    Retorna: llego (bool): True si la nave alcanzó el destino.
    """
    incidente = seleccionarIncidente(mision["diasViaje"])
    consumoOxigeno = mision["tripulantes"] * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisiones = mision["tripulantes"] * CONSUMO_PROVISIONES_TRIPULANTE_DIA

    diaActual = 0            # contador de días completados
    puedeContinuar = True    # bandera: falsa si falta algún recurso
    regresoAdvertido = False # evita repetir la advertencia de combustible

    print(f"\n--- Viaje hacia {mision['destino']} ---")
    while diaActual < mision["diasViaje"] and puedeContinuar:
        diaSiguiente = diaActual + 1

        # Situación durante el recorrido (si ocurre este día)
        if incidente["tipo"] != INCIDENTE_NINGUNO and incidente["dia"] == diaSiguiente:
            if incidente["tipo"] == INCIDENTE_FUGA_COMBUSTIBLE:
                recurso = "combustible"
                nombreRecurso = "combustible"
            elif incidente["tipo"] == INCIDENTE_FUGA_OXIGENO:
                recurso = "oxigeno"
                nombreRecurso = "oxígeno"
            elif incidente["tipo"] == INCIDENTE_FALLA_ENERGIA:
                recurso = "energia"
                nombreRecurso = "energía"
            else:
                recurso = "provisiones"
                nombreRecurso = "provisiones"
            perdida = incidente["cantidad"]
            if perdida > mision[recurso]:
                perdida = mision[recurso]   # no se permiten recursos negativos
            mision[recurso] = mision[recurso] - perdida
            print(f"¡Incidente en el día {diaSiguiente}! Se perdieron {perdida} unidades de {nombreRecurso}.")
            bitacora.append(f"Incidente día {diaSiguiente}: pérdida de {perdida} de {nombreRecurso}.")

        # Verificación previa: el día se realiza solo si alcanzan los cuatro recursos
        if (mision["combustible"] >= CONSUMO_COMBUSTIBLE_DIA
                and mision["oxigeno"] >= consumoOxigeno
                and mision["energia"] >= CONSUMO_ENERGIA_DIA
                and mision["provisiones"] >= consumoProvisiones):
            mision["combustible"] = mision["combustible"] - CONSUMO_COMBUSTIBLE_DIA
            mision["oxigeno"] = mision["oxigeno"] - consumoOxigeno
            mision["energia"] = mision["energia"] - CONSUMO_ENERGIA_DIA
            mision["provisiones"] = mision["provisiones"] - consumoProvisiones
            diaActual = diaSiguiente
            mision["diasTranscurridos"] = diaActual
            print(f"Día {diaActual} | Combustible: {mision['combustible']} | "
                  f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
                  f"Provisiones: {mision['provisiones']}")
            bitacora.append(f"Día {diaActual} completado.")

            # Protección del combustible de regreso: lo que falta de ida + el regreso
            combustibleNecesario = ((mision["diasViaje"] - diaActual) * CONSUMO_COMBUSTIBLE_DIA
                                    + mision["combustibleRegreso"])
            if mision["combustible"] < combustibleNecesario and not regresoAdvertido:
                print("Advertencia: el combustible de regreso está comprometido.")
                bitacora.append("Advertencia: combustible de regreso comprometido.")
                regresoAdvertido = True
        else:
            puedeContinuar = False
            print(f"Viaje interrumpido en el día {diaSiguiente}.")
            if mision["combustible"] < CONSUMO_COMBUSTIBLE_DIA:
                print("Recurso insuficiente: combustible")
            if mision["oxigeno"] < consumoOxigeno:
                print("Recurso insuficiente: oxígeno")
            if mision["energia"] < CONSUMO_ENERGIA_DIA:
                print("Recurso insuficiente: energía")
            if mision["provisiones"] < consumoProvisiones:
                print("Recurso insuficiente: provisiones")
            print(f"Días completados: {diaActual}")

    llego = puedeContinuar
    if llego:
        mision["estado"] = ESTADO_EN_DESTINO
        print(f"La nave llegó al destino en {diaActual} días.")
        bitacora.append(f"{mision['destino']} alcanzado.")
    else:
        mision["estado"] = ESTADO_FALLIDA
        bitacora.append(f"Viaje interrumpido en el día {diaActual + 1}. Misión fallida.")

    return llego

# Funciones de exploración (Ejercicio 7)
# ------------------------------------------------------------
def realizarActividad(mision, actividad, puntuaciones, bitacora):
    """
    Propósito: ejecuta una actividad si hay energía y provisiones suficientes.
    Parámetros: mision (dict): estado de la misión.
                actividad (dict): datos de la actividad elegida.
                puntuaciones (list): puntuaciones obtenidas.
                bitacora (list): eventos de la misión.
    Retorna: realizada (bool): True si la actividad se pudo realizar.
    """
    realizada = (mision["energia"] >= actividad["energia"]
                 and mision["provisiones"] >= actividad["provisiones"])

    if realizada:
        mision["energia"] = mision["energia"] - actividad["energia"]
        mision["provisiones"] = mision["provisiones"] - actividad["provisiones"]
        mision["actividades"] = mision["actividades"] + 1        # contador
        mision["puntos"] = mision["puntos"] + actividad["puntos"]  # acumulador
        puntuaciones.append(actividad["puntos"])
        print(f"Actividad realizada: {actividad['nombre']}. Puntos obtenidos: {actividad['puntos']}")
        bitacora.append(f"{actividad['nombre']} realizada (+{actividad['puntos']} puntos).")
    else:
        print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")

    return realizada


def ejecutarExploracion(mision, puntuaciones, bitacora):
    """
    Propósito: presenta el menú de actividades mientras se cumplan las tres
               condiciones de permanencia.
    Parámetros: mision (dict): estado de la misión.
                puntuaciones (list): puntuaciones obtenidas.
                bitacora (list): eventos de la misión.
    Retorna: actividadesSesion (int): actividades realizadas en esta exploración.
    """
    actividadesSesion = 0         # contador de actividades de esta exploración
    finalizar = False             # condición 1: el usuario no ha finalizado
    recursosSuficientes = True    # condición 2: la última actividad se pudo hacer

    print(f"\n--- Exploración en {mision['destino']} ---")
    # Condición 3: queda energía para al menos la actividad más barata
    while (not finalizar and recursosSuficientes
           and mision["energia"] >= ENERGIA_MINIMA_ACTIVIDAD):
        print(f"\nEnergía: {mision['energia']} | Provisiones: {mision['provisiones']}")
        for indice in range(len(ACTIVIDADES)):
            actividad = ACTIVIDADES[indice]
            print(f"{indice + 1}. {actividad['nombre']} (energía {actividad['energia']}, "
                  f"provisiones {actividad['provisiones']}, puntos {actividad['puntos']})")
        print(f"{OPCION_FINALIZAR_EXPLORACION}. Finalizar exploración")
        opcion = leerEnteroPositivo("Seleccione una actividad: ", 0)

        match opcion:
            case 1 | 2 | 3:
                indiceActividad = opcion - 1
                recursosSuficientes = realizarActividad(
                    mision, ACTIVIDADES[indiceActividad], puntuaciones, bitacora)
                if recursosSuficientes:
                    actividadesSesion = actividadesSesion + 1
                    if indiceActividad == INDICE_RECOLECTAR_MUESTRA:
                        mision["muestras"] = mision["muestras"] + 1
                        bitacora.append("Muestra recolectada.")
            case 4:
                finalizar = True
            case _:
                print("Opción no válida.")

    if not finalizar and recursosSuficientes:
        print("No queda energía para ninguna actividad. La exploración finaliza.")

    mision["exploracionRealizada"] = True
    bitacora.append("Exploración finalizada.")
    print("\n--- Resumen de la exploración ---")
    print(f"Actividades realizadas: {mision['actividades']}")
    print(f"Muestras recolectadas: {mision['muestras']}")
    print(f"Puntos científicos: {mision['puntos']}")
    print(f"Energía restante: {mision['energia']} unidades")
    print(f"Provisiones restantes: {mision['provisiones']} unidades")

    return actividadesSesion

def verificarCombustibleRegreso(combustible, combustibleRegreso):
    """
    Propósito: determina si el combustible alcanza para regresar.
    Parámetros: combustible (int): combustible disponible.
                combustibleRegreso (int): combustible requerido para regresar.
    Retorna: tupla (regresoPosible: bool, combustibleDespues: int).
    """
    regresoPosible = combustible >= combustibleRegreso
    combustibleDespues = combustible - combustibleRegreso
    return regresoPosible, combustibleDespues


def calcularDiasSupervivencia(tripulantes, oxigeno, provisiones, energia):
    """
    Propósito: estima los días completos que sobrevive una tripulación varada.
    Parámetros: tripulantes (int), oxigeno (int), provisiones (int), energia (int).
    Retorna: tupla (diasSupervivencia: int, recursoCritico: str).
    """
    consumoOxigeno = tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisiones = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
    diasOxigeno = oxigeno // consumoOxigeno
    diasProvisiones = provisiones // consumoProvisiones
    diasEnergia = energia // CONSUMO_ENERGIA_DIA

    # Menor valor sin usar min()
    diasSupervivencia = diasOxigeno
    if diasProvisiones < diasSupervivencia:
        diasSupervivencia = diasProvisiones
    if diasEnergia < diasSupervivencia:
        diasSupervivencia = diasEnergia

    # Recurso(s) crítico(s): todos los que empatan con el menor
    recursoCritico = ""
    if diasOxigeno == diasSupervivencia:
        recursoCritico = "oxígeno"
    if diasProvisiones == diasSupervivencia:
        if recursoCritico == "":
            recursoCritico = "provisiones"
        else:
            recursoCritico = recursoCritico + ", provisiones"
    if diasEnergia == diasSupervivencia:
        if recursoCritico == "":
            recursoCritico = "energía"
        else:
            recursoCritico = recursoCritico + ", energía"

    return diasSupervivencia, recursoCritico


def evaluarRegreso(mision, bitacora):
    """
    Propósito: muestra si el regreso es posible; si no, declara la
               tripulación varada y calcula su supervivencia.
    Parámetros: mision (dict): estado de la misión (se actualiza).
                bitacora (list): eventos de la misión.
    Retorna: regresoPosible (bool).
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])

    print("\n--- Verificación del regreso ---")
    if regresoPosible:
        mision["estado"] = ESTADO_REGRESO_POSIBLE
        print("Estado de regreso: REGRESO POSIBLE")
        print(f"Combustible disponible: {mision['combustible']} unidades")
        print(f"Combustible requerido para regresar: {mision['combustibleRegreso']} unidades")
        print(f"Combustible después del regreso: {combustibleDespues} unidades")
        bitacora.append("Combustible de regreso verificado.")
    else:
        mision["estado"] = ESTADO_VARADA
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"])
        mision["diasSupervivencia"] = diasSupervivencia
        mision["recursoCritico"] = recursoCritico
        print("Estado de regreso: REGRESO NO POSIBLE")
        print("La tripulación ha quedado varada.")
        print(f"Combustible disponible: {mision['combustible']} | "
              f"requerido: {mision['combustibleRegreso']}")
        print(f"Días estimados de supervivencia: {diasSupervivencia}")
        if recursoCritico.count(",") > 0:
            print(f"Existen varios recursos críticos: {recursoCritico}")
        else:
            print(f"Recurso crítico: {recursoCritico}")
        bitacora.append("Combustible de regreso insuficiente.")
        bitacora.append("Tripulación varada.")
        bitacora.append(f"Supervivencia estimada: {diasSupervivencia} días.")

    return regresoPosible

# Funciones de resultados científicos (estadísticas y ordenamiento)
# ------------------------------------------------------------
def calcularEstadisticas(puntuaciones):
    """
    Propósito: calcula cantidad, total, promedio, mayor y menor puntuación
               con recorridos propios (sin sum, min ni max).
    Parámetros: puntuaciones (list): puntuaciones obtenidas.
    Retorna: estadisticas (dict): cantidad, total, promedio, mayor y menor.
    """
    cantidad = len(puntuaciones)
    total = 0      # acumulador
    mayor = 0
    menor = 0
    promedio = 0.0

    if cantidad > 0:
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
        for indice in range(cantidad):
            puntaje = puntuaciones[indice]
            total = total + puntaje
            if puntaje > mayor:
                mayor = puntaje
            if puntaje < menor:
                menor = puntaje
        promedio = total / cantidad

    estadisticas = {"cantidad": cantidad, "total": total, "promedio": promedio,
                    "mayor": mayor, "menor": menor}
    return estadisticas


def ordenarPuntuaciones(puntuaciones, ascendente):
    """
    Propósito: ordena una copia de las puntuaciones con el método de burbuja.
    Parámetros: puntuaciones (list): puntuaciones originales (no se modifican).
                ascendente (bool): True de menor a mayor, False de mayor a menor.
    Retorna: ordenadas (list): nueva lista ordenada.
    """
    ordenadas = []
    for indice in range(len(puntuaciones)):
        ordenadas.append(puntuaciones[indice])

    cantidad = len(ordenadas)
    for pasada in range(cantidad - 1):
        for indice in range(cantidad - 1 - pasada):
            if ascendente:
                debeIntercambiar = ordenadas[indice] > ordenadas[indice + 1]
            else:
                debeIntercambiar = ordenadas[indice] < ordenadas[indice + 1]
            if debeIntercambiar:
                temporal = ordenadas[indice]
                ordenadas[indice] = ordenadas[indice + 1]
                ordenadas[indice + 1] = temporal

    return ordenadas


def mostrarResultadosCientificos(puntuaciones):
    """
    Propósito: submenú para ver estadísticas y ordenar las puntuaciones.
    Parámetros: puntuaciones (list): puntuaciones obtenidas.
    Retorna: None.
    """
    opcion = 0
    while opcion != OPCION_VOLVER:
        print("\n--- Resultados científicos ---")
        print("1. Ver puntuaciones y estadísticas")
        print("2. Ordenar de menor a mayor")
        print("3. Ordenar de mayor a menor")
        print("4. Volver al menú principal")
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)

        match opcion:
            case 1:
                estadisticas = calcularEstadisticas(puntuaciones)
                if estadisticas["cantidad"] == 0:
                    print("No se han realizado actividades científicas.")
                else:
                    print(f"Puntuaciones: {puntuaciones}")
                    print(f"Cantidad de actividades: {estadisticas['cantidad']}")
                    print(f"Total de puntos: {estadisticas['total']}")
                    print(f"Promedio por actividad: {estadisticas['promedio']:.2f}")
                    print(f"Mayor puntuación: {estadisticas['mayor']}")
                    print(f"Menor puntuación: {estadisticas['menor']}")
            case 2:
                print(f"Menor a mayor: {ordenarPuntuaciones(puntuaciones, True)}")
            case 3:
                print(f"Mayor a menor: {ordenarPuntuaciones(puntuaciones, False)}")
            case 4:
                print("Volviendo al menú principal.")
            case _:
                print("Opción no válida.")

def haLlegadoAlDestino(mision):
    """
    Propósito: indica si la nave ya alcanzó el destino según su estado.
    Parámetros: mision (dict): estado de la misión.
    Retorna: llego (bool).
    """
    estado = mision["estado"]
    llego = (estado == ESTADO_EN_DESTINO or estado == ESTADO_REGRESO_POSIBLE
             or estado == ESTADO_VARADA)
    return llego

# ------------------------------------------------------------
# Funciones de consulta: estado, bitácora y resumen final
# ------------------------------------------------------------
def mostrarEstadoMision(mision):
    """
    Propósito: muestra el estado actual de la misión.
    Parámetros: mision (dict): estado de la misión.
    Retorna: None.
    """
    print("\n--- Estado de la misión ---")
    print(f"Misión: {mision['nombre']} | Destino: {mision['destino']} | "
          f"Tripulantes: {mision['tripulantes']}")
    print(f"Estado actual: {mision['estado']}")
    print(f"Días transcurridos: {mision['diasTranscurridos']} de {mision['diasViaje']}")
    print(f"Combustible: {mision['combustible']} | Requerido para llegar: "
          f"{mision['combustibleIda']} | Requerido para regresar: {mision['combustibleRegreso']}")
    print(f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
          f"Provisiones: {mision['provisiones']}")
    print(f"Puntos científicos: {mision['puntos']} | Muestras: {mision['muestras']}")
    if mision["estado"] == ESTADO_VARADA:
        print(f"Días estimados de supervivencia: {mision['diasSupervivencia']}")


def mostrarBitacora(bitacora):
    """
    Propósito: muestra los eventos de la bitácora numerados en orden.
    Parámetros: bitacora (list): eventos de la misión.
    Retorna: None.
    """
    print("\n--- Bitácora de la misión ---")
    if len(bitacora) == 0:
        print("La bitácora está vacía.")
    for indice in range(len(bitacora)):
        print(f"{indice + 1}. {bitacora[indice]}")

def determinarEstadoFinal(mision):
    """
    Propósito: determina el estado final de la misión.
    Parámetros: mision (dict): estado de la misión.
    Retorna: estadoFinal (str).
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])

    if not haLlegadoAlDestino(mision):
        estadoFinal = "Misión fallida"
    elif mision["actividades"] > 0 and regresoPosible:
        estadoFinal = "Misión exitosa"
    elif mision["actividades"] > 0:
        estadoFinal = "Misión parcialmente exitosa"
    else:
        estadoFinal = "Misión sin exploración"

    return estadoFinal


def mostrarResumenFinal(mision):
    """
    Propósito: muestra el resumen final con misión, recursos,
               exploración, regreso y estado final.
    Parámetros: mision (dict): estado de la misión.
    Retorna: None.
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])

    print("\n========== RESUMEN FINAL DE LA MISIÓN ==========")
    print("[Misión]")
    print(f"Nombre: {mision['nombre']} | Destino: {mision['destino']} | "
          f"Tripulantes: {mision['tripulantes']}")
    print(f"Duración prevista: {mision['diasViaje']} días | "
          f"Días completados: {mision['diasTranscurridos']}")
    print("[Recursos]")
    print(f"Combustible restante: {mision['combustible']} | Requerido para regresar: "
          f"{mision['combustibleRegreso']} | Diferencia: {combustibleDespues}")
    print(f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
          f"Provisiones: {mision['provisiones']}")
    print("[Exploración]")
    print(f"Actividades: {mision['actividades']} | Muestras: {mision['muestras']} | "
          f"Puntos científicos: {mision['puntos']}")
    print("[Regreso]")
    if not haLlegadoAlDestino(mision):
        print("La nave no alcanzó el destino.")
    elif regresoPosible:
        print(f"Combustible requerido: {mision['combustibleRegreso']} | Disponible: "
              f"{mision['combustible']} | Después del regreso: {combustibleDespues}")
    else:
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"])
        print("La tripulación está varada.")
        print(f"Días estimados de supervivencia: {diasSupervivencia} | "
              f"Recurso limitante: {recursoCritico}")
    print(f"ESTADO FINAL: {determinarEstadoFinal(mision)}")

# ------------------------------------------------------------
# Programa principal: menú y coordinación del sistema
# ------------------------------------------------------------
def main():
    """
    Propósito: coordina el sistema mediante el menú principal y controla
               el orden de las operaciones con el estado de la misión.
    Parámetros: ninguno.
    Retorna: None.
    """
    mision = {"estado": ESTADO_SIN_PREPARAR}
    bitacora = []
    puntuaciones = []
    opcion = 0

    print("=== MISIÓN ÓRBITA - Simulador de exploración espacial ===")
    while opcion != OPCION_FINALIZAR:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Preparar nueva misión")
        print("2. Consultar estado de la misión")
        print("3. Evaluar condiciones de lanzamiento")
        print("4. Iniciar viaje")
        print("5. Realizar exploración")
        print("6. Verificar condiciones para el regreso")
        print("7. Consultar bitácora")
        print("8. Consultar resultados científicos")
        print("9. Consultar y buscar destinos")
        print("10. Resumen final de la misión")
        print("11. Finalizar programa")
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)
        hayMision = mision["estado"] != ESTADO_SIN_PREPARAR

        match opcion:
            case 1:
                mision = prepararMision()
                bitacora = []
                puntuaciones = []
                bitacora.append(f"Misión creada: {mision['nombre']} hacia {mision['destino']}.")
                print("Misión preparada correctamente.")
            case 2:
                if hayMision:
                    mostrarEstadoMision(mision)
                else:
                    print("No hay una misión preparada.")
            case 3:
                if not hayMision:
                    print("Primero debe preparar una misión.")
                elif (mision["estado"] == ESTADO_PREPARADA
                      or mision["estado"] == ESTADO_NO_AUTORIZADA
                      or mision["estado"] == ESTADO_AUTORIZADA):
                    autorizarLanzamiento(mision, bitacora)
                else:
                    print("La misión ya fue lanzada.")
            case 4:
                if not hayMision:
                    print("No se puede viajar: primero debe preparar una misión.")
                elif mision["estado"] == ESTADO_AUTORIZADA:
                    simularViaje(mision, bitacora)
                elif (mision["estado"] == ESTADO_PREPARADA
                      or mision["estado"] == ESTADO_NO_AUTORIZADA):
                    print("No se puede viajar: el lanzamiento no ha sido autorizado.")
                else:
                    print("La misión ya realizó su viaje. No se puede iniciar nuevamente.")
            case 5:
                if not hayMision or not haLlegadoAlDestino(mision):
                    print("No se puede explorar: la nave todavía no ha alcanzado el destino.")
                elif mision["exploracionRealizada"]:
                    print("La exploración de este destino ya fue realizada.")
                else:
                    ejecutarExploracion(mision, puntuaciones, bitacora)
                    # Regla: al terminar la exploración se verifica de nuevo el regreso
                    evaluarRegreso(mision, bitacora)
            case 6:
                if hayMision and haLlegadoAlDestino(mision):
                    evaluarRegreso(mision, bitacora)
                else:
                    print("El regreso solo se verifica cuando la nave está en el destino.")
            case 7:
                mostrarBitacora(bitacora)
            case 8:
                mostrarResultadosCientificos(puntuaciones)
            case 9:
                consultarDestinos()
            case 10:
                if not hayMision:
                    print("No hay una misión preparada.")
                elif haLlegadoAlDestino(mision) or mision["estado"] == ESTADO_FALLIDA:
                    mostrarResumenFinal(mision)
                else:
                    print("La misión todavía no ha viajado; no existe un resultado final.")
            case 11:
                print("Programa finalizado. ¡Hasta la próxima misión!")
            case _:
                print("Opción no válida. Intente de nuevo.")


# Único punto de ejecución del sistema
main()

