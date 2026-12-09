import csv;

class Persona:
    def __init__(
        self,
        id: int,
        documento: str,
        nombres: str,
        apellidos: str,
        celular: int,
        telefono: int|None,
        direccion: str,
        foto: str,
        tercero_empleado_id: int|None,
        area: str|None = None,
        cargo: str|None = None,
        sede: str|None = None,
        esta_activo: bool|None = None,
    ):
        self.id = id
        self.documento = documento
        self.nombre = f"{nombres.strip().title()} {apellidos.strip().title()}".strip()
        self.celular = celular
        self.telefono = telefono
        self.direccion = direccion
        self.foto = foto
        self.area = area
        self.cargo = cargo
        self.sede = sede
        self.esta_activo = esta_activo
        self.tercero_empleado_id = tercero_empleado_id
        self.list_roles:list[list[int, int, int, int, int, int, bool, int]] = []
        
    def __str__(self):
        return (
            f"""Persona
            - id={self.id} 
            - id_tercero={self.tercero_empleado_id}
            - documento={self.documento!r}, 
            - nombre={self.nombre!r}, 
            - celular={self.celular}, 
            - telefono={self.telefono}, 
            - direccion={self.direccion!r}, 
            - foto={self.foto!r}, 
            - area={self.area!r}, 
            - cargo={self.cargo!r}, 
            - sede={self.sede!r}, 
            - esta_activo={self.esta_activo}
            - detalles_cargos={self.list_roles}
            """
        )

LIST_PERSONAS:list[Persona] = []
LIST_PERSONAS_ID_TERCEROS_EMPLEADOS:list[list[int,int]] = []
LIST_DETALLE_EMPLEADOS:list[list[int, int, int, int, int, int, bool, int]] = []

with open ('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\terceros_empleados.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)
    for row in reader:
        LIST_PERSONAS_ID_TERCEROS_EMPLEADOS.append([row[0], row[1]]);

with open ('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\empleados.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=',')
    next(reader)
    for row in reader:
        LIST_DETALLE_EMPLEADOS.append([row[0], # id
                                       row[1], # tipo empleado
                                       row[2], # proyecto
                                       row[3], # id sede
                                       row[4], # id cargo
                                       row[5], # id area
                                       True if row[9]=='t' else False, # estado
                                       row[29] # id empleado
                                       ]);

with open ('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\terceros.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    for row in reader:
        
        id_empelado_tercero = None;
        
        for id_terceros_empleados in LIST_PERSONAS_ID_TERCEROS_EMPLEADOS:
            if id_terceros_empleados[1] == row[0]:
                id_empelado_tercero = id_terceros_empleados[0]
                
        
        nueva_persona = Persona(
            row[0],
            row[2],
            row[3],
            row[4],
            row[5],
            row[6],
            row[22],
            row[28],
            id_empelado_tercero
        );
        
        for list_empleados in LIST_DETALLE_EMPLEADOS:
            if list_empleados[-1] == id_empelado_tercero:
                nueva_persona.list_roles.append(list_empleados)
        LIST_PERSONAS.append(nueva_persona) 