import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, ".."))
sys.path.append(project_root)


from numpy import rint
import pandas as pd

from config.lectura_archivo import leer_archivo
from core.reporte_duplicado import armar_reporte_final
def main ():
    archivo_excel_1 = r"C:\Users\ezramos\Downloads\Ejercicio_Facturas_Duplicadas_500filas.xlsx"
    nombre_sheet_datos = "Datos"
    
    df_sheet_datos = leer_archivo(archivo_excel_1, nombre_sheet_datos)
    
    reporte = armar_reporte_final(df_sheet_datos, col_factura="Factura_Nro", col_monto="Monto")
    df = pd.DataFrame(reporte)
    df.to_excel("Reporte_Facturas_Duplicadas.xlsx", index=False, engine ="openpyxl")
    print("Reporte generado exitosamente.")

    


if __name__ == "__main__":
    main()
    
    