# -*- coding: utf-8 -*-
"""Lo que comparten las baterías de la maqueta sobre el personal: la denuncia
guarda el correo de la persona asignada y la pantalla enseña su nombre
(DEC-274)."""
import re

def nombres(maqueta):
    """El nombre de cada correo del PERSONAL de la maqueta."""
    m = re.search(r'(?s)var PERSONAL = \[.*?\n\];', maqueta.read_text(encoding='utf-8')).group(0)
    return {c: n for n, c in re.findall(r"nombre:'([^']+)'.*?correo:'([^']+)'", m)}

def con_nombres(datos, maqueta):
    """Las denuncias con el nombre de la persona asignada, como se ven."""
    n = nombres(maqueta)
    for x in datos: x['tramite']['asignado'] = n.get(x['tramite']['asignado'], '')
    return datos
