# Misión Órbita

Simulador de exploración espacial en consola, desarrollado en Python para el curso **SOFT-01 Principios de Programación 1** (Universidad CENFOTEC, sección SCP0).

El sistema administra el ciclo completo de una misión espacial:
- Preparar la misión, calcular los recursos y clasificar el nivel de riesgo.
- Autorizar el lanzamiento y simular el viaje día por día, con posibles incidentes.
- Realizar actividades de exploración científica en el destino.
- Verificar si la tripulación puede regresar o queda varada, con su estimación de supervivencia.
- Consultar la bitácora, las estadísticas científicas y el resumen final de la misión.

## Integrante
- Deylan Tencio

## Requisitos
- Python 3.10 o superior (se usa `match-case`).
- No requiere librerías externas.

## Cómo ejecutar

### Entrega final (sistema integrado)
Desde la carpeta raíz del repositorio:

```bash
python final/mision_orbita.py
```

Se muestra un menú principal; ingrese el número de la opción deseada. Un flujo típico es:
1. Preparar misión (opción 1).
2. Evaluar el lanzamiento (opción 3).
3. Iniciar el viaje (opción 4).
4. Explorar (opción 5).
5. Ver el resumen final (opción 10).

### Avances anteriores
```bash
# Avance 1: preparación de la misión
python avance1/ejercicio1_recursos.py
python avance1/ejercicio2_combustible.py
python avance1/ejercicio3_soporte_tripulacion.py
python avance1/ejercicio4_autorizacion.py

# Avance 2: ejecución de la misión
python avance2/ejercicio5_destino.py
python avance2/ejercicio6_viaje.py
python avance2/ejercicio7_exploracion.py
python avance2/ejercicio8_regreso.py
```

Cada programa solicita los datos por consola; ingrese números enteros cuando se le pidan.

## Estructura del repositorio
```
Mision-orbita/
├── README.md
├── avance1/          # Ejercicios 1 a 4
├── avance2/          # Ejercicios 5 a 8
├── final/
│   └── mision_orbita.py   # Sistema integrado (entrega final)
└── documentacion/
    ├── avance1/      # Diagramas (.drawio y .png) y documento PDF
    ├── avance2/      # Diagramas (.drawio y .png) y documento PDF
    └── final/        # Documento PDF, diagramas (.drawio y .png)
```


