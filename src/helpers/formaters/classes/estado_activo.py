class EstadoActivo:
    def __init__(
        self,
        id: int,
        estado_activo: str,
        observacion: str | None = None,
    ):
        self.id = id
        self.estado_activo = estado_activo
        self.observacion = observacion

    def __str__(self):
        return (
            f"""EstadoActivo
            - id={self.id}
            - estado_activo={self.estado_activo!r}
            - observacion={self.observacion!r}
            """
        )