from datetime import datetime
from pathlib import Path
import csv


def format_arl() -> list:
    """
    Crea los registros de ARL (Administradoras de Riesgos Laborales) con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/ARL.csv.
    """
    arls = [
        (1, "POSITIVA", "800.102.345", "3001234567", "3001234568", "contacto@positiva.com", "Juan Pérez", 15.5),
        (2, "SURA", "800.088.702", "3001234569", "3001234570", "contacto@sura.com", "María Gómez", 14.8),
        (3, "COLMUTUAL", "890.102.345", "3001234571", "3001234572", "contacto@colmutual.com", "Carlos Ruiz", 16.2),
        (4, "ALIANZAS", "830.113.831", "3001234573", "3001234574", "contacto@alianzas.com", "Ana López", 14.5),
        (5, "SIN DEFINIR", "No aplica", None, None, None, None, None),
    ]

    list_arls = []
    for id_arl, nombre, nit, tel1, tel2, correo, contacto, riesgo in arls:
        list_arls.append({
            "Id": id_arl,
            "NombreARL": nombre,
            "NIT": nit,
            "Telefono1": tel1,
            "Telefono2": tel2,
            "Correo": correo,
            "Contacto": contacto,
            "PorcentajeRiesgo": riesgo,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "ARL.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_arls:
            escritor = csv.DictWriter(libro, fieldnames=list(list_arls[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_arls)

    return list_arls
