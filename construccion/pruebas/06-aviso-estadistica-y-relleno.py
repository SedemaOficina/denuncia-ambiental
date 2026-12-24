# -*- coding: utf-8 -*-
"""El cierre del formulario: estadistica, aviso de privacidad y relleno.

   Tres cosas distintas que viven en el mismo tramo final. Las preguntas de
   genero y edad tienen que poder dejarse en blanco, en las dos rutas. El
   aviso de privacidad tiene que leerse en pantalla antes de enviar, no detras
   de un enlace. Y el relato tiene que parecer un texto: el formulario de la
   PAOT admite una denuncia con los campos llenos de letras al azar."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina06.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright

TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

RELLENO = 'sdfgh sdfgh qwrtp zxcvb sdfgh qwrtp zxcvb sdfgh qwrtp zxcvb mnbvc'
RELATO  = ('Todos los dias desde hace dos semanas, a partir de las seis de la manana, el taller '
           'de la esquina saca humo negro por un tubo y huele a solvente quemado. No se puede '
           'abrir la ventana y hay ninos en la casa de al lado.')

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1100,'height':900}).new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(700)

    # ---- 1. Las dos preguntas estadisticas, en las dos rutas ----
    for ruta, nom in [('anonima','anónima'), ('nombre','con datos')]:
        r = pg.evaluate("""(ruta) => {
          cfg.validar = true;
          guarda('identificacion', ruta); irA(5);
          const g = document.getElementById('f_sexo_genero'), e = document.getElementById('f_edad_rango');
          const et = k => { const l = document.querySelector('label[for="f_'+k+'"]');
                            return l ? l.innerText.trim() : ''; };
          return {hay: !!g && !!e,
                  opcionesG: g ? g.options.length : 0,
                  opcionesE: e ? e.options.length : 0,
                  asterisco: (et('sexo_genero')+et('edad_rango')).indexOf('*') >= 0,
                  noResponde: g ? ![...g.options].some(o => o.text.indexOf('no decirlo') >= 0) : false};
        }""", ruta)
        afirma(r['hay'], 'ruta %s: se preguntan género y edad' % nom)
        afirma(not r['asterisco'], 'ruta %s: ninguna de las dos lleva asterisco' % nom)
        afirma(r['noResponde'], 'ruta %s: sin «Prefiero no decirlo»: no contestar es dejarla en blanco (DEC-218)' % nom)
        afirma(r['opcionesG'] >= 5 and r['opcionesE'] >= 6,
               'ruta %s: las dos listas tienen todas sus opciones (%d y %d)' % (nom, r['opcionesG'], r['opcionesE']))

    # Sin responderlas, el paso 5 se completa.
    pasa = pg.evaluate("""() => {
      cfg.validar = true; guarda('identificacion','anonima'); guarda('correo','avisos@correo.mx');
      guarda('sexo_genero',''); guarda('edad_rango',''); guarda('privacidad','si');
      irA(5); return valida(5);
    }""")
    afirma(pasa is True, 'sin responder género ni edad, el paso 5 se completa')

    # ---- 2. El aviso de privacidad está en la pantalla, plegado (DEC-218) ----
    av = pg.evaluate("""() => {
      irA(5);
      const pl = document.querySelector('#privPaso'), p = document.querySelector('#privPaso .plegable-cuerpo');
      if(!pl || !p) return null;
      const plegado = !pl.open && (p.checkVisibility ? !p.checkVisibility() : p.offsetParent === null);
      pl.open = true;
      const chk = document.getElementById('chkPriv');
      const t = p.innerText;
      return {plegado: plegado, visible: p.getBoundingClientRect().height > 60,
              antesDelCheck: !!chk && pl.getBoundingClientRect().top < chk.getBoundingClientRect().top,
              rotulos: ['es la Responsable del tratamiento','ser\\u00e1n utilizados con la finalidad','podr\\u00e1n ser transferidos',
                        'se solicitar\\u00e1n los siguientes datos','derechos ARCOP','aviso de privacidad integral']
                       .filter(x => t.indexOf(x) >= 0).length,
              huecos: p.querySelectorAll('.pendiente').length,
              alertas: [...document.querySelectorAll('#app [onclick]')]
                        .filter(b => (b.getAttribute('onclick')||'').indexOf('Aviso de privacidad integral') >= 0).length};
    }""")
    afirma(av is not None and av['plegado'], 'el aviso de privacidad llega plegado (DEC-218)')
    afirma(av is not None and av['visible'], 'y al abrirlo se lee en la misma pantalla')
    afirma(av and av['antesDelCheck'], 'y va antes de la casilla con la que se consiente')
    # DEC-210: el aviso tiene su texto; lo que falta queda como hueco visible.
    afirma(av and av['rotulos'] == 6, 'el aviso dice responsable, finalidades, transferencias, datos, derechos y aviso integral (%s de 6)' % (av and av['rotulos']))
    afirma(av and av['huecos'] == 3, 'y sus tres huecos —sistema de datos, fundamento de la transferencia, aviso integral— quedan a la vista (%s)' % (av and av['huecos']))
    afirma(av and av['alertas'] == 0, 'ya no se esconde detrás de una ventana del navegador')

    # ---- 3. El relato tiene que parecer un texto ----
    h = pg.evaluate("""([relleno, relato]) => ({
        relleno: pareceTexto(relleno),
        relato: pareceTexto(relato),
        corto: pareceTexto('humo'),
        tecla: pareceTexto('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'),
        conFaltas: pareceTexto('tiran escombro en la baranca de tarango otravez y nadie ase nada')
    })""", [RELLENO, RELATO])
    afirma(h['relleno'] is False, 'un relato de letras al azar no pasa por texto')
    afirma(h['tecla'] is False, 'una tecla repetida tampoco')
    afirma(h['corto'] is False, 'una sola palabra tampoco')
    afirma(h['relato'] is True, 'un relato real sí pasa')
    afirma(h['conFaltas'] is True, 'y también uno con faltas de ortografía: no se castiga a quien escribe mal')

    v = pg.evaluate("""(relleno) => {
      cfg.validar = true;
      guarda('materia','rsu'); guarda('tiene_direccion','si');
      guarda('hechos', relleno); irA(3);
      const ok = valida(3);
      const e = document.getElementById('e_hechos');
      const res = document.getElementById('resumenErrores');
      return {ok: ok, mensaje: e ? e.textContent : '', resumen: res ? res.innerText : ''};
    }""", RELLENO)
    afirma(v['ok'] is False, 'con el relato de relleno, el paso 3 no avanza')
    afirma('no se entiende' in v['mensaje'],
           'y el mensaje dice cuál es el problema, no «este dato es necesario»: %r' % v['mensaje'][:60])
    afirma('Revisa' in v['resumen'] or 'Faltan' in v['resumen'], 'el resumen de errores lo recoge')

    # ---- 4. El acuse: ratificacion, y sin promesa de correo (DEC-134) ----
    ac = pg.evaluate("""() => {
      guarda('folio','SEDEMA-2026-000001'); guarda('identificacion','nombre');
      guarda('correo','persona@ejemplo.mx'); guarda('fecha_acuse','20 de septiembre de 2026');
      irA(7);
      const t = document.getElementById('app').innerText;
      return {ratifica: t.indexOf('ratificar') >= 0,
              tresDias: t.indexOf('tres d\\u00edas h\\u00e1biles') >= 0,
              promete: t.indexOf('correo no deseado') >= 0 || t.indexOf('Enviamos') >= 0};
    }""")
    afirma(not ac['ratifica'] and not ac['tresDias'],
           'el acuse ya no habla de ratificar (DEC-162) ni promete plazos (DEC-138)')

    # ---- 5. DEC-138: lupa, «Mi caso no está» aparte, textos que crecen, sin plazos ----
    x = pg.evaluate("""() => { estado = {}; irA(1);
      const lupa = document.querySelector('.filtro-materia .busca-lupa'), inp = document.getElementById('f_filtro');
      const otras = document.querySelector('.bloque-otras'), tarjeta = document.querySelector('#app .tarjeta');
      const cs = otras ? getComputedStyle(otras) : null;
      return {lupa: !!lupa, sangria: inp ? parseFloat(getComputedStyle(inp).paddingLeft) : 0,
              otrasFondo: cs ? cs.backgroundColor !== getComputedStyle(tarjeta).backgroundColor : false,
              otrasBorde: cs ? cs.borderTopStyle === 'dashed' : false}; }""")
    afirma(x['lupa'] and x['sangria'] >= 40, 'el buscador lleva lupa y el texto no la pisa')
    afirma(x['otrasFondo'] and x['otrasBorde'], '«Mi caso no está en la lista» se ve aparte, con otro fondo y borde')
    t = pg.evaluate("""() => { irA(3); const a = document.getElementById('f_hechos'); const cs = getComputedStyle(a);
      const antes = a.offsetHeight; a.value = ('Humo negro todas las tardes. ').repeat(40); a.dispatchEvent(new Event('input', {bubbles: true}));
      return {resize: cs.resize, overflow: cs.overflowY, antes, despues: a.offsetHeight, cabe: a.scrollHeight <= a.clientHeight + 1}; }""")
    afirma(t['resize'] == 'none' and t['overflow'] == 'hidden', 'los textos largos no muestran barra ni tirador')
    afirma(t['despues'] > t['antes'] and t['cabe'], 'y crecen solos con lo que se escribe (%s → %s px)' % (t['antes'], t['despues']))
    pl = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('verificacion','si'); const out = [];
      for(let n = 0; n <= 6; n++){ irA(n); out.push(document.getElementById('app').innerText); }
      enviar(); out.push(document.getElementById('app').innerText); return out.join(' '); }""")
    afirma(not any(w in pl for w in ('días hábiles', 'plazo', 'Plazo')), 'ninguna pantalla menciona plazos')
    afirma('Las fotos se optimizan' not in pl, 'ni la nota de las fotos optimizadas')
    afirma(not ac['promete'], 'y no promete un acuse por correo: no hay servicio de envío (DEC-134)')

    afirma(err == [], 'sin errores propios en consola: %s' % err[:2])
    pg.close(); nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
