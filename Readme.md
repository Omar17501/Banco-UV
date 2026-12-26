# Banco UV: análisis y estructuras

Proyecto final de la asignatura **Análisis y Diseño de Algoritmos (ADA)** de la Universidad del Valle.

## Descripción

Banco UV es un sistema bancario educativo desarrollado en Python y SQLite. Permite administrar clientes y cuentas bancarias mediante estructuras de datos y algoritmos de búsqueda y ordenamiento.

## Tecnologías utilizadas

- Python 3
- SQLite
- Visual Studio Code
- Git y GitHub

## Funcionalidades

- Registro de clientes.
- Registro de cuentas de tipo AHORROS y CORRIENTE.
- Eliminación de clientes con confirmación.
- Consulta de cuentas y saldos.
- Lista doblemente enlazada.
- Recorrido de clientes hacia adelante y hacia atrás.
- Búsqueda lineal por documento.
- Búsqueda binaria por documento.
- Conteo de pasos de búsqueda.
- Ordenamiento mediante Merge Sort.
- Exportación de clientes ordenados a CSV.

## Estructura del proyecto

```text
Banco-UV/
│
├── main.py
├── lista_doble.py
├── banco.db
├── crear_bd.py
├── clientes.csv
├── README.md
│
└── sql/
    └── banco_schema.sql
```

## Requisitos

- Tener Python 3 instalado.
- Tener Visual Studio Code o una terminal.
- No requiere instalar librerías externas adicionales para ejecutar el programa.

## Instalación y ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir una terminal.
4. Ejecutar el programa:

```bash
py main.py
```

Si se necesita crear nuevamente la base de datos, utilizar el script `crear_bd.py` siguiendo la configuración del proyecto.

## Algoritmos implementados

### Búsqueda lineal

Recorre los registros uno por uno hasta encontrar el documento solicitado o llegar al final de la lista.

Complejidad temporal: O(n).

### Búsqueda binaria

Busca un documento sobre un conjunto de datos ordenado, dividiendo el espacio de búsqueda en cada iteración.

Complejidad temporal de búsqueda: O(log n).

### Merge Sort

Ordena los clientes alfabéticamente por apellidos y nombre utilizando la técnica divide y vencerás.

Complejidad temporal: O(n log n).

## Base de datos

El proyecto utiliza SQLite mediante el archivo `banco.db`, que contiene las tablas:

- `clientes`
- `cuentas`

La base de datos inicial contiene 50 clientes y 80 cuentas.

## Exportación CSV

El sistema genera el archivo `clientes.csv` con los clientes ordenados alfabéticamente mediante Merge Sort.

## Autor

**Estudiante:** Omar Alberto Gutiérrez 
**Universidad:** Universidad del Valle  
**Programa:** Tecnología en Desarrollo de Software  
**Asignatura:** Análisis y Diseño de Algoritmos (ADA)