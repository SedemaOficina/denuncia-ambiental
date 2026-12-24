# -*- coding: utf-8 -*-
"""Datos accesorios del lugar, geolocalizacion con encuadre propio y recorrido
   completo sin errores de consola.

   El bloque nació plegado (DEC-44) y dejó de estarlo (DEC-51): al fundirse los
   dos campos de referencias en uno, bajó de siete campos a tres, y a ese tamaño
   esconderlos costaba más de lo que ahorraba. Lo que se conserva de aquella
   decisión es que «opcional» se dice una vez en el encabezado y no campo por
   campo. Estas comprobaciones siguen el cambio; no se borran."""
import os, pathlib
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
import json, sys

HTML = '<!doctype html><html lang="es"><head><meta charset="utf-8">' + RUTA.read_text(encoding='utf-8') + '</body></html>'
TMP.write_text(HTML, encoding='utf-8')

fallos, notas = [], []
def afirma(cond, msg):
    (notas if cond else fallos).append(('OK  ' if cond else 'FALLA ') + msg)

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    ctx = nav.new_context(viewport={'width':390,'height':844})
    pg = ctx.new_page()
    errores = []
    EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
    def es_propio(t): return not any(x in t for x in EXTERNO)
    pg.on('console', lambda m: errores.append(m.text) if m.type=='error' and es_propio(m.text) else None)
    pg.on('pageerror', lambda e: errores.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri())
    pg.wait_for_timeout(700)

    # --- Llegar al paso 2 ---
    pg.evaluate("guarda('materia','residuos'); guarda('resp_tipo','desconocido'); guarda('tiene_direccion','si'); irA(2)")
    pg.wait_for_timeout(400)
    afirma(pg.locator('#app').inner_text().find('Dónde') >= 0 or pg.locator('h2').first.inner_text() != '', 'paso 2 renderiza')

    # --- 1. Los campos accesorios son parte de la direccion ---
    pos = pg.evaluate("""() => {
      const yy = id => { const e=document.getElementById(id); return e? Math.round(e.getBoundingClientRect().top+window.scrollY):null; };
      const m = document.getElementById('mapa');
      return {num: yy('f_num_ext'), cp: yy('f_cp'), e1: yy('f_entre_calles'), refs: yy('f_referencias'),
              mapa: m ? Math.round(m.getBoundingClientRect().top+window.scrollY) : null,
              cajas: document.querySelectorAll('.bloque-opcional, .enc-opcional, .cuerpo-opcional').length,
              campos: ['entre_calles','referencias'].map(k=>!!document.getElementById('f_'+k))};
    }""")
    afirma(all(pos['campos']), 'los tres campos accesorios estan a la vista: %s' % pos['campos'])
    afirma(pos['cajas'] == 0, 'no quedan cajas ni encabezados de bloque plegable (%d)' % pos['cajas'])
    # Orden de dictado (DEC-124): entre que calles va tras el numero, y la
    # descripcion del sitio al final, antes del mapa.
    afirma(pos['num'] < pos['e1'] < pos['cp'] < pos['refs'] < pos['mapa'],
           'orden de dictado: numero < entre calles %s < CP %s < como se reconoce %s < mapa %s'
           % (pos['e1'], pos['cp'], pos['refs'], pos['mapa']))

    # --- 2. Aqui «opcional» si distingue, y por eso se marca ---
    marcas = pg.evaluate("""() => {
      const prev = cfg.validar; cfg.validar = true; render();
      const r = ['calle','entre_calles','referencias'].map(k => {
        const c = document.getElementById('c_'+k);
        if(!c) return 'ausente';
        const t = c.innerText;
        if(t.toLowerCase().includes('opcional')) return 'DICE OPCIONAL';
        return c.querySelector('.marca-oblig') ? 'obligatorio' : 'opcional';
      });
      cfg.validar = prev; render();
      return r;
    }""")
    # Desde DEC-275 solo lo obligatorio lleva marca (modifica DEC-191).
    # Desde DEC-202 «¿Cómo se reconoce el sitio?» es obligatorio también con dirección.
    afirma(marcas == ['obligatorio','opcional','obligatorio'],
           'la calle y cómo se reconoce el sitio llevan asterisco; entre calles, sin marca (DEC-275): %s' % marcas)

    # --- 3. Lo capturado se conserva al volver al paso ---
    pg.fill('#f_referencias', 'Frente a la escuela primaria')
    pg.evaluate("irA(1)"); pg.wait_for_timeout(250)
    pg.evaluate("irA(2)"); pg.wait_for_timeout(300)
    afirma(pg.input_value('#f_referencias') == 'Frente a la escuela primaria',
           'el dato capturado sobrevive a salir y volver al paso')

    # --- 4. Ninguno es obligatorio cuando hay direccion ---
    oblig = pg.evaluate("ks => ks.filter(k => OBLIG[k] && esObligatorio(k))",
                        ['entre_calles','referencias'])
    afirma(oblig == ['referencias'], 'con direccion, entre calles es opcional y la referencia del sitio obligatoria (DEC-202): %s' % oblig)

    # --- 5. Coordenadas o enlace de mapa pegados (DEC-67, DEC-69) ---
    # La deteccion de ubicacion del dispositivo se retiro por completo: el
    # formulario no debe pedir ese permiso ni tocar esa API. En su lugar, la
    # persona pega lo que ya tiene, y el enlace se LEE aqui, sin salir a la red.
    afirma(pg.locator('button.btn-enlace', has_text='donde estoy ahora').count() == 0,
           'no queda el boton que pedia la ubicacion del dispositivo')
    afirma(pg.evaluate("() => typeof estoyEnElLugar") == 'undefined',
           'la funcion de geolocalizacion se elimino')
    # Sin el codigo de terceros: en la copia de la version publicada va Leaflet,
    # que trae su propia funcion de ubicacion aunque el formulario no la use.
    afirma(pg.evaluate("""() => { const c = document.documentElement.cloneNode(true);
      c.querySelectorAll('script[data-tercero]').forEach(s => s.remove());
      return c.outerHTML.indexOf('navigator.geolocation') < 0; }"""),
           'el codigo ya no menciona la API de geolocalizacion')
    afirma(pg.locator('#f_coord_pegar').count() == 1,
           'existe el campo para pegar coordenadas o un enlace de mapa')

    peticiones = []
    pg.on('request', lambda r: peticiones.append(r.url) if ('google' in r.url or 'goo.gl' in r.url) else None)

    casos = [('19.3579, -99.1610', True), ('19.3579 -99.1610', True),
             ('https://www.google.com/maps/@19.2938,-99.1930,17z', True),
             ('https://www.google.com/maps?q=19.4326,-99.1332', True),
             ('https://www.google.com/maps/place/X/@19.2938,-99.1930,17z/data=!3d19.2938!4d-99.1930', True),
             ('https://maps.app.goo.gl/AbCdEf', False),
             ('Avenida Chapultepec 440', False), ('', False)]
    for t, esperado in casos:
        r = pg.evaluate("t => leeCoordenadas(t)", t)
        afirma((r is not None) == esperado,
               'se %s coordenada en «%s»' % ('lee' if esperado else 'rechaza', (t[:46] or '(vacío)')))

    r = pg.evaluate("""() => { ['lat','lon'].forEach(k=>guarda(k,''));
        guarda('coord_pegar','https://www.google.com/maps/@19.2938,-99.1930,17z'); colocaPorTexto();
        return {lat: val('lat'), capa: val('capa_nombre'), alc: val('alcaldia')}; }""")
    pg.wait_for_timeout(400)
    afirma(r['lat'] != '' and abs(float(r['lat']) - 19.2938) < 0.001,
           'pegar un enlace de Google Maps coloca el punto (lat=%s)' % r['lat'])
    afirma(r['capa'] == 'Bosque de Tlalpan', 'y el cruce con las capas se resuelve sobre ese punto (%s)' % r['capa'])
    # DEC-72 invierte la regla anterior: la alcaldia ya no se escribe, la
    # determina el punto. Antes habia dos -la escrita y la calculada-, el
    # turnado usaba una y el acuse mostraba la otra, y podia enviarse una
    # denuncia que dijera Coyoacan y se turnara como Tlalpan.
    afirma(r['alc'] == 'Tlalpan', 'el punto determina la alcaldia (%s)' % r['alc'])
    coherente = pg.evaluate("""() => {
      guarda('calle','Av. Mexico'); guarda('num_ext','10');
      guarda('alcaldia_dir','Coyoacán'); guarda('colonia','Del Carmen'); guarda('cp','04100');
      guarda('tiene_direccion','si');
      ponMarcador(19.2938, -99.1930);
      irA(6);
      const dts = [...document.querySelectorAll('#app .rev-bloque dt')].map(e => e.textContent.replace('Editar','').trim());
      const dds = [...document.querySelectorAll('#app .rev-bloque dd')].map(e => e.textContent.trim());
      const o = {}; dts.forEach((k,i) => o[k] = dds[i]);
      irA(2);
      return {lugar: o['Lugar de los hechos'], alc: val('alcaldia'), atiende: o[Object.keys(o).find(k => k.indexOf('Alcaldía que atiende') === 0)] || '',
              marca: val('alcaldia_discrepa'),
              hayCampoAlcaldia: !!document.getElementById('f_alcaldia')};
    }""")
    pg.wait_for_timeout(300)
    # DEC-118 vuelve a preguntar la alcaldia, pero como parte de la direccion
    # (f_alcaldia_dir) y sin tocar la que decide el turnado. Lo que DEC-72
    # corrigio fue que la diferencia se callara; eso es lo que se vigila.
    afirma(not coherente['hayCampoAlcaldia'], 'la alcaldia del turnado sigue sin preguntarse')
    afirma('Coyoacán' in coherente['lugar'], 'la direccion lleva su propia alcaldia: «%s»' % coherente['lugar'])
    afirma(coherente['atiende'].startswith(coherente['alc']) and 'no coincide' in coherente['atiende'],
           'y el resumen dice aparte la del punto, con la que se turna, y que no coinciden: «%s»' % coherente['atiende'])
    afirma(coherente['marca'] == 'si', 'el expediente lleva la marca de la diferencia')

    aviso = pg.evaluate("""() => { guarda('coord_pegar','https://maps.app.goo.gl/AbCdEf'); colocaPorTexto();
        return (document.getElementById('avisoPegar')||{innerText:''}).innerText.trim(); }""")
    # Desde DEC-129 el aviso es una linea, junto al campo, y dice que hacer.
    afirma('no se puede leer aqu\u00ed' in aviso,
           'un enlace corto se explica en vez de fallar en silencio')
    afirma('coordenadas' in aviso and len(aviso) < 160,
           'y dice qu\u00e9 hacer, en una l\u00ednea: %r' % aviso)
    afirma(peticiones == [], 'leer el enlace no genera ninguna peticion de red: %s' % peticiones[:2])
    pg.evaluate("guarda('coord_pegar',''); guarda('lat',''); guarda('lon',''); render()")

    # --- 5 bis. Pegar la ubicacion coloca el punto (DEC-92) ---
    # Habia un boton «Colocar ese punto»: pegar ya es el gesto de «coloca
    # esto», y pedir despues un clic era pedir dos veces lo mismo.
    r = pg.evaluate("""() => {
      cfg.validar = true; guarda('tiene_direccion','no'); guarda('lat',''); guarda('lon',''); irA(2);
      const boton = [...document.querySelectorAll('#app button')]
                      .some(b => b.textContent.indexOf('Colocar ese punto') >= 0);
      guarda('coord_pegar','19.2938, -99.1930'); colocaPorTexto();
      return {boton, lat: val('lat'), lon: val('lon'), alcaldia: val('alcaldia')};
    }""")
    pg.wait_for_timeout(400)
    afirma(r['boton'] is False, 'ya no hay boton de colocar el punto')
    afirma(r['lat'] != '' and r['lon'] != '', 'pegar la ubicacion coloca el punto')
    afirma('Tlalpan' in (r['alcaldia'] or ''), 'y el cruce responde solo: %s' % r['alcaldia'])

    # Lo que no se reconoce no se reprocha: el aviso desaparece (DEC-93).
    r = pg.evaluate("""() => {
      guarda('coord_pegar','no se que poner aqui'); colocaPorTexto();
      const c = document.getElementById('resBusqueda');
      return {texto: c ? c.innerText.trim() : null};
    }""")
    afirma(r['texto'] == '', 'lo que no se reconoce no deja aviso: %r' % r['texto'])

    # La casilla de confirmacion se retiro por ruido (DEC-93). Lo que no puede
    # perderse es lo que ella decia: que al mover el punto la persona vea, sin
    # hacer nada, a que alcaldia y a que area acaba de mandar su denuncia.
    r3 = pg.evaluate("""() => {
      guarda('tiene_direccion','si'); irA(2); ponMarcador(19.2938, -99.1930);
      const uno = (document.getElementById('panelCapas')||{}).innerText || '';
      ponMarcador(19.4326, -99.1332);
      const dos = (document.getElementById('panelCapas')||{}).innerText || '';
      return {uno: uno.replace(/\\s+/g,' '), dos: dos.replace(/\\s+/g,' '),
              casilla: !!document.getElementById('c_punto_confirmado')};
    }""")
    pg.wait_for_timeout(400)
    afirma(not r3['casilla'], 'ya no se pide confirmar el punto con una casilla')
    afirma('Tlalpan' in r3['uno'], 'la ficha del cruce dice donde cayo el punto: «%s»' % r3['uno'][:70])
    afirma(r3['dos'] != r3['uno'], 'y se actualiza sola al mover el punto')
    afirma('Cuauht' in r3['dos'] or 'Cuauhtémoc' in r3['dos'],
           'con la alcaldia nueva: «%s»' % r3['dos'][:70])
    pg.evaluate("guarda('lat',''); guarda('lon',''); guarda('tiene_direccion','si'); guarda('coord_pegar',''); render()")
    pg.wait_for_timeout(250)

    # --- 6. Recorrido completo de los 6 pasos ---
    pg.evaluate("""() => {
      ['materia','resp_tipo'].forEach(k=>guarda(k,''));
      guarda('materia','residuos'); guarda('zona_tipo','urbano'); irA(1);
    }""")
    for n in range(1, 8):
        pg.evaluate("irA(%d)" % n); pg.wait_for_timeout(250)
        afirma(pg.locator('#app').inner_html().strip() != '', 'el paso %d renderiza contenido' % n)

    # --- 7. La barra de progreso navega ---
    pg.evaluate("irA(3)"); pg.wait_for_timeout(250)
    afirma(pg.locator('#progreso [aria-current="step"]').count() == 1, 'la barra marca un solo paso vigente')
    afirma(pg.locator('.barra-fija').count() == 1, 'la barra fija sigue presente')

    # ---- La dirección coloca el punto sola, con sus tres cautelas ----
    #    Sin botón: quien escribe una dirección ya dijo dónde es, y pedirle
    #    además que pulse algo para que el formulario lo use es pedirle que
    #    haga dos veces el mismo trabajo (DEC-101). Aquí no hay servicio de
    #    geocodificación, de modo que se comprueba el disparo y las cautelas,
    #    no el resultado de la búsqueda.
    d = pg.evaluate("""() => {
      estado = {}; archivos = []; cfg.validar = false;
      guarda('materia','tala'); guarda('tiene_direccion','si'); irA(2);
      const conBlur = ['calle','num_ext','colonia','cp'].filter(k => {
        const e = document.getElementById('f_' + k);
        return e && (e.getAttribute('data-salida') || '').indexOf('buscaDireccionSola') >= 0;
      });
      const cpTambien = (document.getElementById('f_cp').getAttribute('data-salida') || '');
      const boton = [...document.querySelectorAll('#app button')]
        .some(b => /Buscar la direcci/i.test(b.textContent));
      return {conBlur, boton,
              cpHaceLasDos: cpTambien.indexOf('avisaFormato') >= 0 && cpTambien.indexOf('buscaDireccionSola') >= 0};
    }"""); pg.wait_for_timeout(250)
    afirma(sorted(d['conBlur']) == ['calle','colonia','cp','num_ext'],
           'los cuatro campos del domicilio buscan al salir: %s' % sorted(d['conBlur']))
    afirma(not d['boton'], 'y ya no hay boton de buscar la direccion')
    afirma(d['cpHaceLasDos'],
           'el codigo postal conserva ademas su aviso de formato: las dos cosas conviven')

    #    Lo que se cuenta aqui es CUANTAS veces consulta por direccion
    #    capturada: una. Disparar al salir de cada campo producia dos o tres,
    #    y las primeras, con la direccion a medias, daban el peor resultado
    #    (DEC-102).
    caut = pg.evaluate("""() => {
      const out = {}; let veces = 0;
      const real = window.ubicaPorDireccion;
      window.ubicaPorDireccion = () => { veces++; };
      const limpio = () => { estado = {}; ULTIMA_BUSQUEDA = ''; veces = 0;
        guarda('materia','tala'); guarda('tiene_direccion','si'); };

      /* 1. La direccion incompleta no consulta, por mucho que se salga de los campos. */
      limpio();
      guarda('calle','Avenida Chapultepec'); guarda('num_ext','440'); buscaDireccionSola();
      out.soloCalle = veces;
      guarda('colonia','Centro'); buscaDireccionSola();
      out.sinCP = veces;

      /* 2. Al completarla, consulta una vez y solo una, salgan de los campos
            que salgan. */
      guarda('cp','06010'); buscaDireccionSola();
      out.completa = veces;
      buscaDireccionSola(); buscaDireccionSola(); buscaDireccionSola();
      out.trasCuatroSalidas = veces;

      /* 3. Si se corrige la direccion, si vuelve a consultar: es otra direccion. */
      guarda('colonia','Juárez'); buscaDireccionSola();
      out.trasCorregir = veces;

      /* 4. El numero exterior es obligatorio desde DEC-120: sin el no se
            consulta; «S/N» cuenta como respuesta. */
      limpio();
      guarda('calle','Calle 5'); guarda('colonia','Agrícola Pantitlán'); guarda('cp','08100');
      buscaDireccionSola(); out.sinNumero = veces;
      guarda('num_ext','S/N'); buscaDireccionSola(); out.conSN = veces;

      /* 5. Si ya hay punto, la direccion no lo mueve. */
      limpio(); guarda('lat','19.4326'); guarda('lon','-99.1332');
      guarda('calle','Calle 5'); guarda('colonia','Roma Norte'); guarda('cp','06700');
      buscaDireccionSola(); out.conPunto = veces;

      /* 6. Sin domicilio no hay nada que buscar. */
      limpio(); guarda('tiene_direccion','no');
      guarda('calle','Calle 5'); guarda('colonia','Centro'); guarda('cp','06010');
      buscaDireccionSola(); out.sinDomicilio = veces;

      window.ubicaPorDireccion = real;
      return out;
    }"""); pg.wait_for_timeout(200)
    afirma(caut['soloCalle'] == 0, 'con la calle sola no consulta (%d)' % caut['soloCalle'])
    # Desde DEC-200 el codigo postal es opcional: calle, numero y colonia ya
    # completan lo exigible y se consulta; escribir el CP despues es otra
    # direccion, mas precisa, y consulta una vez mas.
    afirma(caut['sinCP'] == 1, 'con calle, numero y colonia ya consulta: el CP es opcional (%d)' % caut['sinCP'])
    afirma(caut['completa'] == 2,
           'al escribir el CP consulta una vez mas, con la direccion mas precisa (%d)' % caut['completa'])
    afirma(caut['trasCuatroSalidas'] == 2,
           'salir de los cuatro campos no multiplica la consulta (%d)' % caut['trasCuatroSalidas'])
    afirma(caut['trasCorregir'] == 3,
           'corregir la direccion si vuelve a consultar: es otra direccion (%d)' % caut['trasCorregir'])
    afirma(caut['sinNumero'] == 0,
           'sin numero exterior la direccion no esta completa y no consulta (%d)' % caut['sinNumero'])
    afirma(caut['conSN'] == 1,
           'con «S/N» ya consulta (%d)' % caut['conSN'])
    afirma(caut['conPunto'] == 0,
           'si la persona ya coloco el punto, la direccion no se lo mueve (%d)' % caut['conPunto'])
    afirma(caut['sinDomicilio'] == 0, 'en la ruta sin domicilio no consulta (%d)' % caut['sinDomicilio'])

    # En la ruta sin domicilio, el texto no promete lo que ahi no ocurre.
    txt = pg.evaluate("""() => { estado = {}; guarda('materia','tala');
      guarda('tiene_direccion','no'); irA(2);
      return document.getElementById('c_lat').innerText; }"""); pg.wait_for_timeout(250)
    # Ojo: «Al pegarla, el punto se coloca solo» es de la via de Google Maps y
    # ahi si aplica. Lo que no debe aparecer es la promesa sobre la direccion.
    afirma('Con la direcci' not in txt and 'no tiene dirección' in txt,
           'sin domicilio, no se promete que la direccion coloque el punto')
    afirma('tocar el mapa' in txt and 'Google Maps' in txt,
           'y se ofrecen las dos vias que si funcionan ahi')

    afirma(errores == [], 'sin errores de consola en el recorrido principal: %s' % errores[:3])
    nav.close()

print('\n'.join(notas))
print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
