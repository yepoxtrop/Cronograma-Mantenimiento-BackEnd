from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Area


def format_area(list_empresas: list) -> list[Area]:
    """
    Crea registros de área organizacional asociados a empresas.
    
    Recibe la lista de empresas (generada por format_empresa.py) para
    asociar cada área a su empresa correspondiente.
    
    Crea áreas básicas para cada empresa:
      - Administración
      - Operaciones  
      - Tecnología
      - Talento Humano
    """
    list_areas: list[Area] = []
    contador = 1

    nombres_area = ["Administración", "Operaciones", "Tecnología", "Talento Humano"]
    descripciones = [
        "Área administrativa de la empresa",
        "Área de operaciones y producción",
        "Área de tecnología e innovación",
        "Área de talento humano y bienestar",
    ]

    for empresa in list_empresas:
        empresa_id = getattr(empresa, 'Id', None)
        if not empresa_id:
            continue

        for idx, nombre_area in enumerate(nombres_area):
            list_areas.append(
                Area(
                    Id=contador,
                    IdEmpresa=empresa_id,
                    NombreArea=nombre_area,
                    Descripcion=descripciones[idx],
                    IdEstado=1,
                    CreadoEn=datetime.now(),
                    ActualizadoEn=None,
                )
            )
            contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'Area.csv'
    Area.write_content(
        path=str(path_nuevo),
        lista_objetos=list_areas
    )

    return list_areas
