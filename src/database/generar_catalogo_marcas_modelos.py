"""
Genera el catalogo MARCA_ACTIVO / MODELO_ACTIVO a partir del export de
acs_inventario.public.activos (marca, modelo).

Salida:
  - SQL fragment con los INSERT que se integran en Insersts.sql
  - CSV del catalogo final para revision
  - Reporte de verificacion (marcas del script vs marcas de la BD)

Uso:
    python generar_catalogo_marcas_modelos.py <activos_marca_modelo.csv>
"""

from __future__ import annotations

import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd")
SCRIPT = ROOT / "src" / "database" / "Insersts.sql"
TMP = Path(r"C:\Users\luis.sarmiento\AppData\Local\Temp\opencode")

INPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else TMP / "activos_marca_modelo.csv"
OUT_SQL = TMP / "catalogo_marcas_modelos.sql"
OUT_CSV = TMP / "catalogo_marcas_modelos_final.csv"
OUT_REPORT = TMP / "reporte_verificacion_marcas.md"

MARCA_MAX = 100
MODELO_MAX = 150


def fix_mojibake(s: str) -> str:
    """Corrige texto UTF-8 que fue leido como Latin-1 (ej. 'Â¨' -> '¨')."""
    try:
        return s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def norm(s: str) -> str:
    s = fix_mojibake((s or "").strip())
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\s+", " ", s).strip().upper()
    return s


def clean_text(s: str) -> str:
    s = fix_mojibake((s or "").replace("\u00a0", " "))
    s = s.replace("¨", " ")
    s = re.sub(r"\s+", " ", s).strip(" \t\r\n\"'.,-")
    return s


def clip(s: str, limit: int) -> str:
    return s[:limit].rstrip()


# --------------------------------------------------------------------------- #
# Marcas existentes en el script
# --------------------------------------------------------------------------- #
def script_brands() -> list[str]:
    sql = SCRIPT.read_text(encoding="utf-8")
    i = sql.find("INSERT INTO [dbo].[MARCA_ACTIVO]")
    j = sql.find("INSERT INTO [dbo].[MODELO_ACTIVO]", i)
    if j == -1:
        j = sql.find("COMMIT TRANSACTION", i)
    pairs = re.findall(r"\(N'((?:[^']|'')*)',\s*N'((?:[^']|'')*)'\)", sql[i:j])
    return [a.replace("''", "'") for a, _ in pairs]


SCRIPT_BRANDS = script_brands()
SCRIPT_BY_NORM = {norm(b): b for b in SCRIPT_BRANDS}

# --------------------------------------------------------------------------- #
# Normalizacion de marcas: alias (norm -> nombre canonico exacto)
# --------------------------------------------------------------------------- #
ALIASES = {
    "3COM 24 PUERTOS": "3Com",
    "3COM 48P": "3Com",
    "ACE": "ACE",
    "ACER": "Acer",
    "ADATA": "ADATA",
    "ALCATEL": "Alcatel",
    "ALCATEL LUCENT 24P": "Alcatel",
    "ALCATEL LUCENT 48P": "Alcatel",
    "ALFA": "ALFA",
    "ALFA AFANEX": "ALFA",
    "ALFA NEXT": "ALFA",
    "AOC": "AOC",
    "AOSIF": "AOSIF",
    "BENQ": "BenQ",
    "BESTEC": "Bestec",
    "CEFC": "CEFC",
    "CISCO": "Cisco",
    "COMPAQ": "Compaq",
    "D-LINK": "D-Link",
    "D-LINK 16 PUERTOS": "D-Link",
    "D-LINK24 PUERTOS": "D-Link",
    "DEL": "Dell",
    "DELL": "Dell",
    "DELL INC.": "Dell",
    "DELLL": "Dell",
    "DIGITAL PERSONA": "Digital Persona",
    "DRAYTEK": "Draytek",
    "EARRCOCK": "Earrock",
    "EARROCK": "Earrock",
    "EAST": "EAST",
    "ENCORE": "Encore",
    "EPSON": "Epson",
    "EPSON STYLUS OFFICE TX300F": "Epson",
    "EXA": "EXA",
    "EZI": "EZI",
    "FORTIGATE": "Fortinet",
    "GENERIC": "Genérica",
    "GENERICA": "Genérica",
    "GENERICO": "Genérica",
    "GENIUS": "Genius",
    "GRANDSTREAM": "Grandstream",
    "GRANDSTREEM": "Grandstream",
    "GUAYA": "Guaya",
    "HIKVISION": "Hikvision",
    "HONEYWELL": "Honeywell",
    "HP": "HP",
    "HP 240 G4": "HP",
    "HP COMPAQ LE1711": "HP",
    "HP LASERJET P2035": "HP",
    "HP M3035XS": "HP",
    "HP P2035": "HP",
    "HP PRO 400": "HP",
    "HP PRO 8500 WIRELESS": "HP",
    "HP PRO MFP M127FN": "HP",
    "HP PRODESK": "HP",
    "HP S1933": "HP",
    "IBM": "IBM",
    "IMATION": "Imation",
    "JALTECH": "Jaltech",
    "JANUS": "Janus",
    "JAWAN": "Jawan",
    "JAWAN TECH": "Jawan",
    "JEWAY": "Jeway",
    "KINGSTON": "Kingston",
    "KIPOR": "KIPOR",
    "LENOV": "Lenovo",
    "LENOVO": "Lenovo",
    "LENVO": "Lenovo",
    "LEXMA": "Lexma",
    "LG": "LG",
    "LIEBERT": "Liebert",
    "LITEON": "Lite-On",
    "LOGITEC": "Logitech",
    "LOGITECH": "Logitech",
    "MEGA": "MEGA",
    "MICROSOFT": "Microsoft",
    "MOTOROLA": "Motorola",
    "NETAC": "Netac",
    "NEWLINE": "Newline",
    "OMEGA": "Omega",
    "OVLENG": "Ovleng",
    "PANASONIC": "Panasonic",
    "PANATEL": "Panatel",
    "PATRIOT": "Patriot",
    "PC SMART": "PC Smart",
    "PCK": "PCK",
    "PHILIPS": "Philips",
    "POWEST TITAN": "Powest",
    "PROVIEW": "Proview",
    "PULPO 8": "Pulpo",
    "QCOM24 PUERTOS": "Qcom",
    "QNAP": "QNAP",
    "RAMITECH": "Ramitech",
    "RICOH": "Ricoh",
    "RICOH 201": "Ricoh",
    "RICOH 4000": "Ricoh",
    "RICOH 8000": "Ricoh",
    "RICOH AFICIO MP 201": "Ricoh",
    "RICOH MPC401": "Ricoh",
    "SAMSUNG": "Samsung",
    "SAT": "SAT PCS",
    "SAT PCS": "SAT PCS",
    "SEAGATE": "Seagate",
    "SECO": "SECO",
    "SEKURE ID": "Sekure ID",
    "STARTEC": "Startec",
    "SYMBOL": "Symbol",
    "TECHNO QUALITY": "Techno Quality",
    "TENDA": "Tenda",
    "THINKPAD": "Lenovo",
    "TOSHIBA": "Toshiba",
    "TP-LINK": "TP-Link",
    "TP-LINK 16 PUERTOS": "TP-Link",
    "TP-LINK 24 PUERTOS": "TP-Link",
    "TP-LINK 48 PUERTOS": "TP-Link",
    "TP-LINK24 PUERTOS": "TP-Link",
    "TPLINK": "TP-Link",
    "TREDNET 48 PUERTOS": "Trednet",
    "TUDSON 2TB": "Tudson",
    "UNI-T": "UNI-T",
    "UNITEC": "Unitec",
    "UWOB": "UWOB",
    "VERTIR": "Vertir",
    "VIEWSONIC": "ViewSonic",
    "VIXZION": "Vixzion",
    "VTA": "VTA",
    "WIT": "WIT",
    "WYSE": "Wyse",
    "WYZE": "Wyse",
    "XKIM": "XKIM",
    "XXKIM": "XXKIM",
    "ZEBRA": "Zebra",
    "ZYXEL": "Zyxel",
}

JUNK_BRANDS = {
    "", "-", ".", "AA", "CAP", "HUB", "ISO", "LF", "N/A", "NA", "S/N",
    "PRACTICA", "PRUEBA", "ROHS", "SAFETY MARK", "TELEFONO", "TOMA",
    "WRIELESS- N ADAPTER",
}

NEW_BRAND_DESC = {
    "AOC": "Fabricante de monitores y pantallas para computador.",
    "AOSIF": "Marca detectada en el inventario ACS; descripción por validar.",
    "Bestec": "Fabricante de fuentes de alimentación para equipos de cómputo.",
    "CEFC": "Marca detectada en el inventario ACS; descripción por validar.",
    "Compaq": "Línea de computadores corporativos, actualmente parte de HP.",
    "D-Link": "Fabricante de equipos de conectividad y redes.",
    "Digital Persona": "Fabricante de lectores biométricos de huella.",
    "Draytek": "Fabricante de routers, switches y soluciones de red.",
    "Earrock": "Marca detectada en el inventario ACS; descripción por validar.",
    "EAST": "Marca detectada en el inventario ACS; descripción por validar.",
    "Guaya": "Marca detectada en el inventario ACS; descripción por validar.",
    "Hikvision": "Fabricante de equipos de videovigilancia y seguridad.",
    "Honeywell": "Fabricante de soluciones de automatización, seguridad y control.",
    "Janus": "Marca detectada en el inventario ACS; descripción por validar.",
    "KIPOR": "Fabricante de plantas eléctricas y equipos de energía.",
    "Lite-On": "Fabricante de componentes y periféricos para computador.",
    "Motorola": "Fabricante de equipos de comunicaciones y redes.",
    "Netac": "Fabricante de memorias y soluciones de almacenamiento.",
    "Ovleng": "Marca detectada en el inventario ACS; descripción por validar.",
    "Panatel": "Marca detectada en el inventario ACS; descripción por validar.",
    "PC Smart": "Fabricante de computadores y equipos de cómputo.",
    "Powest": "Fabricante de equipos de protección eléctrica y energía.",
    "Proview": "Fabricante de monitores y pantallas.",
    "Pulpo": "Marca detectada en el inventario ACS; descripción por validar.",
    "Qcom": "Fabricante de equipos de conectividad y redes.",
    "QNAP": "Fabricante de soluciones de almacenamiento en red (NAS).",
    "Ramitech": "Marca detectada en el inventario ACS; descripción por validar.",
    "Sekure ID": "Fabricante de equipos de control de acceso e identificación.",
    "Trednet": "Fabricante de equipos de conectividad y redes.",
    "Tudson": "Marca detectada en el inventario ACS; descripción por validar.",
    "UNI-T": "Fabricante de instrumentos de medición electrónica.",
    "Unitec": "Marca detectada en el inventario ACS; descripción por validar.",
    "Vertir": "Marca detectada en el inventario ACS; descripción por validar.",
    "ViewSonic": "Fabricante de monitores, proyectores y pantallas.",
    "VTA": "Marca detectada en el inventario ACS; descripción por validar.",
    "WIT": "Marca detectada en el inventario ACS; descripción por validar.",
}
GENERIC_DESC = "Marca detectada en acs_inventario.public.activos; descripción por validar."

# Nombres canonicos de marca (no alias) para detectar modelos que en realidad
# son otra marca o que empiezan con el nombre de otra marca.
BRAND_TOKENS = {norm(v) for v in set(ALIASES.values()) | set(SCRIPT_BRANDS)}
BRAND_TOKENS.discard(norm("Genérica"))

# Sub-marcas aceptadas dentro de otra marca (HP Compaq).
ALLOWED_SUBBRANDS = {
    ("HP", "COMPAQ"),
    ("COMPAQ", "HP"),
}

# --------------------------------------------------------------------------- #
# Limpieza de modelos
# --------------------------------------------------------------------------- #
JUNK_MODELS = {
    "", "-", ".", "--", "N/A", "NA", "S/N", "SN", "NO APLICA", "NO TIENE",
    "NINGUNO", "SIN MODELO", "SIN SERIE", "SIN INFORMACION", "SIN INFO",
    "DESCONOCIDO", "NO DEFINIDO", "NO IDENTIFICADO", "TECH", "HP", "DELL",
    "LENOVO", "COMPAQ", "RICOH", "EPSON", "GENIUS", "LOGITECH",
    # Valores que no son modelos sino atributos, interfaces o basura.
    "0", "3.0", "AA", "CAP", "DWLL", "GENERICO", "USB", "1366", "WYZE",
    "802.11 N 2.4 GHZ", "TYPE C - 8 IN 1",
    "USB 2.0", "USB 3.0", "USB 3.1-C", "USB3.1-C",
}

SERIAL_RE = re.compile(r"^[A-Z0-9]{10,}$")


def is_serial_like(value: str) -> bool:
    v = norm(value).replace(" ", "")
    if not SERIAL_RE.match(v):
        return False
    return sum(c.isdigit() for c in v) >= 5


def is_bad_model(candidate: str, canon_n: str, brand_n: str) -> bool:
    c = norm(candidate)
    if not c or c in JUNK_MODELS or len(c) < 2:
        return True
    if canon_n and (c == canon_n or c == brand_n):
        return True
    if is_serial_like(candidate):
        return True
    # El modelo es exactamente el nombre de otra marca.
    if c in BRAND_TOKENS and c != canon_n:
        return True
    # El modelo empieza con el nombre de otra marca (salvo sub-marcas aceptadas).
    for token in BRAND_TOKENS:
        if token != canon_n and c.startswith(token + " "):
            if (canon_n, token) not in ALLOWED_SUBBRANDS:
                return True
    return False


def clean_model(raw_brand: str, canonical: str, raw_model: str) -> str | None:
    brand_n = norm(raw_brand)
    canon_n = norm(canonical)
    model = clean_text(raw_model)

    extra = ""
    if brand_n.startswith(canon_n) and brand_n != canon_n:
        extra = clean_text(brand_n[len(canon_n):])
    extra_is_model = bool(extra) and norm(extra) not in JUNK_MODELS and len(extra) > 1

    if extra_is_model and (is_bad_model(model, canon_n, brand_n) or not model):
        model = extra

    if is_bad_model(model, canon_n, brand_n):
        return None
    return model


# --------------------------------------------------------------------------- #
# Parseo
# --------------------------------------------------------------------------- #
rows = list(csv.DictReader(INPUT.open(encoding="utf-8")))
variant_counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
seen_brands: set[str] = set()
unmapped: Counter = Counter()

for r in rows:
    raw_brand = r["marca"]
    bn = norm(raw_brand)
    if bn in JUNK_BRANDS:
        canonical = "Genérica"
    elif bn in ALIASES:
        canonical = ALIASES[bn]
    elif bn in SCRIPT_BY_NORM:
        canonical = SCRIPT_BY_NORM[bn]
    else:
        unmapped[raw_brand] += 1
        canonical = "Genérica"

    canonical = clip(canonical, MARCA_MAX)
    seen_brands.add(canonical)

    model = clean_model(raw_brand, canonical, r["modelo"])
    if model is None:
        continue
    model = clip(clean_text(model), MODELO_MAX)
    if not model:
        continue
    variant_counts[(canonical, norm(model))][model] += 1

# Elegir la variante mas frecuente por (marca, modelo normalizado)
catalog: dict[str, list[str]] = {}
for (brand, _key), variants in variant_counts.items():
    best = max(variants.items(), key=lambda kv: (kv[1], -len(kv[0]), kv[0]))
    catalog.setdefault(brand, []).append(best[0])

for brand in seen_brands:
    catalog[brand] = sorted(set(catalog.get(brand, [])), key=lambda s: (norm(s), s))

data_brands = sorted(seen_brands, key=norm)
script_n = set(SCRIPT_BY_NORM)
data_n = {norm(b) for b in data_brands}
missing_in_script = [b for b in data_brands if norm(b) not in script_n]
script_without_data = [b for b in SCRIPT_BRANDS if norm(b) not in data_n]

# --------------------------------------------------------------------------- #
# Salida SQL
# --------------------------------------------------------------------------- #
def q(s: str) -> str:
    return "N'" + s.replace("'", "''") + "'"


sql_parts: list[str] = []
sql_parts.append("-- =====================================================================")
sql_parts.append("-- Catalogo de marcas/modelos derivado de acs_inventario.public.activos")
sql_parts.append("-- Generado por generar_catalogo_marcas_modelos.py")
sql_parts.append("-- =====================================================================")
sql_parts.append("")

if missing_in_script:
    sql_parts.append("    -- Marcas detectadas en acs_inventario que no existian en el catalogo.")
    sql_parts.append("    INSERT INTO [dbo].[MARCA_ACTIVO] ([marca_activo], [observacion])")
    sql_parts.append("    VALUES")
    vals = []
    for b in sorted(missing_in_script, key=norm):
        desc = NEW_BRAND_DESC.get(b, GENERIC_DESC)
        vals.append(f"        ({q(clip(b, MARCA_MAX))}, {q(desc)})")
    sql_parts.append(",\n".join(vals) + ";")
    sql_parts.append("")

pairs = [(b, m) for b in sorted(catalog, key=norm) for m in catalog[b]]
for start in range(0, len(pairs), 900):
    chunk = pairs[start:start + 900]
    sql_parts.append("    INSERT INTO [dbo].[MODELO_ACTIVO] ([marca_id], [modelo_activo])")
    sql_parts.append("    SELECT m.[id], v.[modelo]")
    sql_parts.append("    FROM (VALUES")
    vals = []
    for b, m in chunk:
        vals.append(f"        ({q(clip(b, MARCA_MAX))}, {q(clip(m, MODELO_MAX))})")
    sql_parts.append(",\n".join(vals))
    sql_parts.append("    ) AS v([marca], [modelo])")
    sql_parts.append("    JOIN [dbo].[MARCA_ACTIVO] AS m ON m.[marca_activo] = v.[marca];")
    sql_parts.append("")

OUT_SQL.write_text("\n".join(sql_parts), encoding="utf-8")

with OUT_CSV.open("w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["marca", "modelo"])
    for b, m in pairs:
        w.writerow([b, m])

# --------------------------------------------------------------------------- #
# Reporte
# --------------------------------------------------------------------------- #
rep = []
rep.append("# Verificación de marcas y modelos (acs_inventario.public.activos)\n")
rep.append(f"- Filas en `public.activos`: **{len(rows)}**")
rep.append(f"- Marcas en el script `Insersts.sql`: **{len(SCRIPT_BRANDS)}**")
rep.append(f"- Marcas canónicas detectadas en la BD: **{len(data_brands)}**")
rep.append(f"- Modelos canónicos generados: **{len(pairs)}**\n")
rep.append("## Marcas de la BD que NO estaban en el script\n")
if missing_in_script:
    for b in sorted(missing_in_script, key=norm):
        n = sum(sum(v.values()) for (brand, _), v in variant_counts.items() if brand == b)
        rep.append(f"- `{b}` ({n} filas con modelo válido)")
else:
    rep.append("- (ninguna)")
rep.append("\n## Marcas del script sin datos en la BD\n")
if script_without_data:
    for b in sorted(script_without_data, key=norm):
        rep.append(f"- `{b}`")
else:
    rep.append("- (ninguna)")
rep.append("\n## Valores de marca no reconocidos (agrupados en `Genérica`)\n")
if unmapped:
    for b, n in unmapped.most_common():
        rep.append(f"- `{b}` ({n} filas)")
else:
    rep.append("- (ninguno)")
rep.append("\n## Modelos por marca (conteo)\n")
for b in sorted(catalog, key=norm):
    rep.append(f"- `{b}`: {len(catalog[b])} modelos")
OUT_REPORT.write_text("\n".join(rep) + "\n", encoding="utf-8")

print(f"OK SQL: {OUT_SQL} ({len(pairs)} modelos, {len(missing_in_script)} marcas nuevas)")
print(f"OK CSV: {OUT_CSV}")
print(f"OK Reporte: {OUT_REPORT}")
print("\nMarcas nuevas:", missing_in_script)
print("Script sin datos:", script_without_data)
print("No reconocidas:", dict(unmapped))
