# -*- coding: utf-8 -*-
"""Endurece la política de seguridad de una página ya armada.

El prototipo se edita a diario y su política admite cualquier guion escrito
dentro de la página. La versión que se publica no cambia: aquí se calcula la
huella SHA-256 de cada guion y de cada hoja de estilos, y la política queda
admitiendo solo esos. Un guion que alguien lograra meter —en un texto, en una
dirección pegada— no tiene huella y el navegador no lo ejecuta.

Lo llaman publicar_pages.py y publicada_de_prueba.py, siempre al final: un
cambio posterior en un guion lo dejaría sin permiso.
"""
import base64, hashlib, re, sys

def huellas(html, etiqueta):
    bloques = re.findall(r'<%s(?![^>]*\ssrc=)[^>]*>(.*?)</%s>' % (etiqueta, etiqueta), html, flags=re.S)
    unicas = dict.fromkeys("'sha256-%s'" % base64.b64encode(hashlib.sha256(b.encode('utf-8')).digest()).decode() for b in bloques)
    return ' '.join(unicas)

def endurece(html):
    politica = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]+)(">)', html)
    if not politica:
        sys.exit('ERROR: la página no trae su política de seguridad.')
    if re.search(r'<script[^>]*\ssrc=', html):
        sys.exit('ERROR: la página publicada carga un guion de fuera; no se sella.')
    if re.search(r'<[^>]+\s(?:on[a-z]+|style)="', re.sub(r'<(script|style)\b.*?</\1>', '', html, flags=re.S)):
        sys.exit('ERROR: la página trae código o estilos dentro de una etiqueta; la política los bloquearía.')
    nueva = re.sub(r"script-src [^;]+", lambda m: 'script-src ' + huellas(html, 'script'), politica.group(2))
    nueva = re.sub(r"style-src [^;]+", lambda m: 'style-src ' + huellas(html, 'style'), nueva)
    return html[:politica.start(2)] + nueva + html[politica.end(2):]
