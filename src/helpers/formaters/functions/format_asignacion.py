from datetime import datetime
from pathlib import Path
import csv


def format_fecha(value: str | None) -> datetime | None:
    if value is None or not value.strip():
        return None
    value = value.strip()
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def formatear_tecnico(list_personas: list, nombre_deduccion: str | None) -> int | None:
    """Busca el ID de una persona por nombre en la lista de personas."""
    id_persona = None

    if nombre_deduccion is None:
        return None

    nombre_deduccion = " ".join(nombre_deduccion.title().split())

    for persona in list_personas:
        nombre_completo = " ".join(
            parte.strip()
            for parte in (
                persona.get("PrimerNombre", ""),
                persona.get("SegundoNombre", ""),
                persona.get("PrimerApellido", ""),
                persona.get("SegundoApellido", ""),
            )
            if parte and parte.strip()
        ).title()

        for vocal in (('á', 'a'), ('é', 'e'), ('í', 'i'), ('ó', 'o'), ('ú', 'u')):
            nombre_deduccion = nombre_deduccion.replace(vocal[0], vocal[1])
            nombre_deduccion = nombre_deduccion.replace(vocal[0].upper(), vocal[1].upper())

        if nombre_deduccion == nombre_completo:
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Juan Acosta' and nombre_completo == 'JUAN DAVID ACOSTA JIMENEZ'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Yohan Cardenas' and nombre_completo == 'YOHAN ALEXIS CARDENAS MILLAN'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Angie Lorena Aguirre' and nombre_completo == 'Anyie Lorena Aguirre Aguirre'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Cesar Barreto' and nombre_completo == 'CESAR AUGUSTO MERIZALDE BARRETO'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Daniel Pinilla' and nombre_completo == 'DANIEL ALBERTO PINILLA VELANDIA'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'David Alejandro Claros Pena' and nombre_completo == 'David Alejandro Claros Peña'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Edwin Gomez' and nombre_completo == 'EDWIN GOMEZ BRAVO'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Eider Mora' and nombre_completo == 'EIDER MORA HUERFANO'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Felipe Gonzalez' and nombre_completo == 'BRAYAN FELIPE GONZALEZ CAMACHO'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Johan Gonzalez' and nombre_completo == 'JOHAN ANDRE GONZALEZ RINCON'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Jose Luis Pineros Barreto' and nombre_completo == 'Jose Luis Piñeros Barreto'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Juan Acosta' and nombre_completo == 'JUAN DAVID ACOSTA JIMENEZ'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Juan David Acosta' and nombre_completo == 'JUAN DAVID ACOSTA JIMENEZ'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Norbey Quiñones' and nombre_completo == 'NORBEY ESTIBEN QUIÑONES PAEZ'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Miguel Duran' and nombre_completo == 'MIGUEL ANGEL DURAN LIEVANO'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Victor Manuel Escobar' and nombre_completo == 'Victor Manuel Escobar Gonzalez'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Yohan Cardenas' and nombre_completo == 'YOHAN ALEXIS CARDENAS MILLAN'.title():
            id_persona = persona["Id"]
        elif nombre_deduccion == 'Valentina Parra Vargas' and nombre_completo == 'VALENTINA PARRA VARGAS'.title():
            id_persona = persona["Id"]

    return id_persona


def format_asignacion(path: str, list_personas: list, list_estado_asignacion: list = None) -> list:
    """
    Crea los registros de asignación desde el archivo CSV de asignaciones.
    
    Recibe la ruta del archivo de asignaciones, la lista de personas generadas previamente y la lista de estados de asignación.
    
    Retorna lista de diccionarios y escribe cambios/Asignacion.csv.
    """
    # Mapeo simple de estado del CSV a id de ESTADO_ASIGNACION
    estado_por_defecto = 1  # ASIGNADO
    estado_map = {}
    if list_estado_asignacion:
        for e in list_estado_asignacion:
            nombre = e.get("Nombre", "").upper().strip() if isinstance(e, dict) else ""
            if nombre == "ASIGNADO":
                estado_map["ACTIVO"] = e["Id"]
            elif nombre == "DESASIGNADO":
                estado_map["INACTIVA"] = e["Id"]
            elif nombre == "PENDIENTE POR ACEPTACION":
                estado_map["PENDIENTE"] = e["Id"]

    asignaciones: list = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:

            if not row or not row[0].strip().isdigit():
                continue

            fecha_asignacion = format_fecha(row[16])
            estado_raw = row[2].strip().upper() if len(row) > 2 else ""
            estado_asignacion_id = estado_map.get(estado_raw, estado_por_defecto)

            # Obtener empleado_id y tecnico_id
            empleado_id = int(row[1]) if len(row) > 1 and row[1].strip() else 0
            tecnico_id = formatear_tecnico(list_personas, row[12]) if len(row) > 12 else None
            sede_id = int(row[7]) if len(row) > 7 and row[7].strip() else 0
            acta = row[14] if len(row) > 14 else ""
            observacion = row[18].strip() if len(row) > 18 else ""

            asignaciones.append({
                "Id": int(row[0]),
                "Codigo": f"ASIG{int(row[0])}",
                "FechaAsignacion": fecha_asignacion,
                "FechaEntrega": fecha_asignacion,
                "FechaAceptacion": None,
                "Acta": acta,
                "EmpleadoId": empleado_id,
                "SedeId": sede_id,
                "TecnicoId": tecnico_id,
                "EstadoAsignacionId": estado_asignacion_id,
                "Observacion": observacion,
                "CreadoEn": fecha_asignacion,
            })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'Asignacion.csv'
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if asignaciones:
            escritor = csv.DictWriter(libro, fieldnames=list(asignaciones[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(asignaciones)

    return asignaciones
