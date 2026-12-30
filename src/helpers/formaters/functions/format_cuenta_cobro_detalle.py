from datetime import datetime
from pathlib import Path
import csv


def format_cuenta_cobro_detalle(list_cuentas_cobro: list) -> list:
    """
    Crea los registros de detalle de cuenta de cobro con datos hardcodeados.
    
    Recibe la lista de cuentas de cobro generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/CuentaCobroDetalle.csv.
    """
    if not list_cuentas_cobro:
        return []

    list_detalles = []
    contador = 1

    for i, cuenta in enumerate(list_cuentas_cobro[:5]):
        list_detalles.append({
            "Id": contador,
            "IdCuentaCobro": cuenta["Id"],
            "Concepto": "Salario base",
            "Cantidad": 1,
            "ValorUnitario": 5000000,
            "ValorTotal": 5000000,
            "Observacion": "Salario base mensual",
            "CreadoEn": datetime(2020, 2, 1),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "CuentaCobroDetalle.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_detalles:
            escritor = csv.DictWriter(libro, fieldnames=list(list_detalles[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_detalles)

    return list_detalles
