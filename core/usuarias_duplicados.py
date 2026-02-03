import sys

import os

  

current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)

import pandas as pd
def encontrar_facturas_duplicadas(sheet_datos):
    sheet_datos["Factura_Nro"] = sheet_datos["Factura_Nro"].astype(str).str.lower().str.strip()
    
    duplicados = sheet_datos[sheet_datos.duplicated(subset="Factura_Nro", keep=False)]

    return duplicados

