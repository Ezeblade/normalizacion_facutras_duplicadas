import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, ".."))
sys.path.append(project_root)


from numpy import rint
import pandas as pd
from config.lectura_archivo import leer_archivo
from core.usuarias_duplicados import encontrar_facturas_duplicadas
def main ():
    archivo_excel_1 = r"C:\Users\ezramos\Downloads\Ejercicio_Facturas_Duplicadas_500filas.xlsx"
    nombre_sheet_datos = "Datos"
    #nombre_sheet_reporte_duplicados = "Reporte_Duplicados"
    
    df_sheet_datos = leer_archivo(archivo_excel_1, nombre_sheet_datos)
    #df_sheet_reporte_duplicados = leer_archivo(archivo_excel_1, nombre_sheet_reporte_duplicados)
    
    facturas_duplicadas = encontrar_facturas_duplicadas(df_sheet_datos)

    print("Facturas duplicadas encontradas:")
    print(facturas_duplicadas)

    print("\nSolo los números de factura duplicados:")
    print(df_sheet_datos["Factura_Nro"].value_counts()[lambda x: x > 1])

if __name__ == "__main__":
    main ()
    
    