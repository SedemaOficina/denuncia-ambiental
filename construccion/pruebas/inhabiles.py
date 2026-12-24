# -*- coding: utf-8 -*-
"""Días inhábiles que usan las baterías de la maqueta para contar por su cuenta
los plazos (DEC-275). Se copiaron de la fuente, no de la maqueta: la batería 60
compara las dos listas.

- 2025 y 1 de enero de 2026: los que fija el artículo 71 de la Ley de
  Procedimiento Administrativo de la Ciudad de México.
- 2026 y 1 de enero de 2027: Acuerdo de la Jefatura de Gobierno, Gaceta Oficial
  de la Ciudad de México 1790 Bis, 30 de enero de 2026."""
import datetime
D = datetime.date
INHABILES = {D(2025, 9, 16), D(2025, 11, 17), D(2025, 12, 25), D(2026, 1, 1),
    D(2026, 2, 2), D(2026, 3, 16), D(2026, 4, 2), D(2026, 4, 3), D(2026, 5, 1), D(2026, 5, 5),
    *(D(2026, 7, n) for n in (20, 21, 22, 23, 24, 27, 28, 29, 30, 31)), D(2026, 9, 16), D(2026, 11, 16),
    *(D(2026, 12, n) for n in (18, 21, 22, 23, 24, 25, 28, 29, 30, 31)), D(2027, 1, 1)}
def es_habil(d): return d.weekday() < 5 and d not in INHABILES
