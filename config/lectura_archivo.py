import pandas as pd

def leer_archivo(ruta_archivo, nombre_sheet):
    df = pd.read_excel(ruta_archivo, sheet_name= nombre_sheet)
    return df