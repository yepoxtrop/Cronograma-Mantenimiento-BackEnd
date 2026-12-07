import datetime
import csv

class Asignacion():
    
    def __init__(
        self,
        id: int,
        fecha_asignacion: datetime.datetime,
        empleado_id: int,
        tecnico_id: int,
        estado: str,
        sede_id:int,
        fecha_aceptacion: datetime.datetime|None = None,
        acta: str|None = None,
        observacion: str|None = None,
    ):
        self.id = id
        self.fecha_asignacion = fecha_asignacion
        self.fecha_aceptacion = fecha_aceptacion
        self.acta = acta
        self.empleado_id = empleado_id
        self.tecnico_id = tecnico_id
        self.estado = estado
        self.observacion = observacion
        self.sede_id = sede_id
        self.detalle_asig:list = []
        
    def __str__(self):
        return (
            f"""Asignacion
            - id={self.id}
            - fecha_asignacion={self.fecha_asignacion!r}
            - fecha_aceptacion={self.fecha_aceptacion!r}
            - acta={self.acta!r}
            - empleado_id={self.empleado_id}
            - tecnico_id={self.tecnico_id}
            - estado={self.estado}
            - sede_id={self.sede_id}
            - observacion={self.observacion!r}
            - detalle asignacion={self.detalle_asig}
            """
        )

LIST_ASIGNACIONES:list[Asignacion] = []
LIST_DETALLE_ASIGNACIONES:list = []

with open ('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\detalles_asignacion.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)
    for row in reader:
        LIST_DETALLE_ASIGNACIONES.append([
            row[0],  # id
            row[1],  # id activo
            row[2],  # id asignacion
            row[9],  # observacion
            True if row[10]=='ASIGNADO' else False, # Estado
            row[11]  # fecha devolucion
        ])


with open ('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\asignaciones.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)
    for row in reader:
        nueva_asignacion = Asignacion(
            id=row[0],
            fecha_asignacion=row[16],
            empleado_id=row[1],
            tecnico_id=row[13],
            estado=True if row[2]=='ACTIVO' else False,
            sede_id=row[7],
            acta=row[14],
        )
        
        for detalle in LIST_DETALLE_ASIGNACIONES:
            if row[0] == detalle[2]:
                nueva_asignacion.detalle_asig.append(detalle)
        
        LIST_ASIGNACIONES.append(nueva_asignacion)
        
for asig in LIST_ASIGNACIONES:
    print(asig)