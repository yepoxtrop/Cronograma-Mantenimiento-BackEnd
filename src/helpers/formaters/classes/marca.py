class Marca:
    def __init__(self, id: int, marca:str, observacion: str | None = None):
        self.id = id
        self.marca = marca
        self.observacion = observacion

    def __str__(self):
        return (
            f"""Marca
            - id={self.id}
            - marca={self.marca}
            - observacion={self.observacion!r}
            """
        )