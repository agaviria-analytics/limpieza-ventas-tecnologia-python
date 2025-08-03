# ------------------- LIBRERÍAS Y FUNCIONES -------------------
import pandas as pd
from limpiar_texto import limpiar_texto
from openpyxl import load_workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter
from fechas import convertir_fecha
from numeros import convertir_a_numero


#from limpieza_utils import convertir_fecha
#from limpieza_utils import convertir_a_numero

# ------------------- CARGA DE DATOS -------------------
archivo = "ventas_tecnologia_raw.xlsx"
df_clientes = pd.read_excel(archivo, sheet_name='Clientes')
df_productos = pd.read_excel(archivo, sheet_name='Productos')
df_ventas = pd.read_excel(archivo, sheet_name='Ventas',dtype=str)

# ------------------- LIMPIEZA DE TEXTO -------------------
df_clientes[['Nombre', 'Ciudad']] = df_clientes[['Nombre', 'Ciudad']].applymap(limpiar_texto)
df_productos[['Producto', 'Categoría']] = df_productos[['Producto', 'Categoría']].applymap(limpiar_texto)


# ------------------- SEPARAR NOMBRE Y APELLIDO -------------------
# df_clientes[['NOMBRE_PERS', 'APELLIDO_PERS']] = df_clientes['Nombre'].apply(
#     lambda x: pd.Series(separar_nombre_apellido(x))
# )

# ------------------- LIMPIEZA DE NÚMEROS Y FECHAS -------------------
# df_ventas[['PRECIO_UNIT', 'TOTAL']] = df_ventas[['PRECIO_UNIT', 'TOTAL']].applymap(convertir_a_numero)
df_ventas['FECHA'] = df_ventas['FECHA'].apply(convertir_fecha)
# df_ventas['CANTIDAD'] = df_ventas['CANTIDAD'].fillna(0)
# df_ventas['TOTAL'] = df_ventas['CANTIDAD'] * df_ventas['PRECIO_UNIT']

# 2. Convertir a número las columnas necesarias
df_ventas['PRECIO_UNIT'] = df_ventas['PRECIO_UNIT'].apply(convertir_a_numero).fillna(0)
df_ventas['TOTAL'] = df_ventas['TOTAL'].apply(convertir_a_numero).fillna(0)
df_ventas['CANTIDAD'] = df_ventas['CANTIDAD'].apply(convertir_a_numero).fillna(0)

# 3. Calcular nuevamente el total
df_ventas['TOTAL'] = df_ventas['CANTIDAD'] * df_ventas['PRECIO_UNIT']

# ------------------- EXPORTACIÓN A EXCEL CON TABLAS -------------------
# def convertir_a_tabla_excel(ruta_archivo, nombre_tabla):
#     wb = load_workbook(ruta_archivo)
#     ws = wb.active
#     max_row = ws.max_row
#     max_col = ws.max_column
#     rango = f"A1:{get_column_letter(max_col)}{max_row}"
#     tabla = Table(displayName=nombre_tabla, ref=rango)
#     estilo = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True)
#     tabla.tableStyleInfo = estilo
#     ws.add_table(tabla)
#     wb.save(ruta_archivo)
#     print(f"✅ Tabla '{nombre_tabla}' creada en {ruta_archivo}")

# # Guardar y convertir a tabla estructurada
# df_clientes.to_excel("archivo_limpio/clientes_limpios.xlsx", index=False)
# df_productos.to_excel("archivo_limpio/productos_limpios.xlsx", index=False)
# df_ventas.to_excel("archivo_limpio/ventas_limpias.xlsx", index=False)

# convertir_a_tabla_excel("archivo_limpio/clientes_limpios.xlsx", "Clientes")
# convertir_a_tabla_excel("archivo_limpio/productos_limpios.xlsx", "Productos")
# convertir_a_tabla_excel("archivo_limpio/ventas_limpias.xlsx", "Ventas")

# ------------------- UNIFICAR NOMBRES DE COLUMNAS -------------------
df_clientes.columns = df_clientes.columns.str.upper().str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8')
df_productos.columns = df_productos.columns.str.upper().str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8')
df_ventas.columns = df_ventas.columns.str.upper()

df_clientes['CIUDAD']=df_clientes['CIUDAD'].replace('barranqui','barranquilla')

# 1. Exportar los 3 DataFrames a un solo archivo Excel
ruta_unificada = "archivo_limpio/ventas_tecnologia_limpio.xlsx"

with pd.ExcelWriter(ruta_unificada, engine="openpyxl") as writer:
    df_clientes.to_excel(writer, sheet_name="Clientes", index=False)
    df_productos.to_excel(writer, sheet_name="Productos", index=False)
    df_ventas.to_excel(writer, sheet_name="Ventas", index=False)

# # 2. Función para convertir hoja en tabla estructurada
def convertir_a_tabla_hoja(nombre_archivo, nombre_hoja, nombre_tabla):
    wb = load_workbook(nombre_archivo)
    ws = wb[nombre_hoja]
    max_row = ws.max_row
    max_col = ws.max_column
    rango = f"A1:{get_column_letter(max_col)}{max_row}"

    tabla = Table(displayName=nombre_tabla, ref=rango)
    estilo = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True)
    tabla.tableStyleInfo = estilo
    ws.add_table(tabla)
    wb.save(nombre_archivo)
    print(f"✅ Hoja '{nombre_hoja}' convertida a tabla '{nombre_tabla}'")

# # 3. Aplicar tabla estructurada a cada hoja
convertir_a_tabla_hoja(ruta_unificada, "Clientes", "Clientes")
convertir_a_tabla_hoja(ruta_unificada, "Productos", "Productos")
convertir_a_tabla_hoja(ruta_unificada, "Ventas", "Ventas")


#Print
print(df_ventas[['FECHA']])
print(df_ventas[df_ventas['FECHA'].isna()])
print(df_ventas.head(15))
print(df_clientes.head(15))
# print(df_ventas.info())
# print(df_ventas.columns)
#print(df_clientes.columns)
# print(df_productos.columns)