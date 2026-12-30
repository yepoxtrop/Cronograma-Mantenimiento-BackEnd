from datetime import datetime
from pathlib import Path
import csv


def format_cargo(path_cargos: str) -> list:
    """
    Crea los registros de cargo desde el archivo CSV de cargos.
    
    Columnas esperadas en cargos.csv:
      id, nombre, vacio, created_at, updated_at
    
    Retorna lista de diccionarios y escribe cambios/Cargo.csv.
    """
    list_cargos = []

    with open(path_cargos, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or not row[0].strip():
                continue

            id_cargo = int(row[0])
            nombre_cargo = row[1].strip() if len(row) > 1 else ""

            # Determinar si tiene horas extras según el nombre del cargo
            nombre_upper = nombre_cargo.upper()
            tiene_horas_extras = any(
                palabra in nombre_upper for palabra in (
                    "GERENCIA", "GERENTE", "DIRECTOR", "ADMINISTRADOR",
                    "ADMINISTRATIVO", "ADMINISTRACION", "COORDINADOR",
                    "SUPERVISOR", "JEFE", "ASISTENTE GERENCIA",
                    "ASISTENTE ADMINISTRATIVO", "ASESOR GERENCIA",
                    "ASESOR ADMINISTRATIVO"
                )
            )

            list_cargos.append({
                "Id": id_cargo,
                "IdArea": 1,  # ADMINISTRATIVO por defecto (no hay columna de área en el CSV)
                "NombreCargo": nombre_cargo,
                "DetalleCargo": None,
                "TieneHorasExtras": tiene_horas_extras,
                "IdHorario": 1,  # Primer horario por defecto
                "IdEstado": 1,  # Activo
                "CreadoEn": datetime.now(),
                "ActualizadoEn": None,
            })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Cargo.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_cargos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_cargos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_cargos)

    return list_cargos
