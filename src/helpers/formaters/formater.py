import os

from pathlib import Path
from .functions import (
    format_estado_civil,
    format_estado_rh,
    format_tipo_genero,
    format_tipo_identificacion,
    formater_persona
)

# Validacion de ruta
ruta = Path(__file__).resolve()
ruta_modificada = Path(ruta.parent.parent)/'export_old'/'Export'
if not ruta_modificada.exists():
    raise FileNotFoundError(
        f"[ERROR]: No existe la ruta: {ruta_modificada}\n"
        "Verifique si ejecutó el helpser o si la ruta existe"
    )

dict_files = {}
for elemento in ruta_modificada.glob("*.csv"):
    if elemento.is_file():
        dict_files[elemento.stem] = elemento.resolve()

# Ajuste Rh 
TIPO_IDENTIFICACION = format_tipo_identificacion(
    path_terceros=str(dict_files['terceros'])
)
TIPO_GENERO = format_tipo_genero()
TIPO_ESTADO_RH = format_estado_rh()
TIPO_ESTADO_CIVIL = format_estado_civil()
PERSONA = formater_persona(
    path_terceros=str(dict_files['terceros']),
    path_terceros_empleados=str(dict_files['terceros_empleados']),
    path_empleados=str(dict_files['empleados']),
    list_genero=TIPO_GENERO,
    list_tipo_doc=TIPO_IDENTIFICACION,
    list_civil=TIPO_ESTADO_CIVIL,
    list_estado=TIPO_ESTADO_RH
)

for element in PERSONA:
    print(element)


# Ajuste Inventario

# marcas = format_marca(path=dict_files['activos'])
# modelos = format_modelo(path=dict_files['activos'], list_marcas=marcas)
# estado_activo = format_estado_activo(path=dict_files['estados_activos'])
# tipos_activos = format_tipo_activo(path=dict_files['tipos_activos'])

# sedes = format_sede(path=dict_files['sedes'])
# activos = format_activo(
#     path=dict_files['activos'],
#     lis_marcas=marcas,
#     list_modelos=modelos,
#     list_estados=estado_activo,
#     list_tipos=tipos_activos,
# )

# asignaciones = format_asignacion(
#     path_asignaciones=dict_files['asignaciones'],
#     path_detalles=dict_files['detalles'],
# )

# personas = format_persona(
#     path_terceros=dict_files['terceros'],
#     path_empleados=dict_files['empleados'],
#     path_terceros_empleados=dict_files['terceros_empleados'],
# )


# nueva_mod = ruta.parent
# final_mod = Path(nueva_mod) / 'changes'
# if not final_mod.exists():
#     os.makedirs(Path(nueva_mod) / 'changes')

# write_tipo_activo(path=Path(final_mod)/'tipo_activo.csv', list_tipo_activo=tipos_activos)