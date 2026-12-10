import csv

from ..classes import Persona


def format_persona(
    path_terceros: str,
    path_empleados: str,
    path_terceros_empleados: str,
) -> list[Persona]:
    # El export no trae encabezado y usa coma como delimitador.
    # terceros_empleados: 0 empleado_id, 1 tercero_id.
    id_empleado_por_tercero: dict[str, int] = {}
    with open(path_terceros_empleados, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or len(row) < 2:
                continue
            empleado_id = row[0].strip()
            tercero_id = row[1].strip()
            if empleado_id.isdigit() and tercero_id:
                id_empleado_por_tercero[tercero_id] = int(empleado_id)

    # empleados: 0 id, 1 tipo_empleado_id, 2 proyecto_id, 3 sede_id,
    #            4 cargo_id, 5 area_id, 9 estado, 29 empleado_id (tercero).
    roles_por_empleado: dict[str, list[list[str | bool]]] = {}
    with open(path_empleados, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or len(row) < 10:
                continue
            id_empleado = row[0].strip()
            rol: list[str | bool] = [
                row[0].strip(),
                row[1].strip(),
                row[2].strip(),
                row[3].strip(),
                row[4].strip(),
                row[5].strip(),
                row[9].strip().lower() == "true",
                row[29].strip() if len(row) > 29 else "",
            ]
            roles_por_empleado.setdefault(id_empleado, []).append(rol)

    # terceros: 0 id, 2 documento, 3 nombres, 4 apellidos, 5 celular,
    #           6 telefono, 22 direccion.
    personas: list[Persona] = []
    with open(path_terceros, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or len(row) < 5 or not row[0].strip().isdigit():
                continue

            tercero_id = row[0].strip()
            id_empleado = id_empleado_por_tercero.get(tercero_id)
            persona = Persona(
                id=int(tercero_id),
                documento=row[2].strip(),
                nombres=row[3].strip(),
                apellidos=row[4].strip(),
                celular=(row[5].strip() or None) if len(row) > 5 else None,
                telefono=(row[6].strip() or None) if len(row) > 6 else None,
                direccion=row[22].strip() if len(row) > 22 else "",
                foto="",
                tercero_empleado_id=id_empleado,
            )
            if id_empleado is not None:
                persona.list_roles.extend(
                    roles_por_empleado.get(str(id_empleado), [])
                )
            personas.append(persona)

    return personas
