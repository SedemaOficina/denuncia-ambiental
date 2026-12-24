# -*- coding: utf-8 -*-
"""La pantalla de revisión: todo se puede corregir (DEC-85, DEC-276).

   Tenía veinticuatro renglones y sólo siete con botón de corregir, sin regla
   visible: lo que parecía es que el resto no se podía cambiar. Desde DEC-276
   el botón es uno por bloque —FRM-05 del estándar— y aterriza en el primer
   dato de ese bloque, no al principio del paso; lo que calcula el punto del
   mapa sigue diciendo por qué no se corrige ahí."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina08.html'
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
  guarda('hechos','Todos los dias sacan escombro y lo tiran en la esquina desde hace tres semanas, y nadie lo recoge.');
  guarda('es_estab','si'); guarda('temporalidad','recurrente');
  guarda('identificacion','nombre'); guarda('nombre','Ana'); guarda('apellido_paterno','Ruiz');
  guarda('telefono','5512345678'); guarda('correo','ana@ejemplo.mx');
  guarda('sexo_genero','mujer'); guarda('edad_rango','30-44');
  irA(6);
}"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1100,'height':900}).new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(700)
    pg.evaluate(PREPARA); pg.wait_for_timeout(500)

    r = pg.evaluate("""() => {
      const bs = [...document.querySelectorAll('#app .rev-bloque')], dts = [...document.querySelectorAll('#app .rev-bloque dt')];
      return {total: dts.length, bloques: bs.length,
              sinBoton: bs.filter(b => b.querySelectorAll('.rev-titulo button').length !== 1).map(b => b.id),
              nombres: bs.map(b => b.querySelector('.rev-titulo button').textContent.replace(/\\s+/g,' ').trim()),
              porRenglon: document.querySelectorAll('#app .rev-bloque dt button').length,
              derivados: dts.filter(d => d.querySelector('.derivado')).map(d => d.textContent.replace(/\\s+/g,' ').trim())};
    }""")
    # 19 renglones desde DEC-191: sale el renglón de permisos.
    afirma(r['total'] >= 19, 'la revisión resume %d renglones' % r['total'])
    afirma(r['bloques'] == 5 and r['sinBoton'] == [], 'cada uno de los %d bloques lleva su «Editar»: %s' % (r['bloques'], r['sinBoton']))
    afirma(len(set(r['nombres'])) == 5 and all(n.startswith('Editar ') for n in r['nombres']),
           'y cada botón dice qué bloque corrige, para lector de pantalla: %s' % r['nombres'])
    afirma(r['porRenglon'] == 0, 'sin botones sueltos por renglón (%d)' % r['porRenglon'])
    # Tres desde DEC-118: la alcaldía que atiende se dice aparte de la de la
    # dirección, como dato del punto, junto al tipo de suelo y el área.
    afirma(len(r['derivados']) == 3 and any(d.startswith('Alcaldía que atiende') for d in r['derivados']),
           'sólo los tres datos que calcula el punto se explican en vez de editarse: %s' % r['derivados'])

    # Corregir aterriza en el dato, no al principio del paso.
    for bloque, paso, campo in [('lugar', 2, 'f_tiene_direccion_si'), ('hechos', 3, 'f_hechos'), ('quien', 5, 'f_identificacion_nombre')]:
        pg.evaluate(PREPARA); pg.wait_for_timeout(350)
        pg.locator('#rb_%s .rev-titulo button' % bloque).click(); pg.wait_for_timeout(450)
        estado = pg.evaluate("() => ({paso: paso, foco: document.activeElement.id})")
        afirma(estado['paso'] == paso and estado['foco'] == campo,
               '«Editar» del bloque «%s» lleva al paso %d y deja el cursor en su primer dato: %s' % (bloque, paso, estado))
    pg.evaluate(PREPARA); pg.wait_for_timeout(350)
    pg.locator('#rb_materia .rev-titulo button').click(); pg.wait_for_timeout(300)
    afirma(pg.evaluate("() => paso") == 1, '«Editar» de la materia lleva al paso 1')

    afirma(err == [], 'sin errores propios en consola: %s' % err[:2])
    pg.close(); nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
