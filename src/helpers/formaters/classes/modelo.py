class Modelo:
    def __init__(
        self,
        id: int,
        modelo: str,
        id_marca: int,
        observacion: str | None = None,
    ):
        self.id = id
        self.modelo = modelo
        self.observacion = observacion
        self.id_marca = id_marca

    def __str__(self):
        return (
            f"""Modelo
            - id={self.id}
            - modelo={self.modelo!r}
            - observacion={self.observacion!r}
            - id_marca={self.id_marca}
            """
        )