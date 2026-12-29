import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Cargo


def format_cargo(path_cargos: str) -> list[Cargo]:
    """
    Crea registros de cargo desde el archivo CSV de cargos.

    Para cada cargo en el archivo:
      - Id: del CSV
      - IdArea: 1 (ADMINISTRATIVO por defecto, no hay columna de área en el CSV)
      - NombreCargo: del CSV
      - DetalleCargo: None
      - TieneHorasExtras: True solo si el nombre contiene palabras de gerencia/administración
      - IdHorario: 1 (el primero por defecto)
      - IdEstado: 1 (activo)
      - CreadoEn: fecha de creación del CSV
      - ActualizadoEn: None

    Recibe la ruta del archivo CSV de cargos (no usa archivos generados).
    """
    list_cargos: list[Cargo] = []

    # Palabras clave para detectar cargos de gerencia o administración
    palabras_gerencia_admin = (
        "GERENCIA", "GERENTE", "DIRECTOR", "ADMINISTRADOR",
        "ADMINISTRATIVO", "ADMINISTRACION", "COORDINADOR",
        "SUPERVISOR", "JEFE", "ASISTENTE GERENCIA",
        "ASISTENTE ADMINISTRATIVO", "ASESOR GERENCIA",
        "ASESOR ADMINISTRATIVO"
    )

    with open(path_cargos, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or not row[0].strip().isdigit():
                continue

            id_cargo = int(row[0])
            nombre_cargo = row[1].strip() if len(row) > 1 else ""

            # Determinar si tiene horas extras según el nombre del cargo
            nombre_upper = nombre_cargo.upper()
            tiene_horas_extras = any(
                palabra in nombre_upper for palabra in palabras_gerencia_admin
            )

            # Fecha de creación (columna 3)
            fecha_creacion = None
            if len(row) > 3 and row[3].strip():
                try:
                    fecha_creacion = datetime.strptime(
                        row[3].strip(), "%Y-%m-%d %H:%M:%S"
                    )
                except ValueError:
                    fecha_creacion = None

            list_cargos.append(
                Cargo(
                    Id=id_cargo,
                    IdArea=1,  # ADMINISTRATIVO por defecto (no hay columna de área en el CSV)
                    NombreCargo=nombre_cargo,
                    DetalleCargo=None,
                    TieneHorasExtras=tiene_horas_extras,
                    IdHorario=1,  # El primero por defecto
                    IdEstado=1,  # Activo
                    CreadoEn=fecha_creacion if fecha_creacion else datetime.now(),
                    ActualizadoEn=None,
                )
            )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Cargo.csv"
    Cargo.write_content(
        path=str(path_nuevo),
        lista_objetos=list_cargos
    )

    return list_cargos
