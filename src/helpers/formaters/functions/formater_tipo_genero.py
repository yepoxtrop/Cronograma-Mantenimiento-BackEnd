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

    return list_generos
