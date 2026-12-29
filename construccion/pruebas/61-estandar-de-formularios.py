# -*- coding: utf-8 -*-
"""El formulario sobre el Estándar de formularios del SIA 1.10.2 (DEC-276, DEC-280, DEC-283).

   1. El estándar que lleva la página es, al carácter, el de
      construccion/terceros/: nadie lo editó dentro del prototipo.
   2. La página no trae código ni estilos dentro de las etiquetas, y el
      despachador no ejecuta lo que no está en su lista de acciones.
   3. La versión publicada solo admite sus propios guiones, y de verdad
      bloquea uno ajeno; no pide nada a internet al abrir.
   4. El avance guardado en el navegador no lleva datos personales ni el
      consentimiento, y uno de una versión anterior se limpia al retomarlo.
   5. Con el teclado, las flechas recorren las respuestas sin perder el foco.
   6. «Continuar» con el punto fuera de la Ciudad no se apaga: explica.
   7. Cada campo declara para qué se usa y, si es personal, su finalidad.
   8. En la captura por personal, el navegador no sugiere los datos de quien
      captura como si fueran de quien denuncia."""
import os, pathlib, re, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
PROTO = RAIZ.parent / 'prototipo' / 'prototipo-denuncia-ambiental-sedema.html'
PUBLICADA = RAIZ / 'publicada-pruebas.html'
ESTANDAR = RAIZ / 'terceros' / 'estandar-formularios-1.10.2'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

s = PROTO.read_text(encoding='utf-8')

# ---- 1. El estándar, completo y sin tocar ----
def sin_blancos(t): return re.sub(r'\s+', '', t)
bloque = sin_blancos(re.search(r'<style data-tercero="estandar-formularios-1\.10\.2">(.*?)</style>', s, re.S).group(1))
hojas = sorted((ESTANDAR / 'css').glob('*.css')) + sorted((ESTANDAR / 'modulos').glob('*.css'))
def cotejable(t): return sin_blancos(re.sub(r'@font-face\s*\{.*?\}', '', t, flags=re.S))   # las fuentes van incrustadas
distintas = [h.name for h in hojas if cotejable(h.read_text(encoding='utf-8')) not in cotejable(bloque)]
afirma(len(hojas) == 13 and distintas == [], 'las trece hojas del estándar están completas y sin cambios: %s' % distintas)

# ---- 2. Nada de código dentro de las etiquetas ----
propio = re.sub(r'<(style|script) data-tercero="[^"]+">.*?</\1>', ' ', s, flags=re.S)
en_linea = re.findall(r'<[a-z][^<>]*?\s(on(?:click|input|change|blur|focus|keydown|paste|mousedown|drop|dragover|dragleave|load|error)=|style=\\?")', propio)
afirma(en_linea == [], 'ninguna etiqueta trae código ni estilos en línea: %s' % en_linea[:3])
acciones = set(re.findall(r'^  (\w+):|, (\w+): (?:directa|function)', propio[propio.index('var ACCIONES = {'):propio.index('function archivosDe')], re.M))
acciones = {a or b for a, b in acciones}
pedidas = set()
for orden in re.findall(r'data-(?:clic|entrada|cambio|foco|salida|tecla|pegado|presion|arrastra)="([A-Za-z][^"]*)"', propio):
    pedidas |= {re.split(r"[|']", x)[0].strip() for x in orden.split(';')}
pedidas -= {''}
afirma(len(pedidas) > 40 and pedidas <= acciones, 'las %d acciones que piden los controles existen en la lista: %s' % (len(pedidas), sorted(pedidas - acciones)))

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1100,'height':900}).new_page()
    err, red = [], []
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.on('request', lambda r: red.append(r.url) if r.url.startswith('http') else None)
    pg.goto(PUBLICADA.as_uri()); pg.wait_for_timeout(700)

    fuera = pg.evaluate("""() => { const b = document.createElement('button'); b.id = 'ajeno';
      b.setAttribute('data-clic', 'alert|1;constructor|x;borraBorrador'); document.body.appendChild(b); window.tocado = false;
      const o = borraBorrador; window.borraBorrador = () => { window.tocado = true; }; b.click(); window.borraBorrador = o; b.remove(); return window.tocado; }""")
    afirma(fuera is False, 'el despachador ignora una acción que no está en su lista')

    # ---- 3. Política de seguridad de la versión publicada ----
    politica = pg.evaluate("() => document.querySelector('meta[http-equiv=\"Content-Security-Policy\"]').content")
    afirma("'unsafe-inline'" not in politica and "'unsafe-eval'" not in politica and 'sha256-' in politica, 'la versión publicada solo admite guiones y estilos con huella')
    afirma(err == [] and red == [], 'abre sin errores y sin pedir nada a internet: %s %s' % (err[:2], red[:2]))
    ajeno = pg.evaluate("""() => { window.entro = false; const g = document.createElement('script'); g.textContent = 'window.entro = true';
      document.body.appendChild(g); const d = document.createElement('div'); d.innerHTML = '<img src="data:," onerror="window.entro = true">'; document.body.appendChild(d);
      return new Promise(ok => setTimeout(() => { g.remove(); d.remove(); ok(window.entro); }, 300)); }""")
    afirma(ajeno is False and any('Content Security Policy' in e for e in err), 'y bloquea de verdad un guion ajeno, también el de una imagen rota')
    err.clear()
    afirma(pg.evaluate("""() => esc("<b title='x\\"'>&")""") == '&lt;b title=&#39;x&quot;&#39;&gt;&amp;', 'lo escrito por la persona se neutraliza antes de pintarse, comillas simples incluidas')

    # ---- 4. El avance guardado, sin datos personales ----
    g = pg.evaluate("""() => { cargaEscenario('urbano'); irA(6); guardaBorrador(); const b = JSON.parse(localStorage.getItem(CLAVE_BORRADOR));
      const sens = Object.keys(OBLIG).filter(esSensible);
      return {sens, quedan: Object.keys(b.estado).filter(k => b.estado[k] && (sens.includes(k) || k === 'privacidad' || k === 'verificacion')),
              conserva: !!b.estado.hechos && !!b.estado.materia && !!b.estado.calle, crudo: localStorage.getItem(CLAVE_BORRADOR),
              nombre: val('nombre'), correo: val('correo'), tel: val('telefono')}; }""")
    afirma({'nombre', 'apellido_paterno', 'correo', 'telefono', 'dom_calle', 'dom_colonia'} <= set(g['sens']), 'identidad, contacto y domicilio están declarados sensibles (%d campos)' % len(g['sens']))
    afirma(g['quedan'] == [] and all(g[k] and g[k] not in g['crudo'] for k in ('nombre', 'correo', 'tel')), 'el avance guardado no lleva ninguno, ni el consentimiento: %s' % g['quedan'])
    afirma(g['conserva'], 'y conserva lo demás: materia, lugar y hechos')
    v = pg.evaluate("""() => { localStorage.setItem(CLAVE_BORRADOR, JSON.stringify({estado:{materia:'rsu', hechos:'Tiran basura', nombre:'Fulana', correo:'fulana@ejemplo.local', privacidad:'si'}, paso:6, t:Date.now()}));
      estado = {}; irA(0); const aviso = document.getElementById('franjaBorrador').innerText, alAbrir = localStorage.getItem(CLAVE_BORRADOR);
      document.querySelector('#franjaBorrador [data-clic=retomaBorrador]').click(); guardaBorrador();
      return {aviso, alAbrir, paso, nombre: val('nombre'), hechos: val('hechos'), crudo: localStorage.getItem(CLAVE_BORRADOR)}; }""")
    afirma('Escribirás de nuevo tu nombre, contacto y domicilio' in v['aviso'], 'la portada dice qué se escribe de nuevo')
    afirma(not re.search(r'(sin|salvo) (tus )?datos personales', propio), 'y ningún texto promete que el avance va sin datos personales: el lugar y los hechos sí se guardan (DEC-278)')
    afirma('fulana' not in v['alAbrir'].lower() and 'privacidad' not in v['alAbrir'] and 'Tiran basura' in v['alAbrir'],
           'y un avance de una versión anterior pierde los datos personales al abrir la página, aunque no se retome')
    afirma(v['paso'] == 5 and not v['nombre'] and v['hechos'] == 'Tiran basura' and 'fulana' not in v['crudo'].lower(),
           'un avance de una versión anterior se retoma sin sus datos personales y en el paso 5: %s' % v['paso'])

    # ---- 5. Teclado en las respuestas ----
    pg.evaluate("() => { estado = {}; cfg.validar = true; guarda('materia','rsu'); irA(3); }")
    pg.focus('#f_temporalidad_unico'); pg.keyboard.press('Space'); pg.keyboard.press('ArrowDown'); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(100)
    t = pg.evaluate("() => ({v: val('temporalidad'), foco: document.activeElement.id})")
    afirma(t == {'v': 'permanente', 'foco': 'f_temporalidad_permanente'}, 'las flechas recorren las tres respuestas sin perder el foco: %s' % t)

    # ---- 6. El punto fuera de la Ciudad ----
    pg.evaluate("() => { cargaEscenario('urbano'); irA(2); ponMarcador(19.05, -98.2); }"); pg.wait_for_timeout(300)
    c = pg.evaluate("""() => { const b = document.querySelector('#app [data-clic="continua|2"]'); const r = {dis: b.disabled, aria: b.getAttribute('aria-disabled')}; b.click();
      r.paso = paso; r.dice = /fuera de los límites/.test(document.getElementById('app').innerText); return r; }""")
    afirma(c == {'dis': False, 'aria': 'true', 'paso': 2, 'dice': True}, 'con el punto fuera de la Ciudad, «Continuar» no avanza y la pantalla dice por qué: %s' % c)

    # ---- 7. Uso y finalidad de cada campo ----
    sin = pg.evaluate("""() => { const malos = new Set(); cargaEscenario('urbano'); for(let n = 2; n <= 5; n++){ irA(n);
      document.querySelectorAll('#app [id^=c_]').forEach(e => { const k = e.id.slice(2), o = OBLIG[k]; if(!o) return;
        if(e.dataset.campo !== k || !e.dataset.uso || (o.dp && !e.dataset.finalidad) || (esSensible(k) !== e.hasAttribute('data-sensible'))) malos.add(k); }); } return [...malos]; }""")
    afirma(sin == [], 'cada campo declara su uso y, si es personal, su finalidad: %s' % sin)

    # ---- 8. Autollenado ----
    au = pg.evaluate("""() => { const lee = () => { irA(5); return [...document.querySelectorAll('#app .control:not(textarea)')].filter(e => e.type !== 'date').map(e => e.getAttribute('autocomplete')); };
      cargaEscenario('urbano'); const ciudadano = lee(); cfg.captura = true; const captura = lee(); cfg.captura = false; return {ciudadano, captura}; }""")
    afirma(None not in au['ciudadano'] and 'given-name' in au['ciudadano'] and 'email' in au['ciudadano'], 'quien denuncia recibe las sugerencias de su navegador')
    afirma(len(au['captura']) > 5 and set(au['captura']) == {'off'}, 'y en la captura por personal se apagan todas: %s' % set(au['captura']))

    afirma(err == [], 'sin errores propios en consola: %s' % err[:2])
    pg.close(); nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
