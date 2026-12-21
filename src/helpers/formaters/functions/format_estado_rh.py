from pathlib import Path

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

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Estado.csv"
    Estado.write_content(
        path=path_nuevo,
        lista_objetos=list_estados,
    )
    return list_estados