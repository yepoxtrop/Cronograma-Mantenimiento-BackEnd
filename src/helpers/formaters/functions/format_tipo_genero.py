from pathlib import Path

from ..classes.rh_schema import Genero


def format_tipo_genero() -> list[Genero]:
    generos = (
        "Masculino",
        "Femenino",
        "No Binario",
        "No especificado",
    )

    list_generos: list[Genero] = []
    for cont, descripcion in enumerate(generos, start=1):
        list_generos.append(Genero(Id=cont, Descripcion=descripcion))

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Genero.csv"
    Genero.write_content(
        path=path_nuevo,
        lista_objetos=list_generos,
    )
    return list_generos
