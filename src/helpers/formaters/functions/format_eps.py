from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Eps


def format_eps(path_eps: str = None) -> list[Eps]:
    """
    Crea los registros de EPS con datos específicos.

    Los datos provienen de la lista proporcionada (20 EPS con sus NIT).

    Empresas:
      1. ALIANSALUD, NIT: 830113831
      2. CAJACOPI, NIT: 890102044
      3. CAPITAL SALUD, NIT: 900298372
      4. COMPENSAR, NIT: 860066942
      5. CONVIDA, NIT: 899999107
      6. COOMEVA, NIT: 805000427
      7. COOSALUD, NIT: 900226715
      8. FAMISANAR, NIT: 830003564
      9. MEDIMAS, NIT: 901097473
      10. NUEVA EPS, NIT: 900156264
      11. PIJAOS SALUD, NIT: 809008362
      12. POLICIA NACIONAL (Sanidad), NIT: 830041314
      13. SALUD TOTAL, NIT: 800130907
      14. SALUD VIDA, NIT: 830074184
      15. SANITAS, NIT: 800251440
      16. SAVIA SALUD, NIT: 900604350
      17. SOS, NIT: 805001157
      18. SURA, NIT: 800088702
      19. SIN DEFINIR, NIT: No aplica
      20. MUTUAL SER, NIT: 806008394
      21. SANIDAD MILITAR, NIT: 830039670

    Recibe la ruta del archivo CSV de EPS (para consistencia con el pipeline),
    pero usa los datos proporcionados directamente.
    """
    import unicodedata

    # Datos de las EPS (21 registros)
    eps_data = [
        (1, "ALIANSALUD", "830113831"),
        (2, "CAJACOPI", "890102044"),
        (3, "CAPITAL SALUD", "900298372"),
        (4, "COMPENSAR", "860066942"),
        (5, "CONVIDA", "899999107"),
        (6, "COOMEVA", "805000427"),
        (7, "COOSALUD", "900226715"),
        (8, "FAMISANAR", "830003564"),
        (9, "MEDIMAS", "901097473"),
        (10, "NUEVA EPS", "900156264"),
        (11, "PIJAOS SALUD", "809008362"),
        (12, "POLICIA NACIONAL (Sanidad)", "830041314"),
        (13, "SALUD TOTAL", "800130907"),
        (14, "SALUD VIDA", "830074184"),
        (15, "SANITAS", "800251440"),
        (16, "SAVIA SALUD", "900604350"),
        (17, "SOS", "805001157"),
        (18, "SURA", "800088702"),
        (19, "SIN DEFINIR", "No aplica"),
        (20, "MUTUAL SER", "806008394"),
        (21, "SANIDAD MILITAR", "830039670"),
    ]

    list_eps: list[Eps] = []

    for id_eps, nombre_eps, nit in eps_data:
        list_eps.append(
            Eps(
                Id=id_eps,
                NombreEPS=nombre_eps,
                NIT=nit,
                Telefono1=None,
                Telefono2=None,
                Correo=None,
                Contacto=None,
                CreadoEn=datetime.now(),
                ActualizadoEn=None,
            )
        )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'Eps.csv'
    Eps.write_content(
        path=str(path_nuevo),
        lista_objetos=list_eps
    )

    return list_eps
