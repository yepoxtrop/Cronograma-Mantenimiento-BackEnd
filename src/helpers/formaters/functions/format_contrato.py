from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Contrato


def format_contrato(list_personas: list, list_empresas: list) -> list:
    """
    Crea los registros de contrato con datos hardcodeados basados en personas existentes.
    
    Recibe la lista de personas y empresas generadas previamente.
    
    Retorna lista de objetos Contrato y escribe cambios/Contrato.csv.
    """
    if not list_personas or not list_empresas:
        return []

    # Seleccionar algunas personas para crear contratos
    personas_con_contrato = list_personas[:20] if len(list_personas) >= 20 else list_personas

    list_contratos = []
    contador = 1

    for i, persona in enumerate(personas_con_contrato):
        empresa = list_empresas[i % len(list_empresas)]
        
        list_contratos.append(
            Contrato(
                Id=contador,
                IdPersona=persona.Id,
                IdEmpresa=empresa.Id,
                IdPlantillaVersion=1,
                IdCargo=1,  # Primer cargo
                IdHorario=1,  # Primer horario
                NumeroContrato=f"CT-{contador:04d}",
                FechaInicio=datetime(2020, 1, 15),
                FechaFin=None,
                FechaFirma=datetime(2020, 1, 10),
                Observacion=f"Contrato de {persona.Nombre or 'empleado'}",
                IdEstado=1,  # Activo
                CreadoEn=datetime(2020, 1, 10),
                ActualizadoEn=None,
            )
        )
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Contrato.csv"
    Contrato.write_content(
        path=str(path_nuevo),
        lista_objetos=list_contratos
    )

    return list_contratos
