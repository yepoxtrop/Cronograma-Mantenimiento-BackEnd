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