from unidecode import unidecode
import re

def limpiar_texto(x):
    if isinstance(x, str):
        x=x.strip().lower()             # quita espacios al inicio y final + minúsculas
        x=unidecode(x)                  # elimina tildes (maría → maria)
        #x=re.sub(r'\s','',x)           # elimina todos los espacios internos
        x = re.sub(r'\s{2,}', ' ', x)  # Reemplaza múltiples espacios internos por uno solo
    return x    