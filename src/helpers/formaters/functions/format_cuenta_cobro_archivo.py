from datetime import datetime
from pathlib import Path
import csv


def format_cuenta_cobro_archivo(list_cuentas_cobro: list) -> list:
    """
    Crea los registros de archivo de cuenta de cobro con datos hardcodeados.
    
    Recibe la lista de cuentas de cobro generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/CuentaCobroArchivo.csv.
    """
    if not list_cuentas_cobro:
        return []

    list_archivos = []
    contador = 1

    for i, cuenta in enumerate(list_cuentas_cobro[:5]):
        list_archivos.append({
            "Id": contador,
            "IdCuentaCobro": cuenta["Id"],
            "NombreArchivo": f"soporte_{cuenta['NumeroCuentaCobro']}.pdf",
            "RutaArchivo": f"/documentos/cuentas_cobro/{cuenta['NumeroCuentaCobro']}.pdf",
            "TipoArchivo": "PDF",
            "FechaCarga": datetime(2020, 2, 5),
            "IdPersonaResponsable": None,
            "CreadoEn": datetime(2020, 2, 5),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "CuentaCobroArchivo.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_archivos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_archivos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_archivos)

    return list_archivos
