# -*- coding: utf-8 -*-
"""Versión 44: lo que la auditoría del 29 de diciembre encontró (DEC-283).

   1. Por cada respuesta que esconde preguntas: lo escrito en ellas no sale en
      la revisión, el acuse, el avance ni lo que se envía, no detiene el paso y
      vuelve a la pantalla si la respuesta se corrige.
   2. «Gestiones previas» dice «No»; la autoridad y la fecha, una vez y en palabras.
   3. El acuse nombra a la Jefatura de Seguimiento solo si atiende la DGIVA.
   4. Fechas futuras o imposibles se rechazan, con el día de la Ciudad.
   5. Fotos: siempre reescritas, sin EXIF, con nombre neutro en la anónima;
      los archivos vacíos se rechazan y la foto dañada se avisa.
   6. Antes de cerrar sin acuse, el navegador pregunta.
   7. El PDF escribe nombres de otras lenguas y omite emojis.
   8. De una autoridad sin medios confirmados se dice solo el nombre."""
import os, pathlib, sys, base64, tempfile, zlib
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', AQUI.parent / 'artefacto.html'))
TMP  = AQUI / '_pagina67.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

# pregunta que esconde: (paso, clave, valor que muestra, valor que esconde, lo escondido, preparación)
CASOS = [
  (2, 'tiene_direccion', 'si', 'no', {'calle':'Calle Escondida','num_ext':'9911','entre_calles':'Olmo Escondido y Pino','colonia':'Colonia Escondida','cp':'99999'}, {}),
  (2, 'tiene_direccion', 'no', 'si', {'nombre_lugar':'Paraje Escondido'}, {}),
  (2, 'tiene_mz_lote', 'si', 'no', {'manzana':'MZ9911','lote':'LT9922'}, {'tiene_direccion':'si'}),
  (3, 'conoce_fecha', 'si', 'no', {'fecha_hecho':'2099-03-04'}, {}),
  (3, 'es_estab', 'si', 'no', {'tipo_estab':'Lavandería o tintorería','nombre_estab':'Negocio Escondido'}, {}),
  (3, 'tipo_estab', 'Otro', 'Bodega o almacén', {'tipo_estab_otro':'Giro Escondido'}, {'es_estab':'si'}),
  (3, 'tipo_denunciado', 'nose', 'empresa', {'resp_senas':'Camioneta escondida con dos personas'}, {}),
  (3, 'tipo_denunciado', 'gobierno', 'particular', {'autoridad_denunciada':'Autoridad Escondida','resp_area':'Área Escondida'}, {'autoridad_nivel':'otra'}),
  (3, 'autoridad_nivel', 'otra', 'nose', {'autoridad_denunciada':'Autoridad Escondida','resp_area':'Área Escondida'}, {'tipo_denunciado':'gobierno'}),
  (3, 'reporto_antes', 'si', 'no', {'gestiones':'Gestión escondida ante la alcaldía'}, {}),
  (5, 'identificacion', 'nombre', 'anonima', {'nombre':'Nombre Escondido','apellido_paterno':'Paterno Escondido','dom_calle':'Domicilio Escondido','dom_num_ext':'9933','dom_colonia':'Colonia Domiciliar','dom_cp':'99998'}, {}),
  (5, 'dom_tiene_mz_lote', 'si', 'no', {'dom_manzana':'MZ9944','dom_lote':'LT9955'}, {'identificacion':'nombre'}),
]
PREPARA = """([k, muestra, datos, previo, paso_]) => { cargaEscenario('urbano'); cfg.validar = true;
  Object.entries(previo).forEach(([a, b]) => guarda(a, b)); guarda(k, muestra);
  Object.entries(datos).forEach(([a, b]) => guarda(a, b)); irA(paso_); }"""
MIRA = """([datos, paso_]) => { const claves = Object.keys(datos);
  render(); const avance = JSON.parse(localStorage.getItem(CLAVE_BORRADOR)).estado, f = faltantesDelPaso(paso_).faltan;
  const d = document.createElement('div'); d.innerHTML = pRevision();
  const texto = d.textContent + JSON.stringify(datosDelAcuse());
  return {rev: Object.values(datos).filter(v => texto.includes(v)), avance: claves.filter(k => k in avance),
          envio: claves.filter(k => k in armaDenuncia()), traba: claves.filter(k => f.includes(k)), memoria: claves.filter(k => val(k) !== datos[k])}; }"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    ctx = nav.new_context(viewport={'width':1100,'height':900}, accept_downloads=True); pg = ctx.new_page()
    err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(600)
    def elige(k, v):
        # El paso se rehace al responder: un «check» esperaría al botón que ya no está.
        radio = '#f_%s_%s' % (k, v)
        pg.click(radio) if pg.query_selector(radio) else pg.select_option('#f_' + k, v)
        pg.wait_for_timeout(60)

    # ---- 1 ----
    vistos = set()
    for paso, k, si, no, datos, previo in CASOS:
        vistos |= {k}
        pg.evaluate(PREPARA, [k, si, datos, previo, paso]); pg.wait_for_timeout(80)
        elige(k, no)
        r = pg.evaluate(MIRA, [datos, paso])
        afirma(r['rev'] == [] and r['avance'] == [] and r['envio'] == [], '%s → %s: lo escondido no se revisa, no va en el acuse, no se guarda ni se envía: %s' % (k, no, r))
        afirma(r['traba'] == [], '%s → %s: ni detiene el paso con un error que no se ve: %s' % (k, no, r['traba']))
        elige(k, si)
        vuelve = pg.evaluate("ks => ks.filter(k => !document.getElementById('f_'+k) || !document.getElementById('f_'+k).value)", list(datos))
        afirma(vuelve == [], '%s → %s otra vez: lo escrito reaparece: %s' % (k, si, vuelve))
    otras = pg.evaluate("""() => { const c = new Set(); Object.keys(OBLIG).forEach(k => { const o = OBLIG[k]; if(o.cond && !o.cond_solo_exige)
        (o.cond.toString().match(/val\\('(\\w+)'\\)/g) || []).forEach(x => c.add(x.slice(5, -2))); }); return [...c]; }""")
    # Materia, casilla de domicilio y las que calcula el formulario se miran aparte.
    aparte = {'materia','dom_fuera_cdmx','lat','colonia_cve','alcaldia_discrepa'}
    afirma(set(otras) - vistos - aparte == set(), 'ninguna respuesta que esconda preguntas quedó sin probar: %s' % sorted(set(otras) - vistos - aparte))
    m = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('materia','vehiculo'); guarda('veh_servicio','carga'); guarda('materia','ruido'); guarda('ruido_medicion','si');
        const a = armaDenuncia(); guarda('materia','tala'); const b = armaDenuncia(); return ['veh_servicio' in a, 'ruido_medicion' in a, 'ruido_medicion' in b]; }""")
    afirma(m == [False, True, False], 'el tipo de vehículo y la medición del ruido solo viajan con su materia: %s' % m)
    pg.evaluate("() => { cargaEscenario('urbano'); guarda('dom_fuera_cdmx',''); guarda('dom_alcaldia','Tlalpan'); guarda('dom_colonia','La Joya'); guarda('dom_cp','14090'); irA(5); }")
    pg.check('#f_dom_fuera_cdmx'); pg.fill('#f_dom_municipio', 'Municipio Escondido'); pg.fill('#f_dom_cp', '57000')
    limpio = pg.evaluate("() => ['dom_alcaldia' in armaDenuncia(), val('dom_colonia')]")
    pg.uncheck('#f_dom_fuera_cdmx')
    v = pg.evaluate("() => ['dom_municipio' in armaDenuncia(), val('dom_alcaldia'), val('dom_colonia'), val('dom_cp')]")
    pg.check('#f_dom_fuera_cdmx'); w = pg.evaluate("() => [val('dom_municipio'), val('dom_cp')]")
    afirma(limpio == [False, ''] and v == [False, 'Tlalpan', 'La Joya', '14090'] and w == ['Municipio Escondido', '57000'], 'domicilio dentro y fuera de la Ciudad: cada uno conserva lo suyo y solo cuenta el que se ve: %s %s %s' % (limpio, v, w))
    n = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('tipo_denunciado','gobierno'); guarda('autoridad_nivel','alcaldia'); guarda('autoridad_denunciada','Tlalpan'); irA(3);
        const s = v => { const x = document.getElementById('f_autoridad_nivel'); x.value = v; x.dispatchEvent(new Event('change', {bubbles:true})); return val('autoridad_denunciada'); };
        return [s('nose'), s('alcaldia'), s('nose'), s('federal')]; }""")
    afirma(n == ['Tlalpan','Tlalpan','Tlalpan',''], 'la autoridad espera con «No lo sé», pero no pasa a otro ámbito: %s' % n)
    e = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('identificacion','anonima'); guarda('nombre','Nombre Escondido'); guarda('dom_calle','Domicilio Escondido'); guarda('correo','a@ejemplo.mx');
        guarda('verificacion','si'); irA(6); enviar(); return {paso, sobra: Object.keys(estado).filter(k => SOLO_IDENTIFICADO.includes(k) && !CONTACTO_ANONIMO.includes(k)), todo: JSON.stringify(estado) + document.getElementById('app').textContent}; }""")
    afirma(e['paso'] == 7 and e['sobra'] == [] and 'Escondido' not in e['todo'], 'al enviar una anónima, la identidad escrita antes desaparece de los datos: %s' % e['sobra'])

    # ---- 2 ----
    f = pg.evaluate("""() => { cargaEscenario('urbano'); const fila = t => { const d = document.createElement('div'); d.innerHTML = pRevision(); const dt = [...d.querySelectorAll('dt')].find(x => x.textContent.startsWith(t)); return dt ? dt.nextElementSibling.textContent : null; };
        guarda('reporto_antes','no'); guarda('gestiones','algo'); const no = fila('Gestiones'); guarda('reporto_antes','si'); guarda('gestiones',''); const si = fila('Gestiones');
        guarda('conoce_fecha','si'); guarda('fecha_hecho','2026-09-05'); const t = fila('Temporalidad');
        guarda('tipo_denunciado','gobierno'); guarda('autoridad_nivel','cdmx'); guarda('autoridad_denunciada','SEDEMA'); guarda('resp_area','Obras');
        return {no, si, t, quien: fila('A quién'), resp: fila('Datos del responsable')}; }""")
    afirma(f['no'].startswith('No ha reportado') and f['si'] == 'Sí, sin más datos', '«Gestiones previas» dice lo que se respondió: %s' % f)
    afirma('5 de septiembre de 2026' in f['t'] and 'SEDEMA' in f['quien'] and f['resp'] == 'Obras', 'la fecha va en palabras y la autoridad, en un solo renglón')

    # ---- 3 ----
    j = pg.evaluate("""() => { const t = () => { irA(7); return document.getElementById('app').textContent; };
        cargaEscenario('urbano'); const a = [val('dg'), t().includes('Jefatura de Unidad')]; cargaEscenario('sin_calle'); const x = t(), b = [val('dg'), x.includes('Jefatura'), x.includes('esa dirección general'), x.includes('por confirmar')];
        cargaEscenario('urbano'); ['lat','lon','dg','dg_nombre','alcaldia'].forEach(k => guarda(k,'')); const y = t(); return [a, b, [y.includes('Jefatura'), y.includes('ubicará el lugar'), y.includes('undefined')]]; }""")
    afirma(j == [['DGIVA', True], ['DGCORENADR', False, True, True], [False, True, False]], 'la Jefatura de Seguimiento solo se nombra cuando atiende la DGIVA: %s' % j)
    marca = pg.evaluate("() => { irA(4); return document.querySelector('#app .aviso').textContent; }")
    afirma('por confirmar' in marca, 'el paso 4 dice que la vía para aportar después está por confirmar')

    # ---- 4 ----
    for zona, reloj, dia in (('Asia/Tokyo', '2026-12-29T18:00:00Z', '2026-12-29'), ('America/Mexico_City', '2026-12-30T03:00:00Z', '2026-12-29')):
        c2 = nav.new_context(timezone_id=zona); p2 = c2.new_page(); p2.clock.install(time=reloj); p2.goto(TMP.as_uri())
        r = p2.evaluate("""() => { const mal = (k, v) => { guarda(k, v); return formatoMal(k); }; const h = hoyISO();
          const a = ['2026-12-30','20266-01-01','0026-05-01','1899-12-31'].map(v => mal('fecha_hecho', v)), b = [h,'1985-06-01',''].map(v => mal('fecha_hecho', v));
          const c = ['2026-12-30','2023-12-31'].map(v => mal('recepcion_fecha', v)), d = [h,'2024-01-01'].map(v => mal('recepcion_fecha', v));
          guarda('recepcion_fecha', h); const e = [mal('recepcion_hora','23:59'), mal('recepcion_hora','00:00')]; guarda('recepcion_fecha','2026-12-01'); e.push(mal('recepcion_hora','23:59'));
          cargaEscenario('urbano'); cfg.validar = true; guarda('conoce_fecha','si'); guarda('fecha_hecho','2026-12-30'); irA(3); const i = document.getElementById('f_fecha_hecho');
          return {h, a, b, c, d, e, max: i.max, min: i.min, pasa: valida(3), msg: document.getElementById('e_fecha_hecho').textContent}; }""")
        afirma(r['h'] == dia == r['max'] and r['min'] == '1900-01-01', '%s: «hoy» es el día de la Ciudad: %s' % (zona, r['h']))
        afirma(all(r['a']) and not any(r['b']) and all(r['c']) and not any(r['d']) and r['e'] == [True, False, False], '%s: se rechazan fechas y horas futuras o imposibles y se admiten las demás: %s' % (zona, r))
        afirma(r['pasa'] is False and 'posterior al día de hoy' in r['msg'], '%s: con fecha futura no se avanza y se dice por qué' % zona)
        c2.close()

    # ---- 5 ----
    d = pathlib.Path(tempfile.mkdtemp())
    jpg = base64.b64decode(pg.evaluate("() => { const c = document.createElement('canvas'); c.width = 40; c.height = 30; c.getContext('2d').fillRect(0,0,20,20); return c.toDataURL('image/jpeg', .3).split(',')[1]; }"))
    tiff = b'MM\x00*\x00\x00\x00\x08\x00\x01\x012\x00\x02\x00\x00\x00\x14\x00\x00\x00\x1a\x00\x00\x00\x00' + b'2026:12:01 10:11:12\x00'
    exif = b'Exif\x00\x00' + tiff
    con = jpg[:2] + b'\xff\xe1' + (len(exif)+2).to_bytes(2, 'big') + exif + jpg[2:]
    (d/'IMG de Fulana.jpg').write_bytes(con); (d/'rota.jpg').write_bytes(con[:60] + b'basura'*40); (d/'vacio.pdf').write_bytes(b'')
    def trozo(t, c): return len(c).to_bytes(4, 'big') + t + c + zlib.crc32(t + c).to_bytes(4, 'big')
    # Ancho cero: con la imagen cortada, Firefox y Safari la abren a medias.
    (d/'plano.png').write_bytes(b'\x89PNG\r\n\x1a\n' + trozo(b'IHDR', b'\0\0\0\0\0\0\0\x08\x08\x02\0\0\0') + trozo(b'tEXt', b'Author\0Fulana') + trozo(b'eXIf', tiff) + trozo(b'IDAT', b'roto') + trozo(b'tEXt', b'Author\0Fulana') + trozo(b'IEND', b''))
    (d/'Nota Fulana.PDF').write_bytes(b'%PDF-1.4')
    pg.evaluate("() => { cargaEscenario('urbano'); archivos = []; irA(4); }")
    pg.set_input_files('#inputArch', [str(d/x) for x in ('IMG de Fulana.jpg','rota.jpg','vacio.pdf','Nota Fulana.PDF','plano.png')])
    pg.wait_for_function("() => archivos.every(a => !a.estado)")
    a = pg.evaluate("""async () => { const t = document.getElementById('listaArch').textContent, x = archivos[0]; const b = await x.blob.arrayBuffer(), r = await archivos[1].blob.arrayBuffer();
        const lat = s => new TextDecoder('latin1').decode(s); guarda('identificacion','anonima'); const n = archivos.map(nombreDeArchivo); guarda('identificacion','nombre');
        return {t, opt: x.optimizada, fecha: x.fecha_captura, exif: lat(b).includes('Exif') || lat(r).includes('Exif'), ilegible: archivos.map(q => !!q.ilegible), n, con: archivos.map(nombreDeArchivo)}; }""")
    afirma('el archivo está vacío' in a['t'] and len(a['n']) == 4, 'un archivo de 0 bytes no entra y se dice por qué')
    afirma(a['opt'] is True and a['fecha'] == '2026-12-01T10:11:12' and a['exif'] is False, 'la foto se reescribe siempre y ninguna, ni la dañada, lleva EXIF; su fecha queda aparte: %s' % a)
    afirma(a['ilegible'] == [False, True, False, True] and 'No pudimos abrir esta foto' in a['t'], 'la foto dañada se queda, con su aviso')
    afirma(a['n'] == ['evidencia-01.jpg','evidencia-02.jpg','evidencia-03.pdf','evidencia-04.png'] and a['con'][0] == 'IMG de Fulana.jpg', 'en la anónima los nombres son neutros; con datos, los originales: %s' % a['n'])
    png = pg.evaluate("async () => new TextDecoder('latin1').decode(await archivos[3].blob.arrayBuffer())")
    afirma('Fulana' not in png and '2026:12' not in png and 'IHDR' in png and 'roto' in png and 'IEND' in png, 'el PNG que no abre se queda sin autor ni fecha, y conserva su imagen')
    env = pg.evaluate("() => { guarda('identificacion','anonima'); guarda('correo','a@ejemplo.mx'); guarda('verificacion','si'); irA(6); const t = document.getElementById('app').textContent; enviar(); return [t.includes('Fulana'), JSON.stringify(archivos).includes('Fulana'), paso]; }")
    afirma(env == [False, False, 7], 'ni la revisión ni lo enviado llevan el nombre original: %s' % env)
    sube = """() => { const f = new FormData(); archivos.forEach(a => f.append('evidencia', a.blob)); return [...f.values()].map(x => x.name); }"""
    afirma(pg.evaluate(sube) == ['blob']*4, 'el archivo que se sube tampoco lleva su nombre original dentro: %s' % pg.evaluate(sube))
    pg.evaluate("() => { cargaEscenario('captura'); archivos = []; guarda('identificacion','anonima'); irA(4); }")
    (d/'Escrito Fulana.PDF').write_bytes(b'%PDF-1.4'); pg.set_input_files('#f_soporte', str(d/'Escrito Fulana.PDF'))
    so = pg.evaluate("() => { cfg.validar = false; irA(6); const t = document.getElementById('app').textContent; enviar(); return [t.includes('Escrito Fulana'), t.includes('soporte-de-la-captura.pdf'), val('soporte'), paso, JSON.stringify(datosDelAcuse()).includes('Fulana')]; }")
    afirma(so == [False, True, 'soporte-de-la-captura.pdf', 7, False], 'en la anónima capturada, el soporte también lleva un nombre neutro: %s' % so)
    pg.evaluate("() => { cargaEscenario('captura'); guarda('soporte',''); irA(4); }"); pg.set_input_files('#f_soporte', str(d/'vacio.pdf'))
    s = pg.evaluate("() => [val('soporte'), document.getElementById('e_soporte').textContent]")
    afirma(s[0] == '' and 'está vacío' in s[1], 'el soporte de la captura tampoco admite un archivo vacío: %s' % s)

    # ---- 6 ----
    avisos = []
    pg.on('dialog', lambda x: (avisos.append(x.type), x.accept()))
    pg.evaluate("() => { cargaEscenario('urbano'); guarda('verificacion','si'); irA(6); }"); pg.click('[data-clic="enviar"]'); pg.wait_for_timeout(200)
    pg.reload(); pg.wait_for_timeout(400); antes = list(avisos)
    pg.evaluate("() => { cargaEscenario('urbano'); guarda('verificacion','si'); irA(6); }"); pg.click('[data-clic="enviar"]'); pg.wait_for_timeout(200)
    with pg.expect_download(): pg.click('[data-clic="descargaAcuse"]')
    pg.wait_for_timeout(300); nota = pg.inner_text('#notaAcuse'); pg.reload(); pg.wait_for_timeout(400)
    afirma(antes == ['beforeunload'] and avisos == antes, 'sin acuse descargado, el navegador pregunta antes de cerrar; ya descargado, no: %s' % avisos)
    afirma('Si no se descargó' in nota, 'y la nota dice qué hacer si no se descargó')

    # ---- 7 ----
    t = pg.evaluate("() => ['Wałęsa Nuñez','Dvořák','Nguyễn','Şahin','CO₂ y 25 m²','e\\u0301l','fuego 🔥👩🏽‍🚒 aquí','«Ñu» — ok…','北京'].map(pdfLetras)")
    afirma(t[:6] == ['Walesa Nuñez','Dvorák','Nguyen','Sahin','CO2 y 25 m²','él'], 'el PDF escribe la letra base y no «?»: %s' % t[:6])
    afirma(t[6].split() == ['fuego','aquí'] and t[7] == '«Ñu» — ok…' and t[8] == '??', 'omite emojis, conserva lo que la fuente tiene y marca otras escrituras: %s' % t[6:])

    # ---- 8 ----
    q = pg.evaluate("() => DERIVA.map(d => { const x = document.createElement('div'); x.innerHTML = fichaDeriva(d); return x.textContent; })")
    afirma(not any('por confirmar' in x for x in q) and any('AGATAN' in x for x in q) and any('SOBSE' in x for x in q), 'las autoridades sin medios confirmados se nombran, sin pendiente a la vista')
    afirma(err == [], 'sin errores en la página: %s' % err[:3])
    nav.close()
TMP.unlink(missing_ok=True)
print('\n'.join(notas + fallos))
sys.exit(1 if fallos else 0)
