# Programación Lineal - Producción y Stock (TP26-1-1, Ej. 3 y 4)
#
# Una empresa fabrica y vende un único producto a lo largo de n meses.
# Para cada mes i (i = 0..n-1) conoce la demanda D[i] que debe cubrir.
#
# En cada mes puede producir o no:
#   - Si produce en el mes i, tiene un costo fijo de CF[i] pesos y un
#     costo variable de CV[i] pesos por unidad producida.
#   - Guardar una unidad en stock al cierre del mes i tiene un costo de
#     S[i] pesos (que puede variar de un mes a otro).
#
# Asumimos stock inicial 0 antes del mes 0 (y sin límite de capacidad).
#
# Datos de entrada:
#   - n: cantidad de meses
#   - D[i]: demanda obligatoria del mes i (i = 0..n-1)
#   - CF[i]: costo fijo por producir en el mes i
#   - CV[i]: costo variable por unidad producida en el mes i
#   - S[i]: costo de guardar una unidad en stock al final del mes i
#
# Objetivo:
#   Plantear un modelo de PL/PLE que satisfaga todas las demandas con un
#   costo total mínimo.
#
# Modelo de solución (TP26-1-1 - Producción y Stock):
#
#   1. Parámetros (datos de entrada):
#      - n: cantidad de meses (i = 0..n-1)
#      - D[i] >= 0: demanda obligatoria del mes i
#      - CF[i] >= 0: costo fijo si se produce en el mes i
#      - CV[i] >= 0: costo variable por unidad producida en el mes i
#      - S[i] >= 0: costo de guardar una unidad en stock al cierre del mes i
#      - M = sum(D[k] for k = 0..n-1): cota superior de unidades a producir
#        (opcionalmente más ajustada por mes: M[i] = sum(D[k] for k = i..n-1))
#
#   2. Variables de decisión + dominio (para todo i = 0..n-1):
#      - x[i] in {0, 1}   -> 1 si se produce en el mes i, 0 si no
#      - pr[i] >= 0       -> cantidad producida en el mes i (entera Z>=0 o continua)
#      - st[i] >= 0       -> stock restante al final del mes i (entera Z>=0 o continua)
#
#   3. Función Objetivo:
#      min  sum_{i=0}^{n-1} ( CF[i] * x[i] + CV[i] * pr[i] + S[i] * st[i] )
#
#   4. Restricciones:
#      - Balance mes inicial (i = 0, asumiendo stock previo 0):
#          pr[0] = D[0] + st[0]
#      - Balance meses siguientes (para todo i = 1..n-1):
#          st[i-1] + pr[i] = D[i] + st[i]
#      - Activación del costo fijo / Big-M (para todo i = 0..n-1):
#          pr[i] <= M * x[i]
#
#   5. Cantidad de variables y restricciones:
#      - Variables: 3n en total (n binarias x[i], n de pr[i], n de st[i])
#      - Restricciones funcionales: 2n en total (n de balance + n de Big-M)
#        (más las 3n restricciones de dominio: x[i] in {0,1}, pr[i] >= 0, st[i] >= 0)
