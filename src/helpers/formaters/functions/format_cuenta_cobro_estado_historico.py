from datetime import datetime
from pathlib import Path
import csv


def format_cuenta_cobro_estado_historico(list_cuentas_cobro: list) -> list:
    """
    Crea los registros de histórico de estado de cuenta de cobro con datos hardcodeados.
    
    Recibe la lista de cuentas de cobro generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/CuentaCobroEstadoHistorico.csv.
    """
    if not list_cuentas_cobro:
        return []

    list_historial = []
    contador = 1

    for i, cuenta in enumerate(list_cuentas_cobro[:5]):
        list_historial.append({
            "Id": contador,
            "IdCuentaCobro": cuenta["Id"],
            "IdEstado": 1,
            "FechaCambio": datetime(2020, 2, 1),
            "IdPersonaResponsable": None,
            "Observacion": "Estado inicial de cuenta de cobro",
            "CreadoEn": datetime(2020, 2, 1),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "CuentaCobroEstadoHistorico.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_historial:
            escritor = csv.DictWriter(libro, fieldnames=list(list_historial[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_historial)

    return list_historial
