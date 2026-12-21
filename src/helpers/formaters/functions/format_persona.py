import csv;
from datetime import date, datetime
from ..classes.rh_schema import Persona, Genero, TipoIdentificacion, Estado, EstadoCivil;
from pathlib import Path

def format_persona(
    path_terceros: str, 
    path_terceros_empleados:str,
    path_empleados:str,
    list_genero:list[Genero], 
    list_tipo_doc:list[TipoIdentificacion], 
    list_estado:list[Estado], 
    list_civil:list[EstadoCivil]) -> list[Persona]:
    
    list_personas:list[Persona] = []
    #Open file
    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            id_empleado = None;
            estado_empleado = None;
            
            # Busca Id empleado
            with open(path_terceros_empleados, 'r', encoding='utf-8') as file2:
                reader2 = csv.reader(file2, delimiter=',')
                for row2 in reader2:
                    if row2[1] == row[0]:
                        id_empleado = row2[0]
                        break
            
            # Busca estado de empleado          
            if id_empleado != None:
                with open(path_empleados, 'r', encoding='utf-8') as file3:
                    reader3 = csv.reader(file3, delimiter=',')
                    for row3 in reader3:
                        if id_empleado == row3[30]:
                            estado_empleado = row3[9]
            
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
                    if descripciones_por_codigo[row[1]] == documento.Descripcion:
                        id_documento = documento.Id
                elif row[1] == documento.Descripcion:
                    id_documento = documento.Id
            
            nombres = row[3].split(' ')
            apellidos = row[4].split(' ')
            
            id_genero = 1;
            for genero in list_genero:
                # No existe campo, se busca el no definido
                if genero.Descripcion == 'No especificado':
                    id_genero = genero.Id
                    
            id_estado_civil = 1;
            for estado_civil in list_civil:
                # No existe campo, se busca el no definido
                if estado_civil.Descripcion == 'No especificado':
                    id_estado_civil = estado_civil.Id
            
            
            list_personas.append(Persona(
                Id=int(row[0]),
                IdTipoDocumento=int(id_documento),
                NumeroDocumento=row[2],
                PrimerNombre=nombres[0],
                SegundoNombre='' if len(nombres)==1 else nombres[1],
                PrimerApellido=apellidos[0],
                SegundoApellido='' if len(apellidos)==1 else apellidos[1],
                FechaNacimiento=val_fecha(row[18]),
                IdGenero=int(id_genero),
                IdEstadoCivil=int(id_estado_civil),
                IdEstado=2 if estado_empleado == None else int(estado_empleado)
            ))
    
    for person in list_personas:
        for subperson in list_personas:
            if (person.NumeroDocumento == subperson.NumeroDocumento) and (person.Id != subperson.Id):
                indice  = list_personas.index(subperson)
                list_personas.pop(indice)
    
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'Persona.csv'
    Persona.write_content(path=path_nuevo, lista_objetos=list_personas)

    return list_personas


def val_fecha(fecha:str):
    if not (fecha == None) and not (fecha == ''):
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
            print(fech)
            ano = int(fech[2])
            mes = int(fech[1])
            dia = int(fech[0])

        return datetime(ano,mes, dia)
    else:
        return None