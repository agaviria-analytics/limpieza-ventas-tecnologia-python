# 🧼 Proyecto: Limpieza de Ventas Tecnología (Python + Power BI)

Este proyecto aplica limpieza de datos desde un archivo Excel crudo, transformándolo en datos estructurados listos para análisis en Power BI. Automatiza limpieza de texto, fechas, números y nombres, aplicando buenas prácticas modulares.

---

## 📁 Estructura del Proyecto

```
Practica_ventas_tecnologia/
│
├── limpieza_ventas.py              # Script principal que orquesta todo el flujo
├── limpiar_texto.py                # Función para limpiar campos de texto
├── fechas.py                       # Conversión robusta de fechas
├── numeros.py                      # Conversión de texto a número
├── separar_nombre_apellido.py      # Divide campo NOMBRE COMPLETO en dos
├── ventas_tecnologia_raw.xlsx      # Archivo crudo original (de SAP u otro sistema)
├── archivo_limpio/                 # Carpeta destino de Excel estructurado limpio
├── Análisis_PowerBI/               # Carpeta donde se almacena el .pbix final
├── dashboard.PNG                   # Captura del dashboard final
└── README.md                       # Documentación del flujo completo
```

---

## ⚙️ Funciones Modulares

### `limpiar_texto(x)`
- Convierte a minúsculas
- Elimina tildes (`maría` → `maria`)
- Quita espacios al inicio y al final
- Reemplaza múltiples espacios internos por uno solo  
📍 Archivo: `limpiar_texto.py`

```python
from unidecode import unidecode
import re

def limpiar_texto(x):
    if isinstance(x, str):
        x = x.strip().lower()
        x = unidecode(x)
        x = re.sub(r'\s{2,}', ' ', x)
    return x
```

---

### `convertir_a_numero(x)`
- Elimina separadores de miles (.)
- Convierte coma decimal (,) a punto (.) si aplica
- Devuelve número o NaN  
📍 Archivo: `numeros.py`

```python
import pandas as pd
import re

def convertir_a_numero(x):
    try:
        x = str(x)
        x = x.replace('.', '')
        x = x.replace(',', '.')
        return pd.to_numeric(x, errors='coerce')
    except:
        return None
```

---

### `convertir_fecha(valor)`
- Soporta fechas numéricas tipo Excel (ej: 45210)
- Limpia cadenas extrañas y transforma a datetime  
📍 Archivo: `fechas.py`

```python
import pandas as pd
import re

def convertir_fecha(valor):
    try:
        if isinstance(valor, (int, float)):
            return pd.to_datetime('1899-12-30') + pd.to_timedelta(valor, unit='D')
        elif isinstance(valor, str):
            valor = re.sub(r"[^\d/]", "", valor.strip())
            return pd.to_datetime(valor, dayfirst=True, errors='coerce')
    except:
        return pd.NaT
```

---

### 🧠 Script Principal `limpieza_ventas.py`

1. **Carga de datos desde Excel** (3 hojas: Clientes, Productos, Ventas)
2. **Limpieza de texto**, **fechas**, **números**
3. **Cálculo del total por fila**: `cantidad * precio_unit`
4. **Exportación a Excel con tablas estructuradas** en `archivo_limpio/`

```python
from limpiar_texto import limpiar_texto
from numeros import convertir_a_numero
from fechas import convertir_fecha

...
```

---

## 📊 Power BI

Una vez generado el archivo limpio (`clientes_limpios.xlsx`, `ventas_limpias.xlsx`, etc.), se conecta a Power BI.  
El modelo estrella incluye:

- Tabla de hechos: `ventas`
- Tablas dimensión: `clientes`, `productos`, `calendario`
- Medidas DAX para analizar unidades, ingresos, evolución temporal, etc.

📸 **Dashboard Final**  
![Dashboard Power BI](dashboard.PNG)

---

## ✅ Tips Técnicos

- Usa entornos virtuales (`venv`) por proyecto.
- Modulariza scripts por tipo de limpieza.
- Usa `openpyxl` para exportar a Excel con formato de tabla.
- Controla errores con `try...except`.
- Exporta con `index=False` y luego crea tabla con `Table()` en `openpyxl`.
- Siempre incluye tabla calendario en Power BI.
- Versiónalo en GitHub con README y captura del dashboard.

---

