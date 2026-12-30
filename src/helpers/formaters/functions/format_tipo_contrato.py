from datetime import datetime
from pathlib import Path
import csv


def format_tipo_contrato() -> list:
    """
    Crea los registros de tipos de contrato con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/TipoContrato.csv.
    """
    tipos_contrato = [
        (1, "Término Indefinido", "Contrato de trabajo a término indefinido"),
        (2, "Término Fijo", "Contrato de trabajo a término fijo"),
        (3, "Obra o Labor", "Contrato de obra o labor"),
        (4, "Aprendizaje", "Contrato de aprendizaje"),
        (5, "Prestación de Servicios", "Contrato de prestación de servicios"),
        (6, "Occasional", "Contrato ocasional"),
    ]

    list_tipos = []
    for id_tipo, nombre, descripcion in tipos_contrato:
        list_tipos.append({
            "Id": id_tipo,
            "Nombre": nombre,
            "Descripcion": descripcion,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoContrato.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_tipos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_tipos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_tipos)

    return list_tipos
