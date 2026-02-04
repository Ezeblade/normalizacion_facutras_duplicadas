import sys

import os


current_dir = os.path.dirname(os.path.abspath(__file__))

project_root = os.path.abspath(os.path.join(current_dir, ".."))

sys.path.append(project_root)
from core.agregar_indice_facturas_duplicadas import filas_indice_facturas
from core.cantidad_veces_duplicados import filas_encontradas
from core.normalizacion_facturas import normalizar_facturas
from core.sumar_monto_total import montos_por_factura

import pandas as pd

def armar_reporte_final (df, col_factura="Factura_Nro", col_monto="Monto"):
    df = normalizar_facturas(df, col=col_factura)
    
    serie_duplicados = filas_encontradas(df[[col_factura]])
    
    filas_df, filas_excel = filas_indice_facturas (df, serie_duplicados, col=col_factura)
    
    montos = montos_por_factura(df, serie_duplicados, col_factura=col_factura, col_monto=col_monto)
    

    reporte = pd.DataFrame({
        "Factura_Nro": serie_duplicados.index,
        "Cantidad_de_apariciones": serie_duplicados.values,
        "Filas_encontradas": [filas_df[f] for f in serie_duplicados.index],
        "Filas_en_excel": [filas_excel[f] for f in serie_duplicados.index],
        "Monto_total": [montos[f] for f in serie_duplicados.index]
    })
    reporte = reporte.sort_values("Factura_Nro", ascending=False)
    return reporte

