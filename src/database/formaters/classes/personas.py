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