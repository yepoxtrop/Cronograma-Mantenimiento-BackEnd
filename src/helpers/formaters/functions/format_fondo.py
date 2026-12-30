import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Fondo


def format_fondo(path_fondos_pensiones: str, path_fondos_cesantias: str = None) -> list:
    """
    Crea los registros de fondo desde los archivos CSV de fondos_pensiones.csv
    y fondos_cesantias.csv.
    
    Columnas esperadas en fondos_pensiones.csv:
      id, nombre, nit, tipo_fondo, telefono1, telefono2, correo, contacto, ...
    
    Retorna lista de objetos Fondo y escribe cambios/Fondo.csv.
    """
    list_fondos = []

    def procesar_archivo(path_archivo):
        with open(path_archivo, "r", encoding="utf-8") as file:
            reader = csv.reader(file, delimiter=",")
            for cont, row in enumerate(reader, start=1):
                if not row or not row[0].strip():
                    continue

                id_fondo = int(row[0])
                nombre_fondo = row[1].strip() if len(row) > 1 else ""
                nit = row[2].strip() if len(row) > 2 else ""
                tipo_fondo = row[3].strip() if len(row) > 3 else ""
                telefono1 = row[4].strip() if len(row) > 4 else ""
                telefono2 = row[5].strip() if len(row) > 5 else ""
                correo = row[6].strip() if len(row) > 6 else ""
                contacto = row[7].strip() if len(row) > 7 else ""

                list_fondos.append(
                    Fondo(
                        Id=id_fondo,
                        NombreFondo=nombre_fondo,
                        NIT=nit,
                        TipoFondo=tipo_fondo,
                        Telefono1=telefono1,
                        Telefono2=telefono2,
                        Correo=correo,
                        Contacto=contacto,
                        CreadoEn=datetime.now(),
                        ActualizadoEn=None,
                    )
                )

    procesar_archivo(path_fondos_pensiones)
    if path_fondos_cesantias:
        try:
            procesar_archivo(path_fondos_cesantias)
        except FileNotFoundError:
            pass  # Si no existe el archivo de cesantias, continuar solo con pensiones

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Fondo.csv"
    Fondo.write_content(
        path=str(path_nuevo),
        lista_objetos=list_fondos
    )

    return list_fondos
