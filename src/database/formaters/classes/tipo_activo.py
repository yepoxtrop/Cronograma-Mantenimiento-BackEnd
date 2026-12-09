class TipoActivo:
    def __init__(
        self,
        id: int,
        tipo_activo: str,
        observacion: str | None = None,
    ):
        self.id = id
        self.tipo_activo = tipo_activo
        self.observacion = observacion

    def __str__(self):
        return (
            f"""TipoActivo
            - id={self.id}
            - tipo_activo={self.tipo_activo!r}
            - observacion={self.observacion!r}
            """
        )