from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import TipoMantenimiento


def format_tipo_mantenimiento() -> list[TipoMantenimiento]:
    data = (
        (
            "PREVENTIVO",
            (
                "Mantenimiento planificado y periódico realizado para evitar fallas futuras, "
                "prolongar la vida útil del equipo y mantener su rendimiento óptimo (ej: "
                "limpieza interna, cambio de pasta térmica, actualización de drivers)."
            ),
        ),
        (
            "PREDICTIVO",
            (
                "Mantenimiento basado en el monitoreo continuo del estado del equipo mediante "
                "indicadores y herramientas de diagnóstico para anticipar fallas antes de que "
                "ocurran (ej: análisis S.M.A.R.T. de discos, monitoreo de temperaturas, "
                "revisión de logs del sistema)."
            ),
        ),
        (
            "CORRECTIVO",
            (
                "Mantenimiento realizado después de que se presenta una falla o avería, con "
                "el objetivo de restaurar el funcionamiento normal del equipo (ej: reemplazo "
                "de fuente dañada, reparación de tarjeta madre, recuperación de sistema "
                "operativo)."
            ),
        ),
    )
    objetos = [
        TipoMantenimiento(
            id=cont,
            tipo_mantenimiento=nombre,
            observacion=observacion,
            created_at=datetime.now(),
        )
        for cont, (nombre, observacion) in enumerate(data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoMantenimiento.csv"
    TipoMantenimiento.write_content(path=path_nuevo, lista_objetos=objetos)
    return objetos
