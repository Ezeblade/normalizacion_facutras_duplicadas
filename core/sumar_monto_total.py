import sys

import os



current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)

import pandas as pd


def montos_por_factura(df, serie_duplicados, col_factura="Factura_Nro", col_monto="Monto"):
    suma_montos = df.groupby(col_factura)[col_monto].sum()
    montos = {factura: suma_montos[factura] for factura in serie_duplicados.index}
    return montos
