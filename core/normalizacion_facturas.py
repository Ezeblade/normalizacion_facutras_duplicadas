import sys

import os



current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)

import pandas as pd


def normalizar_facturas(df, col="Factura_Nro"):
    df[col] = df[col].astype(str).str.lower().str.strip()
    return df
