from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import PersonaArchivos


def format_persona_archivo(list_personas: list) -> list[PersonaArchivos]:
    """
    Genera un archivo de foto por cada persona.
    
    Para cada persona en la lista crea un registro con:
      - TipoArchivo: Foto
      - NombreArchivo: [numero_documento].png
      - RutaArchivo: /home/pictures/rh/[numero_documento].png
      - IdEstado: 1
    
    Recibe la lista de objetos Persona (no lee archivos CSV).
    """
    list_persona_archivos: list[PersonaArchivos] = []
    contador = 1

    for persona in list_personas:
        nombre_archivo = f"{persona.NumeroDocumento}.png"
        ruta_archivo = f"/home/pictures/rh/{nombre_archivo}"

        list_persona_archivos.append(
            PersonaArchivos(
                Id=contador,
                IdPersona=persona.Id,
                TipoArchivo="Foto",
                NombreArchivo=nombre_archivo,
                RutaArchivo=ruta_archivo,
                FechaCarga=datetime.now(),
                IdEstado=1,
                CreadoEn=datetime.now(),
                ActualizadoEn=None,
            )
        )
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'PersonaArchivos.csv'
    PersonaArchivos.write_content(
        path=str(path_nuevo),
        lista_objetos=list_persona_archivos
    )

    return list_persona_archivos
