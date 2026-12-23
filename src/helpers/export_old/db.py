from __future__ import annotations

import os
from pathlib import Path
import csv

import psycopg
from psycopg import sql
from dotenv import load_dotenv

_HERE = Path(__file__).resolve().parent
# El .env local tiene prioridad; el de la raíz del repo sirve de respaldo.
load_dotenv(_HERE / ".env")
load_dotenv(_HERE.parents[2] / ".env", override=False)

_PG_FIELDS = ("PGHOST", "PGPORT", "PGDATABASE", "PGUSER", "PGPASSWORD")


def get_dsn(autocommit: bool = False):
    """Devuelve la cadena de conexión configurada, o ``None`` si no existe."""
    dsn = os.getenv("DATABASE_URL", "").strip()
    if dsn:
        return psycopg.connect(dsn, autocommit=autocommit)
            # with conn.cursor() as cur:
            #     cur.execute(
            #         "select current_database(), current_user, "
            #         "current_setting('server_version'), inet_server_addr(), inet_server_port()"
            #     )
            #     db, user, version, host, port = cur.fetchone()
            #     print(f"Conectado a {db} como {user} (PostgreSQL {version}) en {host}:{port}")
    if any(os.getenv(field) for field in _PG_FIELDS):
        return psycopg.connect(autocommit=autocommit)
    raise RuntimeError(
        "No hay configuración de PostgreSQL. Define DATABASE_URL en "
        f"{_HERE / '.env'} (o las variables PGHOST/PGPORT/PGDATABASE/PGUSER/PGPASSWORD)."
    )
    
def consulta_base():
    ruta = Path(__file__).resolve()
    nueva = ruta.parent
    final = Path(nueva) / 'export'
    if not final.exists():
        os.makedirs(Path(nueva) / 'export')
    
    with get_dsn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT table_schema, table_name FROM information_schema.tables WHERE table_type = 'BASE TABLE'   AND table_schema NOT IN ('pg_catalog', 'information_schema')ORDER BY table_schema, table_name;")
            tablas = cur.fetchall()
            
            for esquema, tabla in tablas:
                cur.execute(
                    """
                    SELECT column_name, data_type
                    FROM information_schema.columns
                    WHERE table_schema = %s AND table_name = %s
                    ORDER BY ordinal_position;
                    """,
                    (esquema, tabla),
                )
                columnas = cur.fetchall()
                if not columnas:
                    continue

                campos = []
                tiene_id = False
                for nombre, tipo in columnas:
                    identificador = sql.Identifier(nombre)
                    if tipo in {
                        "date",
                        "timestamp without time zone",
                        "timestamp with time zone",
                    }:
                        campos.append(
                            sql.SQL("CAST({} AS text)").format(identificador)
                        )
                    else:
                        campos.append(identificador)
                    tiene_id = tiene_id or nombre == "id"

                consulta = sql.SQL("SELECT {} FROM {}.{}").format(
                    sql.SQL(", ").join(campos),
                    sql.Identifier(esquema),
                    sql.Identifier(tabla),
                )
                if tiene_id:
                    consulta += sql.SQL(" ORDER BY {} ASC").format(
                        sql.Identifier("id")
                    )

                tem_path_file = Path(final) / tabla
                cur.execute(consulta)
                filas = cur.fetchall()
                with open(f'{tem_path_file}.csv', mode="w", newline="", encoding='utf-8') as doc_export:
                    writer = csv.writer(doc_export)
                    writer.writerows(filas)
consulta_base()