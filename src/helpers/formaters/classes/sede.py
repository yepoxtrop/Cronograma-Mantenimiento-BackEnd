class Sede:
    def __init__(
        self,
        id: int,
        sede: str,
        observacion: str | None = None,
    ):
        self.id = id
        self.sede = sede
        self.observacion = observacion

    def __str__(self):
        return (
            f"""Sede
            - id={self.id}
            - sede={self.sede!r}
            - observacion={self.observacion!r}
            """
        )