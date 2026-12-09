import csv

from ..classes import Persona


def format_persona(
    path_terceros: str,
    path_empleados: str,
    path_terceros_empleados: str,
) -> list[Persona]:
    id_empleado_por_tercero: dict[str, int] = {}
    with open(path_terceros_empleados, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        for row in reader:
            id_empleado_por_tercero[row["tercero_id"]] = int(row["id"])

    roles_por_empleado: dict[str, list[list[str | bool]]] = {}
    with open(path_empleados, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=",")
        for row in reader:
            id_empleado = row["empleado_id"]
            rol: list[str | bool] = [
                row["id"],
                row["tipo_empleado_id"],
                row["proyecto_id"],
                row["sede_id"],
                row["cargo_id"],
                row["area_id"],
                True if row["estado"].strip().lower() == "t" else False,
                id_empleado,
            ]
            roles_por_empleado.setdefault(id_empleado, []).append(rol)

    personas: list[Persona] = []
    with open(path_terceros, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        for row in reader:
            tercero_id = row["id"]
            id_empleado = id_empleado_por_tercero.get(tercero_id)
            persona = Persona(
                id=int(tercero_id),
                documento=row["documento"],
                nombres=row["nombres"],
                apellidos=row["apellidos"],
                celular=(row["celular"] or "").strip() or None,
                telefono=(row["telefono"] or "").strip() or None,
                direccion=row["direccion"],
                foto=row["foto"],
                tercero_empleado_id=id_empleado,
            )
            if id_empleado is not None:
                persona.list_roles.extend(
                    roles_por_empleado.get(str(id_empleado), [])
                )
            personas.append(persona)

    return personas
