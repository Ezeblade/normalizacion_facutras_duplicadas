import sys

import os



current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)

import pandas as pd


def filas_indice_facturas(df, serie_duplicados, col="Factura_Nro"):
    grupos = df.groupby(col).apply(lambda g: list(g.index))

    filas = {factura: grupos[factura] for factura in serie_duplicados.index}
    
    filas_excel = {f: [i + 2 for i in idxs] for f, idxs in filas.items()}

    return filas, filas_excel
