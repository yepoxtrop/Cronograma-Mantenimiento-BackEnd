import csv
from datetime import datetime
from pathlib import Path


def format_persona(
    path_terceros: str,
    path_terceros_empleados: str,
    path_empleados: str,
    list_genero: list,
    list_tipo_doc: list,
    list_estado: list,
    list_civil: list,
) -> list:
    """
    Formatea el archivo de terceros con datos hardcodeados.
    
    Recibe la ruta de los archivos de terceros, empleados y terceros_empleados,
    así como las listas de catálogos generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/Persona.csv.
    """
    list_personas: list = []

    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            id_empleado = None
            estado_empleado = None

            # Busca Id empleado
            with open(path_terceros_empleados, 'r', encoding='utf-8') as file2:
                reader2 = csv.reader(file2, delimiter=',')
                for row2 in reader2:
                    if row2[1] == row[0]:
                        id_empleado = row2[0]
                        break

            # Busca estado de empleado
            if id_empleado is not None:
                with open(path_empleados, 'r', encoding='utf-8') as file3:
                    reader3 = csv.reader(file3, delimiter=',')
                    for row3 in reader3:
                        if id_empleado == row3[30]:
                            estado_empleado = row3[9]
                            break

            id_documento = None
            row[1] = 'Particular' if row[1] == '' else row[1]
            # Selecciona el id del tipo de documento
            for documento in list_tipo_doc:
                descripciones_por_codigo = {
                    "CC": "Cedula Ciudadania",
                    "CE": "Cedula Extranjeria",
                    "TI": "Tarjeta Identidad",
                }
                if row[1] in descripciones_por_codigo:
                    if descripciones_por_codigo[row[1]] == documento["Descripcion"]:
                        id_documento = documento["Id"]
                elif row[1] == documento["Descripcion"]:
                    id_documento = documento["Id"]
            
            # Si no se encontró el tipo de documento, usar 1 por defecto
            if id_documento is None:
                id_documento = 1

            nombres = row[3].split(' ')
            apellidos = row[4].split(' ')

            id_genero = 1
            for genero in list_genero:
                # No existe campo, se busca el no definido
                if genero["Descripcion"] == 'No especificado':
                    id_genero = genero["Id"]

            id_estado_civil = 1
            for estado_civil in list_civil:
                # No existe campo, se busca el no definido
                if estado_civil["Descripcion"] == 'No especificado':
                    id_estado_civil = estado_civil["Id"]

            list_personas.append({
                "Id": int(row[0]),
                "IdTipoDocumento": int(id_documento),
                "NumeroDocumento": row[2],
                "PrimerNombre": nombres[0],
                "SegundoNombre": '' if len(nombres) == 1 else nombres[1],
                "PrimerApellido": apellidos[0],
                "SegundoApellido": '' if len(apellidos) == 1 else apellidos[1],
                "FechaNacimiento": val_fecha(row[18]),
                "IdGenero": int(id_genero),
                "IdEstadoCivil": int(id_estado_civil),
                "IdEstado": 2 if estado_empleado == None else int(estado_empleado),
            })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Persona.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_personas:
            escritor = csv.DictWriter(libro, fieldnames=list(list_personas[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_personas)

    return list_personas


def val_fecha(fecha: str | None) -> datetime | None:
    if fecha:
        ano = None
        mes = None
        dia = None
        if '-' in fecha:
            fech = fecha.split('-')
            ano = int(fech[0])
            mes = int(fech[1])
            dia = int(fech[2])
        else:
            fech = fecha.split('/')
            ano = int(fech[2])
            mes = int(fech[1])
            dia = int(fech[0])

        return datetime(ano, mes, dia)
    else:
        return None
