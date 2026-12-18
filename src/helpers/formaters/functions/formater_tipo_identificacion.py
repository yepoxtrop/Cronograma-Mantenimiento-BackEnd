import csv

from ..classes.rh_schema import TipoIdentificacion

def format_persona1(path_terceros: str) -> list[TipoIdentificacion]:
    # CC -> Cedula Ciudadania
    # CE -> Cedula Extranjeria
    # TI -> Tarjeta Identidad
    # NIT
    # Pasaporte
    # Particular
    
    list_tipo_doc: set[str] = set()
    list_obj_tipo_doc: list[TipoIdentificacion] = []
    
    with open(path_terceros, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if row[1] == 'CC':
                list_tipo_doc.append('Cedula Ciudadania');
            elif row[1] == 'CE':
                list_tipo_doc.append('Cedula Extranjeria');
            elif row[1] == 'TI':
                list_tipo_doc.append('Tarjeta Identidad');
            else:
                list_tipo_doc.append('Particular'); 
    
    if not 'NIT' in list_tipo_doc:
        list_tipo_doc.append('NIT');
    
    if not 'Pasaporte' in list_tipo_doc:
        list_tipo_doc.append('Pasaporte');
    
    cont = 1;
    for tipo_doc in list_tipo_doc:
        list_obj_tipo_doc.append(TipoIdentificacion(Id=cont, Descripcion=tipo_doc))
        cont += 1; 
    
    return list_obj_tipo_doc