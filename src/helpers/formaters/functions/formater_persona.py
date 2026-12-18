import csv;

from ..classes.rh_schema import Persona, Genero, TipoIdentificacion, Estado, EstadoCivil;


def formater_persona(
    path_terceros: str, 
    path_terceros_empleados:str,
    path_empleados:str,
    list_genero:list[Genero], 
    list_tipo_doc:list[TipoIdentificacion], 
    list_estado:list[Estado], 
    list_civil:list[EstadoCivil]) -> list[Persona]:
    
    #Open file
    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            nombres = row[3].split(' ')
            apellidos = row[3].split(' ')
            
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
            
            Persona(
                Id=row[0],
                NumeroDocumento=row[2],
                PrimerNombre=nombres[0],
                SegundoNombre=None if not nombres[1] else nombres[1],
                PrimerApellido=apellidos[0],
                SegundoApellido=None if not apellidos[1] else apellidos[1],
                FechaNacimiento=row[18],
                IdGenero=id_genero,
                IdEstadoCivil=id_estado_civil,
            )
            nombres:list