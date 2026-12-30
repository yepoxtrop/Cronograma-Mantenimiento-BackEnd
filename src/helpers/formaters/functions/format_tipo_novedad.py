from datetime import datetime
from pathlib import Path
import csv


def format_tipo_novedad() -> list:
    """
    Crea los registros de tipos de novedad con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/TipoNovedad.csv.
    """
    tipos_novedad = [
        (1, "INCAPACIDAD", "Incapacidad médica", True, True),
        (2, "VACACIONES", "Vacaciones remuneradas", True, True),
        (3, "LICENCIA_MATERNIDAD", "Licencia de maternidad", True, True),
        (5, "LICENCIA_PATERNIDAD", "Licencia de paternidad", True, True),
        (5, "LICENCIA_SIN_REMUNERACION", "Licencia sin remuneración", True, False),
        (6, "LICENCIA_DUELO", "Licencia por duelo", True, True),
        (7, "LICENCIA_ESTUDIO", "Licencia por estudios", True, True),
        (8, "OTRA", "Otra novedad", True, True),
    ]

    list_tipos = []
    for id_tipo, nombre, descripcion, afecta_pago, requiere_soporte in tipos_novedad:
        list_tipos.append({
            "Id": id_tipo,
            "NombreTipoNovedad": nombre,
            "Descripcion": descripcion,
            "AfectaPago": afecta_pago,
            "RequiereSoporte": requiere_soporte,
            "IdEstado": 1,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoNovedad.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_tipos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_tipos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_tipos)

    return list_tipos
