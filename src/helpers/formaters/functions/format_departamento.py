from pathlib import Path

from ..classes.rh_schema import Departamento


def format_departamento() -> list[Departamento]:
    departamentos = (
        ("05", "ANTIOQUIA"),
        ("08", "ATLÁNTICO"),
        ("11", "BOGOTÁ, D.C."),
        ("13", "BOLÍVAR"),
        ("15", "BOYACÁ"),
        ("17", "CALDAS"),
        ("18", "CAQUETÁ"),
        ("19", "CAUCA"),
        ("20", "CESAR"),
        ("23", "CÓRDOBA"),
        ("25", "CUNDINAMARCA"),
        ("27", "CHOCÓ"),
        ("41", "HUILA"),
        ("44", "LA GUAJIRA"),
        ("47", "MAGDALENA"),
        ("50", "META"),
        ("52", "NARIÑO"),
        ("54", "NORTE DE SANTANDER"),
        ("63", "QUINDIO"),
        ("66", "RISARALDA"),
        ("68", "SANTANDER"),
        ("70", "SUCRE"),
        ("73", "TOLIMA"),
        ("76", "VALLE DEL CAUCA"),
        ("81", "ARAUCA"),
        ("85", "CASANARE"),
        ("86", "PUTUMAYO"),
        ("88", "ARCHIPIÉLAGO DE SAN ANDRÉS, PROVIDENCIA Y SANTA CATALINA"),
        ("91", "AMAZONAS"),
        ("94", "GUAINÍA"),
        ("95", "GUAVIARE"),
        ("97", "VAUPÉS"),
        ("99", "VICHADA"),
    )

    lista_departamentos = [
        Departamento(
            Id=indice,
            NombreDepartamento=nombre,
            IdPais=28,  # Colombia es el país #28 en la lista
        )
        for indice, (codigo, nombre) in enumerate(departamentos, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Departamento.csv"
    Departamento.write_content(
        path=str(path_nuevo),
        lista_objetos=lista_departamentos,
    )
    return lista_departamentos