from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Pais


def format_pais() -> list[Pais]:
    nombres = (
        "Canadá",
        "Estados Unidos",
        "México",
        "Belice",
        "Costa Rica",
        "El Salvador",
        "Guatemala",
        "Honduras",
        "Nicaragua",
        "Panamá",
        "Antigua y Barbuda",
        "Bahamas",
        "Barbados",
        "Cuba",
        "Dominica",
        "Granada",
        "Haití",
        "Jamaica",
        "República Dominicana",
        "Santa Lucía",
        "San Cristóbal y Nieves",
        "San Vicente y las Granadinas",
        "Trinidad y Tobago",
        "Argentina",
        "Bolivia",
        "Brasil",
        "Chile",
        "Colombia",
        "Ecuador",
        "Guyana",
        "Paraguay",
        "Perú",
        "Surinam",
        "Uruguay",
        "Venezuela",
    )

    paises = [
        Pais(
            Id=indice,
            NombrePais=nombre,
        )
        for indice, nombre in enumerate(nombres, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Pais.csv"
    Pais.write_content(
        path=str(path_nuevo),
        lista_objetos=paises,
    )
    return paises