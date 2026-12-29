# -*- coding: utf-8 -*-
"""Incrusta en el prototipo el Estándar de formularios del SIA y Leaflet.

El formulario vive en un solo archivo y no pide nada a un tercero para abrir
(regla FRM-77 del estándar): las hojas de estilo, las tipografías, los iconos
y el mapa van dentro. Salen de las copias fijadas en construccion/terceros/,
que no se editan. Cada pieza queda en su bloque, marcado con «data-tercero»,
y este guion reescribe solo el interior de esos bloques. Correrlo dos veces
da el mismo resultado.

Uso:  python construccion/traer_estandar.py
"""
import base64, hashlib, os, pathlib, re, sys

RAIZ     = pathlib.Path(os.path.abspath(__file__)).parent.parent
PROTO    = RAIZ / 'prototipo' / 'prototipo-denuncia-ambiental-sedema.html'
VERSION  = '1.10.2'
ESTANDAR = RAIZ / 'construccion' / 'terceros' / ('estandar-formularios-' + VERSION)
LEAFLET  = RAIZ / 'construccion' / 'terceros' / 'leaflet-1.9.4'
MODULOS  = ['opciones', 'combo', 'pasos', 'revision', 'acuse', 'archivos', 'modal', 'copiar', 'mapa', 'acordeon']
# Huellas SHA-256 de la copia fijada. Al descargarla se comprobó que su SHA-512
# es el que cdnjs publica para la 1.9.4 (terceros/leaflet-1.9.4/LEEME.md).
HUELLAS = {'leaflet.min.js':  '5c9aecfc30e4564519dbdcddcc53a418227dcc7568e619e9762ddcec7609ed47',
           'leaflet.min.css': 'b570abbda963c60b4de4b4ff4b26f9326f53fb2ccf1461fdf0955ca094fb2539'}

def estilos():
    hojas = [ESTANDAR / 'css' / (n + '.css') for n in ('tokens', 'base', 'nucleo')]
    hojas += [ESTANDAR / 'modulos' / (m + '.css') for m in MODULOS]
    css = '\n'.join(h.read_text(encoding='utf-8').strip() for h in hojas)
    def incrusta(m):
        datos = (ESTANDAR / 'fuentes' / m.group(1)).read_bytes()
        return "url('data:font/woff2;base64,%s')" % base64.b64encode(datos).decode('ascii')
    css, n = re.subn(r"url\('\.\./fuentes/([\w-]+\.woff2)'\)", incrusta, css)
    if n != 6 or '@import' in css:
        sys.exit('ERROR: el estándar no trae las seis tipografías que se esperaban; revisa la copia.')
    return css

def leaflet(nombre):
    datos = (LEAFLET / nombre).read_bytes()
    if hashlib.sha256(datos).hexdigest() != HUELLAS[nombre]:
        sys.exit('ERROR: %s no es la copia fijada de Leaflet 1.9.4 (la huella no coincide).' % nombre)
    return datos.decode('utf-8').strip()

PIEZAS = [
    ('style',  'estandar-formularios-' + VERSION, estilos()),
    ('style',  'leaflet-1.9.4', leaflet('leaflet.min.css')),
    ('script', 'leaflet-1.9.4', leaflet('leaflet.min.js')),
    ('div',    'iconos-' + VERSION, (ESTANDAR / 'iconos' / 'sprite.svg').read_text(encoding='utf-8').strip()),
]
s = PROTO.read_text(encoding='utf-8')
for etiqueta, nombre, contenido in PIEZAS:
    patron = re.compile(r'(<%s data-tercero="%s"(?: hidden)?>).*?(</%s>)' % (etiqueta, re.escape(nombre), etiqueta), re.S)
    if len(patron.findall(s)) != 1:
        sys.exit('ERROR: el prototipo no tiene, una sola vez, el bloque «%s» de %s.' % (etiqueta, nombre))
    s = patron.sub(lambda m: m.group(1) + '\n' + contenido + '\n' + m.group(2), s)
PROTO.write_text(s, encoding='utf-8', newline='\n')
print('Estándar de formularios %s y Leaflet 1.9.4 incrustados: %.1f KB' % (VERSION, len(s.encode('utf-8')) / 1024))
