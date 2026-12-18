from ..classes.rh_schema import EstadoCivil


def format_estado_civil() -> list[EstadoCivil]:
    descripciones = (
        "Soltero(a)",
        "Casado(a)",
        "Unión Libre",
        "Divorciado(a)",
        "Viudo(a)",
        "No especificado"
    )
    return [EstadoCivil(Descripcion=descripcion) for descripcion in descripciones]