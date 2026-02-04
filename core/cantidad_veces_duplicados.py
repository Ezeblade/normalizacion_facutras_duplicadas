import sys

import os



current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)

import pandas as pd

def filas_encontradas (col_1):
    cantidad_duplicados = col_1["Factura_Nro"].groupby(col_1["Factura_Nro"]).count()
    cantidad_veces_repetido = cantidad_duplicados[cantidad_duplicados > 1]
    return cantidad_veces_repetido