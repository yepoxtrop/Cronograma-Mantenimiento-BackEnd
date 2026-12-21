from pathlib import Path

from ..classes.rh_schema import EstadoCivil


def format_estado_civil() -> list[EstadoCivil]:
    descripciones = (
        "Soltero(a)",
        "Casado(a)",
        "Unión Libre",
        "Divorciado(a)",
        "Viudo(a)",
        "No especificado",
    )

    list_estados_civiles: list[EstadoCivil] = []
    for cont, descripcion in enumerate(descripciones, start=1):
        list_estados_civiles.append(
            EstadoCivil(Id=cont, Descripcion=descripcion)
        )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "EstadoCivil.csv"
    EstadoCivil.write_content(
        path=path_nuevo,
        lista_objetos=list_estados_civiles,
    )
    return list_estados_civiles