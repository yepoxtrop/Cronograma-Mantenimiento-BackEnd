from ..classes.rh_schema import Genero


def format_tipo_genero() -> list[Genero]:
    descripciones = (
        "Masculino",
        "Femenino",
        "No Binario",
        "No especificado",
    )
    return [Genero(Descripcion=descripcion) for descripcion in descripciones]
