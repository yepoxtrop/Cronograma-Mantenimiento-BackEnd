import csv
from datetime import datetime, time
from pathlib import Path

from ..classes.rh_schema import HorarioDetalle


def format_horario_detalle(path_horarios: str) -> list[HorarioDetalle]:
    """
    Crea los detalles de horario para cada horario (excepto los últimos dos).

    Para cada horario (excepto los últimos 2) crea 5 registros (lunes a viernes):
      - IdHorario: del CSV
      - DiaSemana: 1 a 5 (lunes a viernes)
      - HoraEntrada: del CSV (columna 2, formato militar)
      - HoraSalida: del CSV (columna 3, formato militar)
      - BreakMinutos: 15
      - OrdenJornada: igual al día de la semana
      - IdEstado: 1
      - CreadoEn: fecha del CSV
      - ActualizadoEn: None

    Recibe la ruta del archivo CSV de grupos_horarios.
    """
    list_horario_detalle: list[HorarioDetalle] = []
    contador = 1

    with open(path_horarios, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        filas = list(reader)

    # Los últimos dos horarios se excluyen
    horarios_validos = filas[:-2] if len(filas) >= 2 else filas

    for row in horarios_validos:
        if not row or not row[0].strip().isdigit():
            continue

        id_horario = int(row[0])
        hora_entrada_str = row[2].strip() if len(row) > 2 else ""
        hora_salida_str = row[3].strip() if len(row) > 3 else ""

        # Fecha de creación (columna 8)
        fecha_creacion = None
        if len(row) > 8 and row[8].strip():
            try:
                fecha_creacion = datetime.strptime(
                    row[8].strip(), "%Y-%m-%d %H:%M:%S"
                )
            except ValueError:
                fecha_creacion = None

        # Convertir strings de hora a objetos time
        hora_entrada = None
        hora_salida = None
        if hora_entrada_str:
            try:
                partes = hora_entrada_str.split(":")
                hora_entrada = time(
                    hour=int(partes[0]), minute=int(partes[1]),
                    second=int(partes[2]) if len(partes) > 2 else 0
                )
            except (ValueError, IndexError):
                hora_entrada = None

        if hora_salida_str:
            try:
                partes = hora_salida_str.split(":")
                hora_salida = time(
                    hour=int(partes[0]), minute=int(partes[1]),
                    second=int(partes[2]) if len(partes) > 2 else 0
                )
            except (ValueError, IndexError):
                hora_salida = None

        # Crear 5 registros (lunes a viernes)
        for dia_semana in range(1, 6):
            list_horario_detalle.append(
                HorarioDetalle(
                    Id=contador,
                    IdHorario=id_horario,
                    DiaSemana=dia_semana,
                    HoraEntrada=hora_entrada,
                    HoraSalida=hora_salida,
                    BreakMinutos=15,
                    OrdenJornada=dia_semana,
                    IdEstado=1,
                    CreadoEn=fecha_creacion if fecha_creacion else datetime.now(),
                    ActualizadoEn=None,
                )
            )
            contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "HorarioDetalle.csv"
    HorarioDetalle.write_content(
        path=str(path_nuevo),
        lista_objetos=list_horario_detalle
    )

    return list_horario_detalle
