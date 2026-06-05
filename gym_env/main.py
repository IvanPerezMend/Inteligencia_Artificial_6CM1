import gymnasium as gym
from collections import deque
import time

# =====================================
# CREAR FROZEN LAKE DETERMINISTA
# =====================================

env = gym.make(
    "FrozenLake-v1",
    is_slippery=False,
    render_mode="human"
)

# =====================================
# OBTENER MAPA
# =====================================

desc = env.unwrapped.desc

mapa = []

for fila in desc:
    mapa.append(
        [c.decode("utf-8") for c in fila]
    )

FILAS = len(mapa)
COLUMNAS = len(mapa[0])

# =====================================
# LOCALIZAR INICIO Y META
# =====================================

inicio = None
meta = None

for i in range(FILAS):
    for j in range(COLUMNAS):

        if mapa[i][j] == "S":
            inicio = (i, j)

        if mapa[i][j] == "G":
            meta = (i, j)

# =====================================
# VECINOS
# =====================================

def obtener_vecinos(estado):

    fila, col = estado

    movimientos = [
        (-1, 0),  # arriba
        (1, 0),   # abajo
        (0, -1),  # izquierda
        (0, 1)    # derecha
    ]

    vecinos = []

    for df, dc in movimientos:

        nf = fila + df
        nc = col + dc

        if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:

            if mapa[nf][nc] != 'H':
                vecinos.append((nf, nc))

    return vecinos

# =====================================
# DFS
# =====================================

def dfs(actual, objetivo, visitados=None, camino=None):

    if visitados is None:
        visitados = set()

    if camino is None:
        camino = []

    visitados.add(actual)
    camino.append(actual)

    if actual == objetivo:
        return camino

    for vecino in obtener_vecinos(actual):

        if vecino not in visitados:

            resultado = dfs(
                vecino,
                objetivo,
                visitados,
                camino.copy()
            )

            if resultado:
                return resultado

    return None

# =====================================
# BFS
# =====================================

def bfs(inicio, objetivo):

    cola = deque([[inicio]])

    visitados = set()

    while cola:

        camino = cola.popleft()

        actual = camino[-1]

        if actual == objetivo:
            return camino

        if actual not in visitados:

            visitados.add(actual)

            for vecino in obtener_vecinos(actual):

                nuevo = camino.copy()
                nuevo.append(vecino)

                cola.append(nuevo)

    return None

# =====================================
# CONVERTIR RUTA A ACCIONES GYM
# =====================================

def ruta_a_acciones(ruta):

    acciones = []

    for i in range(len(ruta)-1):

        f1, c1 = ruta[i]
        f2, c2 = ruta[i+1]

        if f2 == f1 and c2 == c1-1:
            acciones.append(0)  # izquierda

        elif f2 == f1+1 and c2 == c1:
            acciones.append(1)  # abajo

        elif f2 == f1 and c2 == c1+1:
            acciones.append(2)  # derecha

        elif f2 == f1-1 and c2 == c1:
            acciones.append(3)  # arriba

    return acciones

# =====================================
# EJECUTAR EN GYM
# =====================================

def ejecutar_ruta(ruta):

    acciones = ruta_a_acciones(ruta)

    env.reset()

    print("\nRuta encontrada:")
    print(ruta)

    time.sleep(1)

    for accion in acciones:

        env.step(accion)
        time.sleep(0.5)

# =====================================
# MENU
# =====================================

while True:

    print("\n===== BUSQUEDAS NO INFORMADAS =====")
    print("1. DFS")
    print("2. BFS")
    print("3. Salir")

    opcion = input("\nSeleccione algoritmo: ")

    if opcion == "1":

        ruta = dfs(inicio, meta)

        print("\nDFS")
        print(ruta)

        ejecutar_ruta(ruta)

    elif opcion == "2":

        ruta = bfs(inicio, meta)

        print("\nBFS")
        print(ruta)

        ejecutar_ruta(ruta)

    elif opcion == "3":
        break

    else:
        print("Opcion invalida")

env.close()