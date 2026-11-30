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

