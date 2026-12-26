# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: la cuenta y el menú lateral estándar
   (estandares-sia/barra-lateral v1.4, DEC-263, que modifica DEC-260).

   1. La cuenta vive al pie del menú: iniciales —sin foto (D7)—, nombre y
      perfil, que llevan a «Mi perfil», y «Cerrar sesión». Al cambiar de
      perfil, cambia.
   2. «Mi perfil» muestra los datos de la cuenta: nombre, correo, perfil,
      dirección general, área de la que depende y cargo, los mismos del
      personal registrado.
   3. «Cerrar sesión» deja el menú sólo con Ayuda y «Iniciar sesión», que
      vuelve a entrar; el foco no se pierde.
   4. Uso diario: a 1700 px arranca expandida, de 1024 a 1599 px plegada; al
      abrirla ahí va encima del contenido y Escape la pliega con el foco en
      su botón. La marca de la pantalla actual va en aria-current.
   5. En teléfono el menú se abre con «Menú», se cierra con Escape y al elegir
      una pantalla; nada se desplaza a lo ancho; sin errores en consola."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
# Lo único que la maqueta pide a internet son las tipografías; si no cargan, no
# es un error de la maqueta. Chrome no pone la dirección en el texto del aviso:
# se lee de su ubicación.
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')

CUENTA = """() => { const c = document.getElementById('sb-cuenta'), id = c.querySelector('.sb-id');
  return {avatar: id.querySelector('.sb-avatar').textContent, nombre: id.querySelector('.sb-cuenta-nombre').textContent,
    rol: id.querySelector('.sb-cuenta-rol').textContent, liga: id.getAttribute('href'),
    salir: (c.querySelector('[data-accion=salir]') || {}).textContent}; }"""
PERFIL = """() => Object.fromEntries([...document.querySelectorAll('#pantalla .ficha > div')].map(x => [x.querySelector('dt').textContent, x.querySelector('dd').textContent]))"""

def iniciales(nombre):
    return ''.join(w[0] for w in nombre.split() if w[0].isupper())[:2]

def abre(nav, ancho, alto=900):
    pg = nav.new_context(viewport={'width': ancho, 'height': alto}).new_page()
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(400)
    return pg

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1700,'height':900}).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(500)
    perfiles = pg.evaluate("() => PERFILES.map(p => ({id: p.id, nom: p.nom, rol: p.rol, area: p.area || ''}))")
    personal = pg.evaluate("() => PERSONAL")
    unidades = pg.evaluate("() => Object.fromEntries(ESTRUCTURA.map(u => [u.id, u.nom]))")

    # ---- 1 y 2. Cada perfil, su cuenta y Mi perfil ----
    malos = []
    for p in perfiles:
        pg.evaluate("(id) => { cambiaPerfil(id); }", p['id']); pg.wait_for_timeout(60)
        c = next((x for x in personal if x['perfil'] == p['rol'] and x['dg'] == p['area'] and x['cuenta'] == 'activa'), None)
        v = pg.evaluate(CUENTA)
        esperado = c and {'avatar': iniciales(c['nombre']), 'nombre': c['nombre'], 'rol': p['nom'], 'liga': '#/perfil', 'salir': 'Cerrar sesión'}
        if v != esperado: malos.append((p['id'], v, esperado))
        pg.click('#sb-cuenta .sb-id'); pg.wait_for_timeout(60)
        datos = pg.evaluate(PERFIL)
        esp = c and {'Nombre': c['nombre'], 'Correo institucional': c['correo'], 'Perfil': p['nom'],
                     'Dirección general': c['dg'] or 'Toda la Secretaría', 'Área de la que depende': unidades.get(c['area'], c['area']), 'Cargo': c['cargo']}
        if datos != esp: malos.append((p['id'] + ' · Mi perfil', datos, esp))
    afirma(not malos, 'cada perfil tiene su cuenta al pie del menú —iniciales, nombre y perfil— y «Mi perfil» muestra sus datos: %s' % malos[:1])
    r = pg.evaluate("() => [location.hash, document.querySelector('#sb-cuenta .sb-id').getAttribute('aria-current'), document.querySelector('#pantalla h2').textContent]")
    afirma(r == ['#/perfil', 'page', 'Mi perfil'], 'la cuenta lleva a «Mi perfil» y se marca como la pantalla actual: %s' % r)
    afirma(len({iniciales(x['nombre']) for x in personal}) > 1 and all(iniciales(x['nombre']) for x in personal), 'cada cuenta de prueba tiene sus iniciales en lugar de foto')
    afirma(pg.evaluate("() => document.querySelectorAll('header, [role=menu], .usuario-boton').length") == 0,
           'no queda otra cuenta arriba ni menús con role="menu": la barra es el único lugar')

    # ---- 3. Cerrar e iniciar sesión ----
    pg.click('#sb-cuenta [data-accion=salir]'); pg.wait_for_timeout(80)
    r = pg.evaluate("""() => [[...document.querySelectorAll('#sb-nav .sb-item')].map(a => a.textContent), document.querySelector('#pantalla h2').textContent,
      document.activeElement.classList.contains('sb-entrar'), document.getElementById('sb-estado').textContent]""")
    afirma(r == [['Ayuda'], 'Inicia sesión', True, 'Sesión cerrada.'], '«Cerrar sesión» deja sólo Ayuda e «Iniciar sesión», con el foco ahí y el aviso: %s' % r)
    pg.click('#sb-cuenta [data-accion=entrar]'); pg.wait_for_timeout(80)
    afirma(pg.evaluate("() => document.activeElement.id") == 'x-correo', '«Iniciar sesión» lleva al campo del correo (DEC-282)')
    pg.click('.tarjeta-acceso [type=submit]'); pg.wait_for_timeout(80)
    r = pg.evaluate("() => [document.querySelectorAll('#sb-nav .sb-item').length > 1, document.activeElement.tagName]")
    afirma(r == [True, 'H2'], 'al entrar vuelve el menú completo, con el foco en el título: %s' % r)

    # ---- 4. Abierta, contraída y encima (barra lateral v1.6, DEC-274) ----
    SB = "() => [document.querySelector('.app').dataset.sb, document.querySelector('.sb-colapsar').getAttribute('aria-expanded')]"
    afirma(pg.evaluate(SB) == ['expandida', 'true'], 'a 1700 px, en Inicio, la barra arranca abierta')
    afirma(err == [], 'sin errores en consola: %s' % err[:2])
    med = abre(nav, 1280)
    afirma(med.evaluate(SB) == ['expandida', 'true'], 'a 1280 px, en Inicio, también arranca abierta: %s' % med.evaluate(SB))
    med.click('.sb-item[href="#/bandeja"]'); med.wait_for_timeout(250); med.mouse.move(900, 600); med.wait_for_timeout(600)
    afirma(med.evaluate(SB) == ['colapsada', 'false'], 'en la bandeja, que tiene once columnas, se contrae para dejarle el ancho: %s' % med.evaluate(SB))
    afirma(med.evaluate("() => [...document.querySelectorAll('.sb [aria-current=page]')].map(a => a.getAttribute('href'))") == ['#/bandeja'],
           'en el menú, la pantalla actual se marca con aria-current, y sólo ella')
    ENCIMA = """() => { const a = document.querySelector('.sb').getBoundingClientRect(), c = document.querySelector('.contenido').getBoundingClientRect();
      return [document.querySelector('.app').dataset.sb, a.right > c.left]; }"""
    med.focus('.sb-item[aria-controls="sb-sub-pendientes"]'); med.keyboard.press('Enter'); med.wait_for_timeout(250)
    r = med.evaluate(ENCIMA) + [med.evaluate("() => !document.getElementById('sb-sub-pendientes').hidden")]
    afirma(r == ['encima', True, True], 'contraída, «Pendientes» la abre encima del contenido, sin empujarlo, con sus listas: %s' % r)
    med.keyboard.press('Escape'); med.wait_for_timeout(150)
    r = med.evaluate("() => [document.querySelector('.app').dataset.sb, document.activeElement.classList.contains('sb-colapsar')]")
    afirma(r == ['colapsada', True], 'Escape la contrae y el foco vuelve a su botón: %s' % r)
    med.mouse.move(30, 500); med.wait_for_timeout(500)
    r = [med.evaluate(ENCIMA)]
    med.mouse.move(900, 600); med.wait_for_timeout(600)
    r.append(med.evaluate(ENCIMA)[0])
    afirma(r == [['encima', True], 'colapsada'], 'al pasar el ratón se abre encima y al salir se contrae: %s' % r)
    # Safari avisa tarde que el ratón salió: aquí se imita que entró a la barra
    # todavía ancha, en x = 200, y que nunca llegó el aviso de salida.
    r = []
    for x in (200, 30):
        med.evaluate("(x) => { BARRA.aside.dispatchEvent(new MouseEvent('mouseenter', {clientX: x})); }", x); med.wait_for_timeout(350)
        r.append(med.evaluate("() => BARRA.app.dataset.sb"))
    med.evaluate("() => fijaBarra('colapsada', false)")
    afirma(r == ['colapsada', 'encima'], 'si el ratón quedó fuera cuando la barra terminó de contraerse, no se abre sola: %s' % r)
    # Y si entró cuando se contraía y siguió hacia adentro, sí se abre.
    r = []
    for x in (200, 150, 90):
        med.mouse.move(900, 600); med.evaluate("() => fijaBarra('expandida', false)"); med.wait_for_timeout(500)
        med.evaluate("() => fijaBarra('colapsada', false)"); med.mouse.move(x, 500); med.mouse.move(30, 500); med.wait_for_timeout(500)
        r.append(med.evaluate("() => BARRA.app.dataset.sb"))
    med.mouse.move(900, 600); med.wait_for_timeout(600); r.append(med.evaluate("() => BARRA.app.dataset.sb"))
    afirma(r == ['encima'] * 3 + ['colapsada'], 'si entró mientras se contraía y siguió hacia adentro, se abre, y al salir se contrae: %s' % r)

    # ---- 5. Teléfono ----
    tel = abre(nav, 390, 760)
    r = tel.evaluate("() => [document.querySelector('.app').dataset.movil, getComputedStyle(document.querySelector('.sb-abrir')).display !== 'none']")
    afirma(r == ['cerrada', True], 'a 390 px el menú arranca cerrado y se ve el botón «Menú»: %s' % r)
    tel.click('.sb-abrir'); tel.wait_for_timeout(250)
    r = tel.evaluate("() => [document.querySelector('.app').dataset.movil, document.querySelector('.sb-abrir').getAttribute('aria-expanded'), document.querySelector('#sb-nav .sb-item').getBoundingClientRect().height > 0]")
    afirma(r == ['abierta', 'true', True], '«Menú» lo abre y lo dice: %s' % r)
    tel.keyboard.press('Escape'); tel.wait_for_timeout(150)
    r = tel.evaluate("() => [document.querySelector('.app').dataset.movil, document.activeElement.classList.contains('sb-abrir')]")
    afirma(r == ['cerrada', True], 'Escape lo cierra y el foco vuelve a «Menú»: %s' % r)
    tel.click('.sb-abrir'); tel.wait_for_timeout(250)
    tel.click('.sb-item[href="#/bandeja"]'); tel.wait_for_timeout(250)
    r = tel.evaluate("() => [document.querySelector('.app').dataset.movil, location.hash, document.documentElement.scrollWidth - innerWidth]")
    afirma(r[0] == 'cerrada' and r[1] == '#/bandeja' and r[2] <= 0, 'al elegir una pantalla el menú se cierra, y nada se desplaza a lo ancho: %s' % r)
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
