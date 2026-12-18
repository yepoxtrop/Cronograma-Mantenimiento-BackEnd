from __future__ import annotations

import os
from pathlib import Path
import csv

import psycopg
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
            
            for tabla in tablas:
                tem_path_file = Path(final)/tabla[1]
                cur.execute(F"SELECT *FROM {tabla[1]} order by id asc")
                filas = cur.fetchall()
                with open(f'{tem_path_file}.csv', mode="w", newline="", encoding='utf-8') as doc_export:
                    writer = csv.writer(doc_export)
                    writer.writerows(filas)
consulta_base()