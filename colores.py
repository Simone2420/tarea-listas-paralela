# colores.py
# Diccionario de colores ANSI para terminal

ANSI_COLORES = {
    "negro": "\033[30m",
    "rojo": "\033[31m",
    "verde": "\033[32m",
    "amarillo": "\033[33m",
    "azul": "\033[34m",
    "magenta": "\033[35m",
    "cian": "\033[36m",
    "blanco": "\033[37m",
    "reset": "\033[0m"
}

def imprimir_colores():
    for nombre, codigo in ANSI_COLORES.items():
        print(f"{codigo}{nombre}{ANSI_COLORES['reset']}")

if __name__ == "__main__":
    imprimir_colores()