# -*- coding: utf-8 -*-
"""La revisión final, abierta y por bloques (DEC-276; antes plegada, M-10).

   Hasta la Versión 39 cada bloque mostraba una línea y guardaba el detalle a un
   clic. El estándar de formularios (FRM-05) pide lo contrario: que la persona
   lea, antes de enviar, todo lo que va a declarar. Lo que esta batería exige:
   1. Que nada quede escondido detrás de un clic.
   2. Que cada bloque se nombre y un bloque sin datos no se pinte.
   3. Que en teléfono siga siendo legible: sin desbordes y con alto acotado."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina16.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright

TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

PREPARA = """() => {
  cfg.validar = true;
  guarda('materia','rsu'); guarda('tiene_direccion','si');
  guarda('calle','Avenida Rio Churubusco'); guarda('num_ext','100');
  guarda('colonia','Del Carmen'); guarda('cp','04100');
  ponMarcador(19.3500, -99.1620);
  guarda('hechos','Todos los dias sacan escombro y lo tiran en la esquina desde hace tres semanas, y nadie lo recoge; el monton ya invade la banqueta y la gente tiene que bajarse a la calle.');
  guarda('es_estab','si'); guarda('temporalidad','recurrente');
  guarda('tipo_denunciado','empresa'); guarda('establecimiento','Constructora del Sur');
  guarda('identificacion','nombre'); guarda('nombre','Ana'); guarda('apellido_paterno','Ruiz');
  guarda('telefono','5512345678'); guarda('correo','ana@ejemplo.mx');
  guarda('dom_calle','Miguel Angel de Quevedo'); guarda('dom_num_ext','22');
  guarda('dom_colonia','Chimalistac'); guarda('dom_cp','01070');
  guarda('sexo_genero','mujer'); guarda('edad_rango','30-44');
  irA(6);
}"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    ctx = nav.new_context(viewport={'width':390,'height':760})
    pg = ctx.new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(700)
    pg.evaluate(PREPARA); pg.wait_for_timeout(500)

    b = pg.evaluate("""() => {
      const bs = [...document.querySelectorAll('#app .rev-bloque')];
      return {
        n: bs.length, plegables: document.querySelectorAll('#app details').length,
        titulos: bs.map(x => x.querySelector('h3').textContent.trim()),
        rotulados: bs.every(x => (document.getElementById(x.getAttribute('aria-labelledby')) || {}).textContent === x.querySelector('h3').textContent),
        ocultos: [...document.querySelectorAll('#app .rev-bloque dt, #app .rev-bloque dd')].filter(e => !e.offsetHeight).map(e => e.textContent),
        renglones: document.querySelectorAll('#app .rev-bloque dt').length, valores: document.querySelectorAll('#app .rev-bloque dd').length,
        texto: document.getElementById('app').innerText,
        desborde: document.documentElement.scrollWidth - innerWidth,
        alto: Math.round(document.querySelector('.tarjeta').getBoundingClientRect().height)
      };
    }""")
    afirma(b['n'] == 5, 'la revisión se reparte en %d bloques' % b['n'])
    afirma(b['plegables'] == 0 and b['ocultos'] == [], 'todo está a la vista: nada plegado ni oculto (%s)' % b['ocultos'][:3])
    afirma(all(b['titulos']) and b['rotulados'], 'cada bloque se nombra, también para lector de pantalla: %s' % b['titulos'])
    afirma(b['renglones'] >= 19 and b['renglones'] == b['valores'], 'con sus %d renglones, cada uno con su valor' % b['renglones'])
    afirma(all(x in b['texto'] for x in ('Churubusco', 'banqueta', 'Ana', 'Chimalistac', 'Miguel Angel')),
           'se leen sin tocar nada la dirección, el relato completo, quién denuncia y dónde se le notifica')
    afirma(b['desborde'] <= 0, 'en 390 px nada se sale a lo ancho (%d)' % b['desborde'])
    afirma(b['alto'] <= 3800, 'y cabe en %.1f pantallas de 760 px (%d px)' % (b['alto']/760.0, b['alto']))
    afirma('usa el botón «Editar» de su bloque' in b['texto'], 'la entrada dice cómo corregir')

    # Un bloque sin datos no se pinta: «Cómo llegó» solo existe en la captura.
    afirma(not any('llegó' in t for t in b['titulos']), 'un bloque que no aplica en esta ruta no se pinta')

    afirma(err == [], 'sin errores propios en consola: %s' % err[:2])
    pg.close(); nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
