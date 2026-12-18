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

    list_estados: list[Estado] = []
    for cont, (tipo_estado, descripcion) in enumerate(estados, start=1):
        list_estados.append(
            Estado(
                Id=cont,
                TipoEstado=tipo_estado,
                Descripcion=descripcion,
            )
        )

    return list_estados