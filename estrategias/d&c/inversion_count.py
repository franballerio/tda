# Conteo de Inversiones
#
# Dado un arreglo A de n numeros distintos, un par de indices (i, j)
# forma una inversion si i < j y A[i] > A[j].
#
# Objetivo: implementar un algoritmo de Division y Conquista que devuelva
# la cantidad total de inversiones en O(n log n), e indicar la recurrencia
# y su resolucion mediante el Teorema Maestro.
#
# Ejemplos / Casos de prueba:
#   []                        -> 0
#   [1, 2, 3, 4]              -> 0
#   [2, 4, 1, 3, 5]           -> 3
#   [4, 3, 2, 1]              -> 6
#   [6, 8, 7, 2, 1, 5, 3, 4]  -> 19

# 1. divido la lista en 2 mitades
# 2. contar inversiones de izq, der y cruzadas
# 3. ordenar mitades
# 4. devolver
