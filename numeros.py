import pandas as pd
import re

def convertir_a_numero(x):
    try:
        x = str(x)  # Asegura que sea string
        x = x.replace('.', '')  # Elimina separador de miles
        x = x.replace(',', '.')  # (Opcional) convertir coma decimal si algún día se usa
        return pd.to_numeric(x, errors='coerce')  # Convierte a número
    except:
        return None

