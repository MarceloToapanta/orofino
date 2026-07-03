# -*- coding: utf-8 -*-
"""
Semana1.py — Conversión de Semana1.R (R) a Python para Google Colab
Autor original del script R: Marcelo Toapanta
Clase 1 - 20 Jun 2026 | Clase 2 - 22 Jun 2026

INSTRUCCIONES PARA GOOGLE COLAB:
  1. Subir este archivo o copiar su contenido en una celda.
  2. Ejecutar celda por celda (recomendado) o el script completo.
  3. Las librerías estándar ya vienen en Colab; pip install solo donde se indica.

NIVEL DE CONFIANZA DE LA EQUIVALENCIA R ↔ Python:
  - Operadores, tipos, bucles, condicionales: ALTO (comportamiento equivalente).
  - dplyr → pandas: ALTO para manipulación de datos tabulares.
  - factor() → pandas.Categorical: ALTO.
  - Paquete R 'abc' (Bayesiano aproximado): N/D — no es el mismo que el módulo abc de Python.
  - Paquete R 'calendR' (gráficos de calendario): PARCIAL — se usa el módulo estándar calendar.
  - help() / ?función: PARCIAL — en Colab usar help() o ? en IPython (ver sección inicial).
"""

# =============================================================================
# ######## Marcelo Toapanta ########
# =============================================================================

# =============================================================================
# ######## Clase 1 - 20 Jun 2026 ########
# =============================================================================

# =============================================================================
# ######## Command to show help on R
# Equivalente en Python: función help() integrada o ? en IPython/Jupyter
# =============================================================================

# Mostrar ayuda de la función mean (equivalente R: help(mean))
# En Python usamos statistics.mean o numpy.mean; aquí statistics.mean
import statistics  # Librería estándar (equivalente R: funciones base como mean())

help(statistics.mean)  # Equivalente R: help(mean)

# En Google Colab / Jupyter también funciona: ?statistics.mean
# Equivalente R: ?mean
# Nota: ?statistics.mean solo funciona interactivamente en notebooks, no en script .py


# =============================================================================
# ######## Call libraries
# Equivalente R: library(dplyr)
# =============================================================================

# Librería: pandas (equivalente R: dplyr — manipulación y transformación de datos)
import pandas as pd  # pip install pandas (ya incluido en Colab)

# Verificar que pandas está disponible (equivalente R: cargar dplyr con library())
print("pandas versión:", pd.__version__)


# =============================================================================
# ######## Install packages on R
# Equivalente en Python/Colab: pip install o !pip install en notebook
# =============================================================================

# --- Paquete R: abc (Approximate Bayesian Computation) ---
# NIVEL DE CONFIANZA: N/D — El paquete R 'abc' NO tiene equivalente directo 1:1.
# El módulo 'abc' de Python es para clases abstractas (ABC), propósito distinto.
# Se documenta la instalación conceptual; no se inventan datos ni análisis bayesiano.

# Equivalente R: install.packages("abc")
# En Colab: !pip install abc  (módulo distinto; solo demostración de instalación)
try:
    import abc  # Módulo estándar Python (NO es el paquete R 'abc')
    print("Módulo abc (Python estándar) importado correctamente.")
except ImportError:
    print("N/D: módulo abc no disponible.")

# Equivalente R: library(abc)
# En Python la importación ya se hizo arriba con import abc


# --- Paquete R: calendR (gráficos de calendario) ---
# Equivalente R: install.packages("calendR")
# En Colab: !pip install calendR  (existe paquete homónimo limitado; alternativa: calendar)
# NIVEL DE CONFIANZA: PARCIAL — calendR de R crea gráficos; calendar de Python es utilitario.

# Equivalente R: library(calendR)
import calendar  # Módulo estándar Python (equivalente PARCIAL a calendR de R)

# Demostración básica del módulo calendar (equivalente PARCIAL a usar calendR)
print("Mes actual (nombre):", calendar.month_name[6])  # Junio = índice 6
print("Calendario texto (fragmento):", calendar.month(2026, 6)[:2])


# =============================================================================
# ######## Assign a value to a variable
# Equivalente R: x <- 5
# =============================================================================

# Asignar valor 5 a la variable x (equivalente R: x <- 5)
x = 5

# Mostrar el valor de x (equivalente R: x)
print(x)

# Reasignar 7 a x (equivalente R: x <- 7)
x = 7

# Mostrar x (equivalente R: x)
print(x)

# Variable distinta: X en mayúscula (equivalente R: X <- 10)
# Nota: Python distingue mayúsculas/minúsculas igual que R
X = 10

# Mostrar X (equivalente R: X)
print(X)

# Suma de x y X (equivalente R: x+X)
print(x + X)


# =============================================================================
# ######## Incorrect syntax to assign a value
# Equivalente R: B -> 100  (sintaxis incorrecta en R; debe ser 100 -> B o B <- 100)
# =============================================================================

# En Python NO existe asignación con -> hacia la izquierda como en R.
# La línea R "B -> 100" produciría error. Se muestra el equivalente correcto abajo.
# N/D: no se ejecuta sintaxis inválida a propósito.


# =============================================================================
# ######## Other way to assign a value to a variable
# Equivalente R: 100 -> B
# =============================================================================

# En Python solo existe asignación B = 100 (equivalente conceptual a 100 -> B en R)
B = 100

# Mostrar B (equivalente R: B)
print(B)


# =============================================================================
# ######## Operators
# =============================================================================

# Asignar 5 a a (equivalente R: a <- 5)
a = 5

# Mostrar a (equivalente R: a)
print(a)

# Comparación: ¿a es menor o igual que 4? (equivalente R: a <= 4)
print(a <= 4)

# Comparación: ¿a es mayor o igual que 4?
# En el script R aparece "a => 4" — probablemente es un error tipográfico de ">=".
# Equivalente R corregido: a >= 4
print(a >= 4)

# Otra forma de asignar (equivalente R: a = 4)
a = 4

# Comparación de igualdad (equivalente R: a == 5)
print(a == 5)

# Comparación de desigualdad (equivalente R: a != 5)
print(a != 5)


# =============================================================================
# ######## list variables
# Equivalente R: ls()
# =============================================================================

# Listar variables del namespace actual (equivalente R: ls())
# En script Python usamos dir(); en Colab interactivo también %whos
print([nombre for nombre in dir() if not nombre.startswith("_")])


# =============================================================================
# ######## delete variables
# Equivalente R: rm(a)
# =============================================================================

# Eliminar la variable a (equivalente R: rm(a))
del a

# Verificar que 'a' ya no existe
print("a" in dir())  # False si se eliminó correctamente


# =============================================================================
# ######## reserved words
# Equivalente R: pi
# =============================================================================

# Constante pi (equivalente R: pi)
# Librería: math (equivalente R: constante base pi)
import math

print(math.pi)


# =============================================================================
# ######## round values
# Equivalente R: round(pi, 3)
# =============================================================================

# Redondear pi a 3 decimales (equivalente R: round(pi, 3))
print(round(math.pi, 3))


# =============================================================================
# ######## exponentiation
# Equivalente R: 2^3 y 2**3 (en R reciente ** también funciona)
# =============================================================================

# Potencia 2 elevado a 3 con operador ** (equivalente R: 2^3)
print(2 ** 3)

# Potencia con ** (equivalente R: 2**3)
print(2 ** 3)


# =============================================================================
# ######## Type of values
# =============================================================================

# Número entero/flotante (equivalente R: d1 <- 5)
d1 = 5

# Entero explícito (equivalente R: d2 <- 6L — sufijo L indica integer en R)
d2 = 6  # En Python int es arbitrariamente grande; 6 es int

# Valor lógico/booleano (equivalente R: d3 <- FALSE)
d3 = False

# Número complejo (equivalente R: d4 <- 6+3i)
d4 = 6 + 3j  # En Python la unidad imaginaria es j, no i

# Cadena de texto (equivalente R: d5 <- "Marcelo")
d5 = "Marcelo"

# Tipo/clase del objeto (equivalente R: class(d5))
print(type(d5))

# Tipo interno más específico (equivalente R: typeof(d1))
print(type(d1))


# =============================================================================
# ######## Ask type of values TRUE/FALSE
# Equivalente R: is.numeric(), is.character(), is.logical()
# =============================================================================

# ¿d2 es numérico? (equivalente R: is.numeric(d2))
print(isinstance(d2, (int, float)))

# ¿d5 es carácter/texto? (equivalente R: is.character(d5))
print(isinstance(d5, str))

# ¿d3 es lógico? (equivalente R: is.logical(d4) — nota: en R el script usa d4 pero es d3 lógico)
# El script R dice is.logical(d4) pero d4 es complejo; se replica la intención con d3:
print(isinstance(d3, bool))


# =============================================================================
# ######## Operations and Type of values
# =============================================================================

# Notación científica (equivalente R: 2e4)
print(2e4)

# Notación científica (equivalente R: 1.2e3)
print(1.2e3)

# Suma de enteros (equivalente R: 2L + 5L)
print(2 + 5)

# Orden de operaciones (equivalente R: 3+2*4-1)
print(3 + 2 * 4 - 1)

# Paréntesis alteran precedencia (equivalente R: (3+2)*(4-1))
print((3 + 2) * (4 - 1))

# División encadenada izquierda a derecha (equivalente R: 100/10/2)
print(100 / 10 / 2)


# =============================================================================
# ######## Logical Operators - Conditions (and: &, or: |)
# Equivalente Python: and, or (también & y | existen como bitwise)
# =============================================================================

# Inicializar t y s en 0 (equivalente R: t <- 0; s <- 0)
t = 0
s = 0

# AND lógico: F y F (equivalente R: t<0 & s>0)
print(t < 0 and s > 0)

# OR lógico: F o F (equivalente R: t<0 | s>0)
print(t < 0 or s > 0)

# AND: ambos iguales a 0 (equivalente R: t==0 & s==0)
print(t == 0 and s == 0)

# OR: al menos uno igual a 0 (equivalente R: t==0 | s==0)
print(t == 0 or s == 0)


# =============================================================================
# ######## Clase 2 - 22 Jun 2026 ########
# =============================================================================

# =============================================================================
# ######## Trigonometric functions
# Librería: math (equivalente R: funciones base sin(), cos(), tan())
# =============================================================================

# Seno de 0 (equivalente R: sin(0))
print(math.sin(0))

# Coseno de 0 (equivalente R: cos(0))
print(math.cos(0))

# Tangente de 0 (equivalente R: tan(0))
print(math.tan(0))

# Número hexadecimal (equivalente R: 0xab)
print(0xAB)


# =============================================================================
# ######## Coercion
# Equivalente R: as.integer(), as.double(), as.character(), as.numeric()
# =============================================================================

# Valor inicial (equivalente R: w <- 10)
w = 10

# Mostrar w (equivalente R: w)
print(w)

# Tipo actual (equivalente R: typeof(w))
print(type(w))

# Convertir a entero (equivalente R: w <- as.integer(w))
w = int(w)

# Convertir a flotante/double (equivalente R: w <- as.double(w))
w = float(w)

# Convertir a cadena (equivalente R: w <- as.character(w))
w = str(w)

# Convertir a numérico desde cadena (equivalente R: w <- as.numeric(w))
w = float(w)

print(w, type(w))


# =============================================================================
# ######## Coercion 2
# =============================================================================

# Valor inicial (equivalente R: x1 <- 7)
x1 = 7

# Mostrar x1 (equivalente R: x1)
print(x1)

# Tipo (equivalente R: typeof(x1))
print(type(x1))

# Coerciones sucesivas (equivalente R: as.integer, as.double, as.character, as.numeric)
x1 = int(x1)
x1 = float(x1)
x1 = str(x1)
x1 = float(x1)

print(x1, type(x1))


# =============================================================================
# ######## Coercion 3
# =============================================================================

# Valor inicial (equivalente R: y <- 7)
y = 7

# Mostrar y (equivalente R: y)
print(y)

# Clase/tipo (equivalente R: class(y))
print(type(y))


# =============================================================================
# ########## Vectors
# Equivalente Python: listas [] o arrays de NumPy
# Librería NumPy (equivalente R: vectores c() y funciones vectorizadas base)
# =============================================================================

import numpy as np  # pip install numpy (incluido en Colab)

# Vector numérico (equivalente R: vector1 <- c(1, 9, 5, 6))
vector1 = np.array([1, 9, 5, 6])

# Mostrar vector1 (equivalente R: vector1)
print(vector1)

# ¿Es vector/lista? (equivalente R: is.vector(vector1))
print(isinstance(vector1, (list, np.ndarray)))

# ¿Es numérico? (equivalente R: is.numeric(vector1))
print(np.issubdtype(vector1.dtype, np.number))

# ¿Es complejo? (equivalente R: is.complex(vector1))
print(np.iscomplexobj(vector1))

# ¿Es matriz? (equivalente R: is.matrix(vector1))
print(isinstance(vector1, np.ndarray) and vector1.ndim == 2)

# Vector de cadenas (equivalente R: vector2 <- c("Juan", "Majo", "Yissela", "Marcelo"))
vector2 = np.array(["Juan", "Majo", "Yissela", "Marcelo"])

# Mostrar vector2 (equivalente R: vector2)
print(vector2)

# Verificaciones de tipo (equivalente R: is.vector, is.numeric, is.complex, is.matrix, is.character)
print(isinstance(vector2, (list, np.ndarray)))
print(np.issubdtype(vector2.dtype, np.number))
print(np.iscomplexobj(vector2))
print(isinstance(vector2, np.ndarray) and vector2.ndim == 2)
print(vector2.dtype.kind in ("U", "S", "O"))  # Equivalente R: is.character(vector2)


# =============================================================================
# ########## Factors or Categorization of variables
# Equivalente R: factor()
# Librería: pandas.Categorical (equivalente R: factor)
# =============================================================================

# Crear factor/categorías (equivalente R: vector_dias <- factor(c(...)))
vector_dias = pd.Categorical(
    ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
)

# Mostrar vector_dias (equivalente R: vector_dias)
print(vector_dias)

# Clase (equivalente R: class(vector_dias))
print(type(vector_dias))

# Tipo almacenamiento interno (equivalente R: typeof(vector_dias))
print(vector_dias.dtype)

# Niveles/categorías (equivalente R: levels(vector_dias))
print(list(vector_dias.categories))


# =============================================================================
# ########## Vector declaration
# Equivalente R: c(), secuencias :, seq()
# =============================================================================

# Vector explícito (equivalente R: vector3 <- c(1,2,3,4,5,6,7,8,9,10))
vector3 = np.arange(1, 11)

# Mostrar vector3 (equivalente R: vector3)
print(vector3)

# Secuencia de -11 a 10 inclusive (equivalente R: v1 <- -11:10)
v1 = np.arange(-11, 11)

# Mostrar v1 (equivalente R: v1)
print(v1)

# Secuencia descendente de 10 a 1 (equivalente R: v2 <- 10:1)
v2 = np.arange(10, 0, -1)

# Mostrar v2 (equivalente R: v2)
print(v2)


# =============================================================================
# ########## Hierarchy
# Jerarquía de tipos en vectores mixtos de R vs listas de Python
# =============================================================================

# Vector numérico (equivalente R: v1 <- c(1,2,3,4,5))
v1 = np.array([1, 2, 3, 4, 5])
print(v1)

# Vector de caracteres (equivalente R: v2 <- c("a","b","c","d","e"))
v2 = np.array(["a", "b", "c", "d", "e"])
print(v2)

# Vector lógico (equivalente R: v3 <- c(T, F, T, T, F))
v3 = np.array([True, False, True, True, False])
print(v3)

# Vector complejo (equivalente R: v4 <- c(2+3i, 4+5i, 6+9i))
v4 = np.array([2 + 3j, 4 + 5j, 6 + 9j])
print(v4)

# Vector de enteros (equivalente R: v5 <- c(2L, 5L, 7L))
v5 = np.array([2, 5, 7], dtype=int)
print(v5)
print(v5.dtype)

# Vector mixto — en R todo se coerciona a character; en Python usamos list
# (equivalente R: v6 <- c("a", 5, 6L, TRUE, 3+4i))
v6 = ["a", 5, 6, True, 3 + 4j]
print(v6)
print(type(v6))


# =============================================================================
# ########## Type of class: Character - Complex - Numeric - Integer - Logical
# Estadísticas descriptivas con NumPy (equivalente R: mean, median, min, max, sd, summary)
# =============================================================================

# Vector numérico (equivalente R: v1 <- c(1,12,3,7,2))
v1 = np.array([1, 12, 3, 7, 2])
print(v1)

# Media (equivalente R: mean(v1))
print(np.mean(v1))

# Mediana (equivalente R: median(v1))
print(np.median(v1))

# Mínimo (equivalente R: min(v1))
print(np.min(v1))

# Máximo (equivalente R: max(v1))
print(np.max(v1))

# Desviación estándar — muestral ddof=1 como R por defecto (equivalente R: sd(v1))
print(np.std(v1, ddof=1))

# Resumen estadístico (equivalente R: summary(v1))
# pandas describe() es el equivalente más cercano
resumen = pd.Series(v1).describe()
print(resumen)


# =============================================================================
# ########## Conditional: If
# =============================================================================

# Valores para división (equivalente R: num1 <- 10; num2 <- 0)
num1 = 10
num2 = 0

# Condicional if/else (equivalente R: if (num2 == 0) { ... } else { ... })
if num2 == 0:
    print("DIVISION BY ZERO DOES NOT EXIST")
else:
    div = num1 / num2
    print("Result is:", div)


# =============================================================================
# ########## Example of use: Conditional If
# Si horas trabajadas > 40, cada hora extra se paga a $10
# NIVEL DE CONFIANZA: ALTO — misma lógica que el script R
# =============================================================================

# Salario básico (equivalente R: salario_basico <- 500)
salario_basico = 500

# Horas laborables normales (equivalente R: horas_laborables <- 40)
horas_laborables = 40

# Horas realmente trabajadas (equivalente R: horas_trabajadas <- 45)
horas_trabajadas = 45

# Valor por hora extra (equivalente R: valor_hora_extra <- 10)
valor_hora_extra = 10

# Total a pagar — estructura if / elif / elif del script R
if horas_trabajadas > horas_laborables:
    horas_extra = horas_trabajadas - horas_laborables
    total_a_pagar = salario_basico + (horas_extra * valor_hora_extra)
elif horas_trabajadas == horas_laborables:
    total_a_pagar = salario_basico
elif horas_trabajadas < horas_laborables:
    total_a_pagar = (horas_trabajadas * salario_basico) / horas_laborables

# Mostrar resultado (equivalente R: total_a_pagar)
print(total_a_pagar)


# =============================================================================
# ########## Conditional: Ifelse
# Equivalente R: ifelse() — vectorizado
# Librería: numpy.where (equivalente R: ifelse)
# =============================================================================

# Valor escalar (equivalente R: x <- 10)
x = 10
print(x)

# Par o impar con operador ternario (equivalente R: ifelse(x%%2 == 0, "PAR", "IMPAR"))
resultado_paridad = "El numero es PAR" if x % 2 == 0 else "El numero es IMPAR"
print(resultado_paridad)

# Resto de división (equivalente R: x%%2)
print(x % 2)

# División entera (equivalente R: x%/%2)
print(x // 2)

# Vector de números (equivalente R: x <- c(5, 3, 2, 8, -4, 1))
x = np.array([5, 3, 2, 8, -4, 1])
print(x)

# ifelse vectorizado (equivalente R: ifelse(x%%2 == 0, "PAR", "IMPAR"))
resultados = np.where(x % 2 == 0, "El numero es PAR", "El numero es IMPAR")
print(resultados)


# =============================================================================
# ########## Bucle: for
# Equivalente R: for (x in ...) { ... }
# =============================================================================

# Contar de 10 a 1 (equivalente R: for (x in 10:1) { print(x) })
for x in range(10, 0, -1):
    print(x)

# Contar de 1 a 10 (equivalente R: for (x in 1:10) { print(x) })
for x in range(1, 11):
    print(x)

# Lista de carros (equivalente R: carros <- list("ford", "suzuki", "toyota", "mazda"))
carros = ["ford", "suzuki", "toyota", "mazda"]

# Iterar e imprimir cada nombre (equivalente R: for(nombre in carros) { print(nombre) })
for nombre in carros:
    print(nombre)

# Bucle con break al encontrar "toyota" (equivalente R: if (nombre == "toyota") break)
carros = ["ford", "suzuki", "toyota", "mazda"]
for nombre in carros:
    print(nombre)
    if nombre == "toyota":
        break

# Bucle con continue (equivalente R: next) al encontrar "toyota"
carros = ["ford", "suzuki", "toyota", "mazda"]
for nombre in carros:
    if nombre == "toyota":
        continue  # Equivalente R: next
    print(nombre)


# =============================================================================
# ########## Bucle: while
# Equivalente R: while(condición) { ... }
# =============================================================================

# Bucle while hasta alcanzar umbral (equivalente R: valor <- 0; umbral <- 5; while(...))
valor = 0
umbral = 5
while valor < umbral:
    print("No es tiempo de finalizar")
    valor = valor + 1

# Contador de 1 a 10 con while (equivalente R: i <- 0; while (i < 10) { i <- i+1; print(i) })
i = 0
while i < 10:
    i = i + 1
    print(i)


# =============================================================================
# ########## Bucle: repeat
# Equivalente R: repeat { ... break }
# En Python se usa while True con break
# =============================================================================

# Bucle repeat hasta x == 8 (equivalente R: repeat { print(x); x <- x+1; if (x==8) break })
x = 1
while True:  # Equivalente R: repeat
    print(x)
    x = x + 1
    if x == 8:
        break  # Equivalente R: break

print("\n--- Fin del script Semana1.py ---")
