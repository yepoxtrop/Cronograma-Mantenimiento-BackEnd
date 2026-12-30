from datetime import datetime
from pathlib import Path
import csv


def format_cuenta_cobro(list_contratos: list) -> list:
    """
    Crea los registros de cuenta de cobro con datos hardcodeados.
    
    Recibe la lista de contratos generados previamente.
    
    Retorna lista de diccionarios y escribe cambios/CuentaCobro.csv.
    """
    if not list_contratos:
        return []

    list_cuentas = []
    contador = 1

    for i, contrato in enumerate(list_contratos[:10]):
        list_cuentas.append({
            "Id": contador,
            "IdContrato": contrato["Id"],
            "NumeroCuentaCobro": f"CC-{contador:04d}",
            "PeriodoInicio": "2020-01-01",
            "PeriodoFin": "2020-12-31",
            "TipoCuentaCobro": "Nómina",
            "GeneradaPorEmpresa": True,
            "FechaRadicacion": datetime(2020, 2, 1),
            "FechaAprobacion": datetime(2020, 2, 15),
            "FechaPago": datetime(2020, 2, 20),
            "ValorBruto": 5000000,
            "Descuentos": 500000,
            "ValorNeto": 4500000,
            "Observacion": "Cuenta de cobro nómina mensual",
            "IdEstado": 1,
            "CreadoEn": datetime(2020, 2, 1),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "CuentaCobro.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_cuentas:
            escritor = csv.DictWriter(libro, fieldnames=list(list_cuentas[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_cuentas)

    return list_cuentas
