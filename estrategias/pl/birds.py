# Paolo Casanova está dedicado a su nuevo hobby, la observación de aves.
# Dispone de 2 días y desea planificar salidas a diferentes lugares cercanos
# para ver la mayor cantidad de especies posibles.
#
# Hay 10 especies en particular que desea encontrar y 6 lugares en donde
# podría encontrarlas. Algunos lugares se recorren en medio día y otros
# requieren un día completo:
#
# Lugares y duración (en días):
#   0. Mar Chiquita         (0.5)
#   1. Parque Lago          (0.5)
#   2. Arroyo el Cangrejo   (0.5)
#   3. Playa                (0.5)
#   4. Est. Nahuel Ruca     (1.0)
#   5. Laguna Los Horcones  (1.0)
#
# Especies (10):
#   0. Lechuza
#   1. Playerito
#   2. Cachilo canela
#   3. Ratona
#   4. Tachuri
#   5. Doradito
#   6. Verderon
#   7. Gaviotin Sudam.
#   8. Colorada
#   9. Gaviota cangrejera
#
# Modelo de solucion:
#   -- Datos de entrada:
#           - duracion[i]: duración en días de visitar el lugar i (i = 0..5)
#           - A[i][j] in {0, 1}
#   -- Variables:
#           - binaria x_i in {0,1}. 0<=i<=5 --> lugares a recorrer 
#           - binaria y_j in {0,1}. 0<=j<=9 --> avistamiento de especie
#             Para evitar contar 2 veces el avistamiento de una especie, pues playerito puede verse en mar chiquita, parque lago, etc.
#             creamos una nueva familia de variables y_j in {0,1} con 0<=j<=9 que servira para crear una nueva restriccion.
#   -- Restricciones:
#           - sumatoria de duracion[i] * x_i con i desde 0 hasta 5 <= 2
#           - y_j <= sumatoria de A[i][j] * x_i con i de 0 a 5 para todo j de 0 a 9
#   -- Funcion Objetivo
#           - maximizar sumatoria de y_j con j de 0 a 9
#   -- Conteo:
#           - tenemos en total 6 variables para los lugares y 10 para el avistamiento de una especia
#           - 1 restriccion para la cantidad de dias y 10 restricciones para evitar el duplicado de avistamientos

