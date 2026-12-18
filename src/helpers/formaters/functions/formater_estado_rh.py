from ..classes.rh_schema import Estado


def format_estado_rh() -> list[Estado]:
    estados = (
        ("General", "Activo"),
        ("General", "Inactivo"),
        ("Contrato", "Vigente"),
        ("Contrato", "Terminado"),
        ("Contrato", "Suspendido"),
        ("CuentaCobro", "Radicada"),
        ("CuentaCobro", "Aprobada"),
        ("CuentaCobro", "Pagada"),
        ("CuentaCobro", "Rechazada"),
    )
    return [
        Estado(TipoEstado=tipo_estado, Descripcion=descripcion)
        for tipo_estado, descripcion in estados
    ]