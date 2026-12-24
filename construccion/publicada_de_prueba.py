# -*- coding: utf-8 -*-
"""Arma, para las pruebas, una copia de la version publicada que no sale a
internet (bloque 7 de la auditoria, A1-01; DEC-240).

docs/index.html es lo que la DGIVA ve en GitHub Pages: usa Leaflet para el
mapa y Nominatim para ubicar la direccion, donde el artefacto usa el mapa
vectorial de mapa_svg.js. Las baterias corrian solo sobre el artefacto, y las
funciones que mapa_svg.js sustituye ya se habian desfasado una vez. Esta copia
deja correr las del paso 2 tambien sobre la publicada, sin depender de la red:

1. Los mosaicos del mapa base se sustituyen por una imagen vacia, y la busqueda
   de direcciones devuelve lo que la prueba ponga en RESPUESTA_DIRECCIONES
   (vacio si no pone nada).
2. La politica de seguridad se vuelve a sellar con la huella de ese guion.

Leaflet, las tipografias y los iconos ya viajan dentro de la pagina (estandar de
formularios, DEC-275): no hay nada mas que sustituir.

No toca docs/index.html: la copia vive en construccion/publicada-pruebas.html
y git la ignora, como al artefacto. pruebas.py la arma antes de correr.
"""
import os, pathlib, sys

from sello_csp import endurece

RAIZ    = pathlib.Path(os.path.abspath(__file__)).parent.parent
ORIGEN  = RAIZ / 'docs' / 'index.html'
DESTINO = RAIZ / 'construccion' / 'publicada-pruebas.html'

s = ORIGEN.read_text(encoding='utf-8')
SIN_RED = """<script>
/* Solo en la copia de pruebas (publicada_de_prueba.py): sin red. Los mosaicos
   son una imagen vacia y la busqueda de direcciones contesta lo que ponga la
   prueba. */
L.TileLayer.prototype.getTileUrl = function(){ return 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'; };
window.RESPUESTA_DIRECCIONES = [];
(function(fetchOriginal){
  window.fetch = function(url){
    if(String(url).indexOf('https://nominatim.openstreetmap.org/') === 0){
      return Promise.resolve(new Response(JSON.stringify(window.RESPUESTA_DIRECCIONES), {headers: {'Content-Type': 'application/json'}}));
    }
    return fetchOriginal.apply(this, arguments);
  };
})(window.fetch);
</script>"""
LEAFLET = '<script data-tercero="leaflet-1.9.4">'
if s.count(LEAFLET) != 1:
    sys.exit('ERROR: docs/index.html no trae Leaflet dentro.')
fin = s.index('</script>', s.index(LEAFLET)) + len('</script>')
s = endurece(s[:fin] + '\n' + SIN_RED + s[fin:])

DESTINO.write_text(s, encoding='utf-8', newline='\n')
print('publicada-pruebas.html: %.1f KB, sin red' % (len(s.encode('utf-8')) / 1024))
