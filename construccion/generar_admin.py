# -*- coding: utf-8 -*-
"""Arma lo que la maqueta del modulo de administracion toma del formulario
(DEC-242), para que no haya dos copias que se separen:

1. Las variables de color y medida (:root), leidas del texto del prototipo
   del formulario; el logotipo de la barra lateral, de
   insumos/logo-sedema-620.png (el oficial de activos-sedema a 620 px, como
   pide el estandar de barra lateral; DEC-263); los nombres de las materias, de su catalogo
   MATERIAS; las opciones de genero y edad, del paso 5; las capas del mapa
   vectorial; y el «hoy» fijo con que se cuentan los dias habiles.
2. Cuarenta denuncias ficticias, armadas con la logica del propio formulario:
   se carga un escenario del panel de validacion, se cambia lo que haga falta
   y el formulario calcula lo demas —area que recibe, remision, tipo de zona,
   alcaldia del punto, folio con su caracter verificador y fecha de
   recepcion en hora de la Ciudad—. Cada una pasa la validacion de los cinco
   pasos; si alguna no, el guion se detiene. Se guardan en
   prototipo/administracion/denuncias-ficticias.json, con la forma que tendra
   la base, y se inyectan en la maqueta.
3. Lo que el modulo agrega al tramite —estado, area actual, persona asignada,
   historial, notificacion, marcas de revision— segun la propuesta del
   bosquejo (documento 22). Los estados, las marcas y las personas de
   atención se leen de la maqueta, que es donde viven; los canales de la
   captura, del formulario, y lo capturado por personal pasa por su modo
   captura (AD-03).
4. El menú de pruebas del estándar del SIA, de construccion/terceros/ (DEC-279).

Todo es determinista: sin azar ni reloj, de modo que correrlo dos veces da el
mismo resultado. Necesita el artefacto (construir.py) y Playwright.

Uso:  python construccion/generar_admin.py
"""
import base64, datetime, hashlib, json, os, pathlib, re, sys
from playwright.sync_api import sync_playwright

RAIZ    = pathlib.Path(os.path.abspath(__file__)).parent.parent
PROTO   = RAIZ / 'prototipo' / 'prototipo-denuncia-ambiental-sedema.html'
ARTE    = RAIZ / 'construccion' / 'artefacto.html'
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
DATOS   = RAIZ / 'prototipo' / 'administracion' / 'denuncias-ficticias.json'
TMP     = RAIZ / 'construccion' / '_generar_admin.html'
CHROMIUM = os.environ.get('CHROMIUM')
MENU = 'menu-de-pruebas-1.3'
HUELLA_MENU = '0377ebcf72f3a429db886c898075a2dcd976d7f3b729606b05a6b61cb61b0540'
INICIO, FIN = 'DESDE EL FORMULARIO', 'FIN DE LO QUE VIENE DEL FORMULARIO'

# El «hoy» de la maqueta es fijo: con el reloj real, los plazos y los
# vencimientos cambiarian cada dia y las pruebas no podrian fijarlos.
HOY = datetime.datetime(2026, 10, 21, 10, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=-6)))

# ---------------------------------------------------------------------------
# Personas ficticias: legibles e inequivocamente falsas (norma de datos
# ficticios). Nada que parezca una persona real.
NOMBRES = [('Fulana', 'de Tal', 'Ejemplo'), ('Mengano', 'Pérez', 'Prueba'), ('Zutana', 'López', 'Ficticia'),
           ('Perengano', 'Ruiz', 'Ejemplo'), ('Fulano', 'Gómez', 'Prueba'), ('Mengana', 'Díaz', 'Ficticia'),
           ('Zutano', 'Herrera', 'Ejemplo'), ('Perengana', 'Soto', 'Prueba')]
NOMBRE_LARGO = ('Fulana de las Mercedes Guadalupe', 'de Tal y Ejemplo', 'Prueba Ficticia')
# Las personas de atención y de coordinación viven en la lista de personal de
# la maqueta (PERSONAL, DEC-252); se leen de ahí más abajo.

# Un relato por materia, para que lo que se lee concuerde con lo que se elige.
HECHOS = {
  'impacto':      'Construyen un edificio de cinco pisos en un predio que era jardín y no hay letrero de autorización ambiental a la vista.',
  'emisiones':    'De la chimenea del negocio sale humo gris todas las tardes y el olor llega a las casas de la cuadra.',
  'ruido':        'La maquinaria de la fábrica trabaja de noche y el ruido no deja dormir a los vecinos de la calle.',
  'quema':        'Queman llantas y basura en un terreno baldío los fines de semana; el humo es negro y muy espeso.',
  'vehiculo':     'Un camión de carga sale todos los días del patio echando humo negro por el escape.',
  'verificacion': 'En el verificentro aprueban autos sin revisarlos si se paga una cantidad extra en la caja.',
  'plasticos':    'El comercio sigue entregando bolsas de plástico y popotes de un solo uso a todos los clientes.',
  'rsu':          'El negocio saca su basura sin separar a la banqueta desde la noche anterior a la recolección.',
  'descargas':    'Del local sale agua jabonosa con olor a químico directo a la coladera de la calle cada mañana.',
  'construccion': 'La obra de remodelación del negocio deja escombro y costales de cemento roto en la banqueta.',
  'cascajo':      'Camiones de volteo tiran cascajo en la orilla de la barranca por las noches.',
  'arbolado':     'Cortaron tres árboles grandes del camellón sin poner aviso ni explicar el motivo.',
  'areas_verdes': 'Están pavimentando el jardín del parque para hacer un estacionamiento de autos.',
  'tala':         'Derriban encinos con motosierra dentro del bosque y sacan la madera en camionetas.',
  'agua_zona':    'Rellenaron con tierra el canal que corría junto a las parcelas y el agua ya no pasa.',
  'asentamiento': 'Levantan casas de block en una zona que antes era bosque; cada semana aparece una nueva.',
  'terraceos':    'Una máquina retroexcavadora está quitando la tierra del cerro y la cargan en camiones.',
  'agroquimicos': 'En las parcelas rocían un plaguicida de olor muy fuerte que mata a los peces del canal.',
  'ava':          'Cercaron con malla una parte del área verde protegida y cobran por entrar.'
}
# Cuando se señala a una autoridad, el relato lo dice.
HECHOS_AUTORIDAD = {
  'impacto':      'La alcaldía construye oficinas en un predio que era jardín y no hay letrero de autorización ambiental.',
  'quema':        'Personal de la alcaldía quema ramas y hojas secas en el patio del campamento; el humo llega a las casas.',
  'vehiculo':     'Un camión de la alcaldía sale todos los días del campamento echando humo negro por el escape.',
  'cascajo':      'Camiones de la alcaldía tiran cascajo en la orilla de la barranca por las noches.',
  'arbolado':     'Trabajadores de la alcaldía cortaron tres árboles grandes del camellón sin explicar el motivo.',
  'areas_verdes': 'La alcaldía está pavimentando el jardín del parque para hacer un estacionamiento de autos.'
}
# Cómo se encuentra el lugar y qué otras pruebas se ofrecen, también por
# materia: con los textos de los escenarios del formulario, una fuga de agua
# jabonosa traía las señas de un taller de pintura.
REFERENCIAS = {
  'impacto':      'Predio con tapial de lámina verde, junto a una papelería.',
  'emisiones':    'Local de una planta con chimenea metálica en la azotea.',
  'ruido':        'Nave de lámina gris con portón corredizo, a media cuadra.',
  'quema':        'Terreno sin barda, en la esquina, con pasto seco.',
  'vehiculo':     'Patio de camiones con reja blanca, frente a una parada de autobús.',
  'verificacion': 'Entrada con techo verde y dos carriles para autos.',
  'plasticos':    'Local con toldo azul, a un lado de la farmacia.',
  'rsu':          'Local con cortina metálica gris; las bolsas quedan junto al poste.',
  'descargas':    'Local con cortina blanca; la coladera está justo enfrente.',
  'construccion': 'Local en obra, con andamios en la fachada.',
  'cascajo':      'Al final de la calle, donde empieza la barranca.',
  'arbolado':     'En el camellón, frente a una escuela; quedan los tocones.',
  'areas_verdes': 'Por la entrada principal del parque, junto a los juegos.',
  'tala':         'Por la vereda que sube desde la entrada, a unos diez minutos a pie.',
  'agua_zona':    'Junto al puente peatonal; se ve la tierra recién puesta.',
  'asentamiento': 'Se llega por el camino de terracería; las casas quedan entre los árboles.',
  'terraceos':    'Al final del camino de terracería; se ve el corte en el cerro.',
  'agroquimicos': 'Parcelas junto al canal, después del segundo puente.',
  'ava':          'La malla empieza junto a la barda norte.'
}
PRUEBAS = {
  'impacto':      'Fotografías de la obra tomadas desde la calle.',
  'emisiones':    'Video del humo grabado por la tarde.',
  'ruido':        'Grabaciones del ruido hechas de noche.',
  'quema':        'Video de la quema del fin de semana.',
  'vehiculo':     'Video del camión al salir del patio.',
  'verificacion': 'Un vecino puede contar lo que le cobraron.',
  'plasticos':    'Una de las bolsas que entregan y el recibo de compra.',
  'rsu':          'Fotografías de las bolsas en la banqueta.',
  'descargas':    'Fotografías de la espuma en la coladera.',
  'construccion': 'Fotografías del escombro en la banqueta.',
  'cascajo':      'Fotografías de los montones de cascajo.',
  'arbolado':     'Fotografías de los tocones.',
  'areas_verdes': 'Fotografías del jardín antes y después.',
  'tala':         'Video en el que se oye la motosierra.',
  'agua_zona':    'Fotografías del canal antes y después del relleno.',
  'asentamiento': 'Fotografías de las casas nuevas.',
  'terraceos':    'Video de la máquina trabajando.',
  'agroquimicos': 'Fotografías de los peces muertos en el canal.',
  'ava':          'Fotografías de la malla y del letrero con el cobro.'
}
# El giro de cada establecimiento, el que corresponde a lo que se denuncia.
GIROS = {'emisiones': 'Panadería o tortillería', 'ruido': 'Industria o fábrica', 'rsu': 'Restaurante, fonda o cocina económica',
         'descargas': 'Lavandería o tintorería', 'plasticos': 'Tienda, abarrotes u otro comercio', 'verificacion': 'Otro',
         'construccion': 'Obra en construcción o demolición'}
OTROS_GIROS = {'verificacion': 'Verificentro', 'rsu': 'Comedor de prueba'}
# Dónde se apoya cada grupo de materias: escenarios del panel, por zona.
BASES = {'zonas': ['sin_calle', 'conservacion', 'anp_coadmin', 'ava', 'anp_federal'],
         'otras': ['urbano', 'gobierno', 'otro_giro']}
CANAL = {2: 'oficialia', 9: 'oficialia', 16: 'oficialia', 23: 'oficialia', 30: 'oficialia',
         1: 'telefono', 5: 'telefono', 19: 'telefono', 33: 'telefono', 12: 'correo', 26: 'correo', 37: 'comparecencia', 39: 'comparecencia'}
SOPORTE = {'oficialia': 'escrito-con-sello.pdf', 'telefono': 'nota-de-llamada.pdf', 'correo': 'correo-recibido.pdf',
           'comparecencia': 'acta-de-comparecencia.pdf'}
# Casos incómodos, cada uno una vez: la norma pide que algo se rompa.
SIN_PUNTO, ALCALDIA_DISTINTA, LARGO, SIN_ARCHIVOS_CADA = 3, 7, 13, 6
# El mismo hecho por dos vías (P-21, control 4): la 1 llega por teléfono con la
# materia de la 0, a unos treinta metros y dos días antes, para que la vista
# «Posible duplicado» de la bandeja tenga qué mostrar.
DUPLICA = {1: 0}
# Lo captura una capturista de la dirección general del lugar —en la DGIVA,
# alternando entre las dos—, salvo la 16: la capturó la DGIVA y, por el punto,
# se fue a la DGCORENADR. Quien la capturó la sigue viendo (DEC-256).
CAPTURA_DE_OTRA = {16: 'DGIVA'}
HECHOS_DUPLICADO = 'En el predio de junto levantan varios pisos sin ningún permiso a la vista; ya lo habían reportado otros vecinos.'
# Marcas que el servidor pondría al recibir (documento 15; SIA-15, SIA-26).
MARCA = {6: 'humanidad', 7: 'rafaga', 11: 'completitud'}
# Además de fotos, el formulario admite videos, PDF, Word y Excel (DEC-120):
# uno de cada uno, para que el expediente muestre todas las clases de
# evidencia (DEC-254).
# Y una foto tomada a unos tres kilómetros del lugar: el expediente avisa que
# conviene revisar si es el mismo sitio (DEC-253).
FOTO_LEJOS = 12
# Una denuncia de cascajo en una barranca, para que el tablero tenga de cada
# zona protegida que desagrega (DEC-259): el punto se busca dentro del
# polígono de la barranca, con el mismo cruce del formulario.
EN_BARRANCA = {29: 'Tarango (Puerta Grande y Puerta Colorado)'}
OTROS_ARCHIVOS = {2: {'name': 'video-del-lugar.mp4', 'size': 18350080}, 9: {'name': 'escrito-de-vecinos.pdf', 'size': 412160},
                  16: {'name': 'acta-de-asamblea-vecinal.docx', 'size': 98304}, 20: {'name': 'registro-de-quejas.xlsx', 'size': 61440}}
# Cinco de las más antiguas, todas cerradas, llegaron el año anterior: el
# tablero y el mapa tienen así dos años que comparar (DEC-251). Se recorren
# 52 semanas, que caen en el mismo día de la semana, para que los días
# hábiles se cuenten igual que si fueran de este año.
ANIO_ANTERIOR = {32, 34, 36, 38, 39}
UN_ANIO = datetime.timedelta(weeks=52)
# Una en análisis en la que se señala a una autoridad: la que puede terminar en
# recomendación.
AUTORIDAD = 11
# ---- El turnado entre las dos direcciones generales (DEC-270) ----
# La 15 llegó a la DGIVA porque el punto quedó en la entrada, en suelo urbano,
# y las casas están en el bosque: la returnó y la DGCORENADR no la ha recibido.
# La 10 la devolvieron las dos y espera a la Oficina de la Secretaría.
RETURNADA, POR_RESOLVER = 15, 10
# Dos de la DGIVA que siguen en análisis con el plazo vencido, para que las
# vencidas no sean casi todas de una sola dirección general.
DEMORADAS = (18, 21)
REFERENCIAS_DE = {RETURNADA: 'El punto quedó en la entrada del camino; las casas están más adentro, en el bosque.'}
MOTIVO_RETURNO = {RETURNADA: 'El punto quedó en la entrada, en suelo urbano; por las referencias, las casas están en suelo de conservación.',
                  POR_RESOLVER: 'El cascajo cae a la barranca, que se considera suelo de conservación.'}
MOTIVO_DEVOLUCION = 'El punto está en la calle, en suelo urbano, fuera de la zona que atiende esta dirección general.'
MOTIVO_SEGUNDA = 'El daño que se denuncia está en la barranca, no en la calle.'
# Compartidas con la otra área, sólo para que la conozca: la 13 ya la recibió;
# la 16, todavía no.
COMPARTIDA = {13: ('Los árboles derribados están junto al límite del suelo de conservación.', True),
              16: ('Los camiones salen hacia una colonia de suelo urbano, donde tiran la tierra.', False)}
# La otra dirección general le escribió a la que la conoce y falta contestar
# (DEC-275).
MENSAJE = {16: '¿Tienen otra denuncia de esos camiones en suelo urbano? Serviría para la visita.'}
# Quien analiza confirmó una materia distinta de la declarada (D-20).
MATERIA_CONFIRMADA = {12: 'impacto', 19: 'areas_verdes'}
# El resultado se notifica también cuando se remite, se acumula o se cierra de
# otra forma (falla D1): estas ya se notificaron; las demás, faltan. A la 29 le
# rebotó el correo y sigue por notificar (D2).
CIERRE_NOTIFICADO = {14, 32, 34}
REBOTADA = 29

def plan():
    """Una especificacion por denuncia, en el orden de los folios."""
    p = []
    materias = MATERIAS_IDS * 3
    for i in range(40):
        m = materias[i]
        grupo = 'zonas' if GRUPO[m] == 'zonas' else 'otras'
        bases = BASES[grupo]
        base = bases[i % len(bases)]
        # En las ANP federales y en el bosque urbano el punto no se mueve: El
        # Historico Coyoacan mide un kilometro y el AVA del escenario es
        # angosta; desplazado, el punto se sale del poligono.
        k = 0 if base in ('anp_coadmin', 'anp_federal', 'ava') else 1
        d = (((i * 7) % 9 - 4) * 0.0012 * k, ((i * 5) % 9 - 4) * 0.0012 * k)
        if i in DUPLICA:
            otra = p[DUPLICA[i]]
            m, base, d = otra['materia'], otra['base'], (otra['desplaza'][0] + 0.0002, otra['desplaza'][1] + 0.0002)
        anonima = i % 5 == 4
        corre = UN_ANIO if i in ANIO_ANTERIOR else datetime.timedelta(0)
        resp = 'empresa' if m in GIROS else ('gobierno' if base == 'gobierno' or i == AUTORIDAD else ('nose' if i % 3 == 0 else 'particular'))
        p.append({'i': i, 'base': base, 'materia': m, 'desplaza': d,
                  'hechos': HECHOS_DUPLICADO if i in DUPLICA else HECHOS_AUTORIDAD[m] if resp == 'gobierno' else HECHOS[m],
                  'referencias': REFERENCIAS_DE.get(i, REFERENCIAS[m]), 'pruebas': PRUEBAS[m], 'reporto': i % 3 == 0,
                  'sin_punto': i == SIN_PUNTO, 'punto_otra_alcaldia': i == ALCALDIA_DISTINTA,
                  'anonima': anonima, 'nombre': NOMBRE_LARGO if i == LARGO else NOMBRES[i % len(NOMBRES)],
                  'giro': 'Otro' if i == 26 else GIROS.get(m, ''), 'otro_giro': OTROS_GIROS.get(m, ''), 'responsable': resp,
                  'fecha_ms': int((HOY - corre - datetime.timedelta(days=round(i * 1.3, 2), hours=i % 7)).timestamp() * 1000),
                  'consecutivo': 101 + i, 'archivos': i % SIN_ARCHIVOS_CADA != 5, 'otro_archivo': OTROS_ARCHIVOS.get(i), 'en_barranca': EN_BARRANCA.get(i)})
    return p

ARMA = r"""(plan) => {
  const fuera = [], salida = [];
  /* El primer punto de una rejilla sobre la caja de la zona que el cruce del
     formulario reconoce como esa zona. */
  const puntoDentro = (nombre) => {
    const f = CAPAS_GEOM.find(x => x.p.nombre === nombre);
    const anillo = (f.g.type === 'Polygon' ? f.g.coordinates : f.g.coordinates[0])[0];
    const xs = anillo.map(q => q[0]), ys = anillo.map(q => q[1]);
    const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    for (let a = 1; a < 20; a++) for (let b = 1; b < 20; b++) {
      const lo = x0 + (x1 - x0) * a / 20, la = y0 + (y1 - y0) * b / 20;
      if (consultaCapas(la, lo).nombre === nombre) return [la, lo];
    }
    throw new Error('Sin punto dentro de ' + nombre);
  };
  for (const r of plan) {
    cargaEscenario(r.base); cfg.validar = true;
    const g = (k, v) => guarda(k, v);
    g('materia', r.materia); g('hechos', r.hechos);
    if (r.otro_archivo) archivos = archivos.concat([r.otro_archivo]);
    if (r.materia !== 'vehiculo') g('veh_servicio', ''); else g('veh_servicio', 'carga');
    /* Establecimiento y responsable, coherentes con la materia. */
    if (r.giro) {
      if (TIPOS_ESTAB.indexOf(r.giro) < 0) { fuera.push(r.i + ': el giro «' + r.giro + '» no está en el formulario'); continue; }
      g('es_estab', 'si'); g('tipo_estab', r.giro);
      g('tipo_estab_otro', r.giro === 'Otro' ? r.otro_giro : ''); g('nombre_estab', 'Negocio Ficticio ' + r.i);
    } else { g('es_estab', 'no'); g('tipo_estab', ''); g('tipo_estab_otro', ''); g('nombre_estab', ''); }
    g('tipo_denunciado', r.responsable);
    if (r.responsable === 'nose') g('resp_senas', 'Dos personas en una camioneta blanca, entre semana por la mañana.');
    if (r.responsable === 'gobierno') { g('autoridad_nivel', 'alcaldia'); g('resp_area', 'Dirección de Obras de prueba'); }
    /* Quien denuncia: con nombre ficticio o anónima con correo de ejemplo. */
    if (r.anonima) {
      g('identificacion', 'anonima');
      ['nombre','apellido_paterno','apellido_materno','dom_calle','dom_num_ext','dom_num_int','dom_entre_calles','dom_colonia','dom_cp',
       'dom_alcaldia','dom_municipio','dom_entidad','dom_fuera_cdmx','dom_tiene_mz_lote','dom_manzana','dom_lote','ruido_medicion'].forEach(k => g(k, ''));
      g('correo', 'anonima.' + String(r.i).padStart(2, '0') + '@ejemplo.local'); g('telefono', '');
    } else {
      g('identificacion', 'nombre');
      g('nombre', r.nombre[0]); g('apellido_paterno', r.nombre[1]); g('apellido_materno', r.nombre[2]);
      g('correo', r.nombre[0].split(' ')[0].toLowerCase() + '.' + String(r.i).padStart(2, '0') + '@ejemplo.local');
      g('telefono', '55000000' + String(r.i).padStart(2, '0'));
      /* Un escenario anónimo no trae domicilio: se le da uno de prueba. */
      if (!val('dom_calle') && !val('dom_fuera_cdmx')) {
        g('dom_tiene_mz_lote', 'no'); g('dom_num_ext', '10'); g('dom_colonia', 'La Joya'); g('dom_cp', '14090'); g('dom_alcaldia', 'Tlalpan');
      }
      g('dom_calle', 'Calle de Prueba ' + r.i);
      g('ruido_medicion', r.materia === 'ruido' ? 'si' : '');
    }
    /* El punto: el del escenario, un poco desplazado; o ninguno; o en otra
       alcaldía que la de la dirección. El formulario calcula lo demás. */
    if (r.sin_punto) {
      ['lat','lon','coord_pegar','alcaldia','capa_tipo','capa_clase','capa_categoria','capa_nombre','dg','remite_a','dg_nombre','dg_razon',
       'fuera','concurrencia','coadmin'].forEach(k => g(k, ''));
    } else {
      let la = +val('lat') + r.desplaza[0], lo = +val('lon') + r.desplaza[1];
      if (r.punto_otra_alcaldia) { la = 19.3720; lo = -99.1580; }
      if (r.en_barranca) [la, lo] = puntoDentro(r.en_barranca);
      analizaCapas(la.toFixed(6), lo.toFixed(6));
      if (val('fuera') === 'si') { fuera.push(r.i); continue; }
      g('lat', la.toFixed(6)); g('lon', lo.toFixed(6)); g('coord_pegar', la.toFixed(6) + ', ' + lo.toFixed(6));
    }
    actualizaAvisoAlcaldia();
    g('referencias', r.referencias); g('otras_pruebas', r.pruebas);
    g('reporto_antes', r.reporto ? 'si' : 'no');
    g('gestiones', r.reporto ? 'Lo reporté a la alcaldía ' + (val('alcaldia') || val('alcaldia_dir')) + ' y no hubo respuesta.' : '');
    g('ubicacion_origen', val('lat') ? 'punto' : 'direccion');   /* como al enviar */
    const recibida = horaDeLaCiudad(new Date(r.fecha_ms));
    const cons = String(r.consecutivo).padStart(6, '0');
    g('fecha_acuse', recibida);
    g('folio', 'SEDEMA/DEN/' + recibida.slice(0, 4) + '/' + cons + '-' + digitoLuhn(recibida.slice(0, 4) + cons));
    g('fecha_hecho', recibida.slice(0, 8) + String(Math.max(1, +recibida.slice(8, 10) - 9)).padStart(2, '0'));
    /* Lo que llega por otro canal pasa por el modo captura del formulario
       (AD-03): su paso 0, su soporte y la recepción original, como al guardar. */
    if (r.captura) {
      cfg.captura = true;
      g('canal', r.canal); g('recepcion_fecha', r.captura.fecha); g('recepcion_hora', r.captura.hora);
      g('folio_origen', r.captura.folio_origen); g('recibio', r.captura.recibio); g('soporte', r.captura.soporte);
      g('fecha_recepcion_original', r.captura.fecha + 'T' + r.captura.hora + ':00' + recibida.slice(-6));
      g('verificacion', '');
    } else g('verificacion', 'si');
    /* Cada una pasa la validación de sus pasos, como si se hubiera enviado. */
    const malos = [];
    for (let n = r.captura ? 0 : 1; n <= 5; n++) { irA(n); if (!valida(n)) malos.push(n + ':' + Object.keys(MOTIVO).join(',')); }
    if (malos.length) { fuera.push(r.i + ' no valida ' + malos.join(' ')); continue; }
    /* Los nombres se sueltan como al enviar: en la anónima, los neutros (DEC-283). */
    archivos = archivos.map((a, i) => Object.assign({}, a, {name: nombreDeArchivo(a, i)}));
    if (r.captura) g('soporte', nombreDeSoporte());
    estado = armaDenuncia();
    const datos = {}; Object.keys(estado).sort().forEach(k => { if (estado[k] !== '' && estado[k] != null) datos[k] = estado[k]; });
    /* Lo capturado, en el orden del acuse y con el id de cada bloque, y el
       fundamento que citó el acuse (documento 22, §3.3). Sin género ni edad:
       en el módulo solo aparecen en agregado (documento 22, §7). */
    const sg = val('sexo_genero'), er = val('edad_rango'), suyos = archivos;
    g('sexo_genero', ''); g('edad_rango', '');
    if (!r.archivos) archivos = [];
    const caja = document.createElement('div'); caja.innerHTML = pRevision();
    const idDe = Object.fromEntries([...caja.querySelectorAll('.rev-bloque')].map(b => [b.querySelector('.rev-rotulo').textContent.trim(), b.id.slice(3)]));
    if (Object.keys(idDe).length === 0) { fuera.push(r.i + ' la revisión no trae bloques con id'); continue; }
    const acuse = {fundamento: fundamentoAcuse(), bloques: datosDelAcuse().map(b => ({id: idDe[b.titulo], titulo: b.titulo, filas: b.filas}))};
    g('sexo_genero', sg); g('edad_rango', er); archivos = suyos;
    salida.push({i: r.i, datos: datos, acuse: acuse, archivos: r.archivos ? archivos.map(a => ({name: a.name, size: a.size})) : []});
  }
  return {salida, fuera};
}"""

def foto(i, datos, j, a):
    """Lo que el formulario guarda de cada foto (DEC-121), con valores de
    prueba: la huella es de un texto, no de una imagen, y el lugar de captura
    cae junto al punto. Un PNG no trae EXIF, y la segunda foto de cada
    denuncia viene sin GPS, como pasa a menudo."""
    a = dict(a)
    ext = a['name'].rsplit('.', 1)[-1].lower()
    if ext not in ('jpg', 'jpeg', 'png'):
        return a
    a.update({'size_original': a['size'] * 4 + 81920 * (j + 1),
              'sha256_original': hashlib.sha256(('ficticio:%s:%s' % (datos['folio'], a['name'])).encode()).hexdigest(),
              'dimensiones': '2048x1536', 'optimizada': True, 'tipo': 'image/jpeg'})
    if ext != 'png' and datos.get('fecha_hecho'):
        a['fecha_captura'] = '%sT%02d:%02d:00' % (datos['fecha_hecho'], 8 + (i + j) % 10, (i * 7 + j * 13) % 60)
        if j == 0 and datos.get('lat'):
            a['lat_captura'] = round(float(datos['lat']) + (0.03 if i == FOTO_LEJOS else 0.0001), 6)
            a['lon_captura'] = round(float(datos['lon']) - 0.0001, 6)
    return a

def entre_marcas(texto, inicio, fin, nuevo):
    """Reemplaza lo que hay entre la marca de inicio y la primera de fin que la
    sigue (las marcas se conservan). Se detiene si la de inicio no esta
    exactamente una vez o si no la sigue una de fin."""
    a = [m.end() for m in re.finditer(re.escape(inicio), texto)]
    b = texto.find(fin, a[0]) if len(a) == 1 else -1
    if b < 0:
        sys.exit('ERROR: no se encontraron, una sola vez y en orden, las marcas «%s» … «%s» en la maqueta.' % (inicio[:50], fin[:50]))
    return texto[:a[0]] + nuevo + texto[b:]

def es_habil(f):
    """Con el calendario de la maqueta (DEC-275)."""
    return f.weekday() < 5 and not any(x['de'] <= f.isoformat() <= x['a'] for x in INHABILES)

def tramite(r, datos, estados_ids):
    """Lo que el módulo agrega: estado, área actual, turnos entre áreas,
    asignación, historial, notificación y marcas de revisión. Ciclo principal
    del bosquejo, con los casos laterales. Cada dato aparece desde el paso en
    que nace: la materia confirmada, al admitir; las fechas de la visita, al
    programarla y practicarla; el expediente, al iniciar el procedimiento, y el
    sentido, al resolver (documento 22, §4)."""
    i, dg = r['i'], datos.get('dg', '')
    otra = 'DGCORENADR' if dg == 'DGIVA' else 'DGIVA'
    camino = ['recibida', 'turnada', 'en_analisis', 'admitida', 'visita_programada', 'visita_practicada',
              'en_procedimiento', 'resuelta', 'notificada', 'concluida']
    especial = {SIN_PUNTO: 'por_ubicar', 8: 'sin_materia', RETURNADA: 'returnada', POR_RESOLVER: 'returnada', 22: 'acumulada',
                **dict.fromkeys(DEMORADAS, 'en_analisis')}
    if i in especial: final = especial[i]
    elif datos.get('remite_a'): final = 'remitida' if i % 2 == 0 else 'turnada'
    elif datos.get('tipo_denunciado') == 'gobierno' and i % 2 == 0 and i < 28: final = 'recomendacion'
    else: final = camino[min(len(camino) - 1, i // 4)]
    if final not in estados_ids:
        sys.exit('ERROR: el estado «%s» no existe en ESTADOS de la maqueta.' % final)
    if i in ANIO_ANTERIOR and final not in CIERRAN:
        sys.exit('ERROR: la denuncia %d llega el año anterior y no está cerrada («%s»).' % (i, final))
    if final == 'por_ubicar': pasos = ['recibida', 'por_ubicar']
    elif final in camino: pasos = camino[:camino.index(final) + 1]
    else: pasos = ['recibida', 'turnada', 'en_analisis', final]   # salidas laterales del ciclo
    if i == POR_RESOLVER: pasos += ['returnada', 'returnada']
    recibida = datetime.datetime.fromisoformat(datos['fecha_acuse'])
    hueco = (HOY - (UN_ANIO if i in ANIO_ANTERIOR else datetime.timedelta(0)) - recibida) / max(1, len(pasos))
    fechas = [(recibida + hueco * n).isoformat(timespec='seconds') for n in range(len(pasos))]
    # Los movimientos del personal, en días y horas de oficina y en orden.
    for n in range(1, len(pasos)):
        f = datetime.datetime.fromisoformat(fechas[n]).replace(hour=9 + n % 8)
        while not es_habil(f.date()): f -= datetime.timedelta(days=1)
        fechas[n] = max(f, datetime.datetime.fromisoformat(fechas[n - 1]) + datetime.timedelta(minutes=20)).isoformat(timespec='seconds')
    fecha = dict(zip(pasos, fechas))
    atiende = PERSONAL[dg][i % 2] if dg else ''
    confirmada = MATERIA_CONFIRMADA.get(i, datos['materia']) if 'admitida' in pasos else ''
    expediente = 'EXP-PRUEBA-%03d' % (100 + i) if 'en_procedimiento' in pasos else ''
    sentido = ('Se acreditó el incumplimiento' if i % 2 else 'No se acreditó el incumplimiento') if 'resuelta' in pasos else ''
    oficio = 'OFICIO-PRUEBA-%03d' % (100 + i) if final == 'remitida' else ''
    notas = {'recibida': 'Ingresó por ' + ('el formulario en línea' if r['canal'] == 'en_linea' else 'captura por personal') + '.',
             'por_ubicar': 'Llegó con dirección y sin punto.', 'turnada': 'Turnada a la %s y recibida.' % dg,
             'en_analisis': 'Asignada a %s.' % atiende, 'admitida': 'Materia confirmada: %s.' % NOMBRE_MATERIA.get(confirmada, ''),
             'visita_programada': 'Visita programada.', 'visita_practicada': 'Visita practicada.',
             'en_procedimiento': 'Expediente administrativo %s.' % expediente, 'resuelta': 'Sentido: %s.' % sentido,
             'notificada': 'Resultado entregado %s.' % ('en el correo' if datos['identificacion'] == 'anonima' else 'en el domicilio'),
             'concluida': 'Cierre del expediente.', 'remitida': 'A la %s, con el oficio %s.' % (datos.get('remite_a', ''), oficio),
             'acumulada': 'Es el mismo hecho que otra denuncia ya registrada.', 'sin_materia': 'La información no basta para ubicar el origen de la descarga.',
             'recomendacion': 'La autoridad señalada es una alcaldía.', 'returnada': MOTIVO_RETURNO.get(i, '')}
    de_atencion = ('admitida', 'visita_programada', 'visita_practicada', 'en_procedimiento', 'notificada')
    historial = [{'estado': e, 'fecha': f, 'nota': notas[e],
                  'persona': 'Sistema' if e in ('recibida', 'por_ubicar') else atiende if e in de_atencion else COORDINACION[dg]}
                 for e, f in zip(pasos, fechas)]
    turnos = []
    def turna(area, origen, quien, cuando, motivo='', tipo='atencion', recibe=True):
        turnos.append({'area': area, 'origen': origen, 'tipo': tipo, 'estado': 'recibido' if recibe else 'por_recibir',
                       'turnado_por': quien, 'turnado_en': cuando, 'motivo': motivo})
        if recibe: turnos[-1].update({'recibido_por': COORDINACION[area], 'recibido_en': cuando})
    if 'turnada' in pasos: turna(dg, dg, COORDINACION[dg], fecha['turnada'])
    area = dg
    if i == RETURNADA:
        area = otra
        turnos[-1]['estado'] = 'enviado'
        turna(otra, dg, COORDINACION[dg], fecha['returnada'], MOTIVO_RETURNO[i], recibe=False)
        historial[-1]['hecho'] = 'Returnada a la ' + otra
    if i == POR_RESOLVER:
        area = ''
        turnos[-1]['estado'] = 'enviado'
        turna(otra, dg, COORDINACION[dg], fechas[-3], MOTIVO_RETURNO[i])
        turnos[-1].update({'estado': 'devuelto', 'devuelto_en': fechas[-2]})
        turna(dg, otra, COORDINACION[otra], fechas[-2], MOTIVO_DEVOLUCION)
        turnos[-1].update({'estado': 'devuelto', 'devuelto_en': fechas[-1]})
        historial[-3]['hecho'] = 'Returnada a la ' + otra
        historial[-2].update({'hecho': 'Devuelta a la ' + dg, 'nota': MOTIVO_DEVOLUCION, 'persona': COORDINACION[otra]})
        historial[-1].update({'hecho': 'Devuelta por las dos: resuelve la Oficina de la Secretaría', 'nota': MOTIVO_SEGUNDA})
    if i in COMPARTIDA:
        motivo, enterada = COMPARTIDA[i]
        turna(otra, dg, COORDINACION[dg], fechas[-1], motivo, 'conocimiento', enterada)
        historial.append({'estado': final, 'fecha': fechas[-1], 'persona': COORDINACION[dg], 'hecho': 'Se dio vista a la ' + otra, 'nota': motivo})
    mensajes = []
    if i in MENSAJE:
        cuando = (HOY - datetime.timedelta(days=1)).isoformat(timespec='seconds')
        mensajes.append({'de': dg, 'persona': COORDINACION[dg], 'fecha': cuando, 'texto': MENSAJE[i]})
        historial.append({'estado': final, 'fecha': cuando, 'persona': COORDINACION[dg], 'hecho': 'Mensaje a la ' + otra, 'nota': MENSAJE[i]})
    notif = None
    medio = 'correo' if datos['identificacion'] == 'anonima' else 'domicilio'
    if 'notificada' in pasos: notif = {'medio': medio, 'fecha': fecha['notificada'], 'resultado': 'entregado'}
    elif i in CIERRE_NOTIFICADO or i == REBOTADA:
        cuando = (datetime.datetime.fromisoformat(fechas[-1]) + datetime.timedelta(days=1)).isoformat(timespec='seconds')
        notif = {'medio': medio, 'fecha': cuando, 'resultado': 'rebotado' if i == REBOTADA else 'entregado'}
        historial.append({'estado': final, 'fecha': cuando, 'persona': atiende, 'hecho': 'Intento de notificación' if i == REBOTADA else 'Resultado notificado',
                          'nota': 'El correo rebotó.' if i == REBOTADA else 'Entregado %s.' % ('en el correo' if medio == 'correo' else 'en el domicilio')})
    return {'estado': final, 'area_actual': area, 'asignado': CORREO[atiende] if 'en_analisis' in pasos and final != 'returnada' else '',
            'historial': historial, 'turnos': turnos, 'mensajes': mensajes, 'por_resolver': i == POR_RESOLVER,
            'materia_confirmada': confirmada, 'visita_programada': fecha.get('visita_programada', '')[:10],
            'visita_practicada': fecha.get('visita_practicada', '')[:10], 'expediente': expediente,
            'resolucion': fecha.get('resuelta', '')[:10], 'sentido': sentido,
            'autoridad': datos['remite_a'] if final == 'remitida' else '', 'oficio': oficio,
            'notificacion': notif, 'acumulada_en': None, 'marcas': [MARCA[i]] if i in MARCA else []}

# ---------------------------------------------------------------------------
proto = PROTO.read_text(encoding='utf-8')
raiz = re.search(r'(?ms)^:root\{.*?^\}', proto)
if not raiz:
    sys.exit('ERROR: no se encontro :root en el prototipo.')
LOGO_BARRA = PROTO.parent.parent / 'insumos' / 'logo-sedema-620.png'
logo = ('<img class="sb-logo" src="data:image/png;base64,%s" width="620" height="125" '
        'alt="Gobierno de la Ciudad de México · Secretaría del Medio Ambiente">'
        % base64.b64encode(LOGO_BARRA.read_bytes()).decode('ascii'))

def capa(nombre):
    """Una capa del SIA tal como la trae el prototipo: var NOMBRE=<JSON>;"""
    m = re.search(r'(?m)^var %s=(.*);$' % nombre, proto)
    if not m:
        sys.exit('ERROR: no se encontró la capa %s en el prototipo.' % nombre)
    return json.loads(m.group(1))
def funcion(nombre):
    """Una función del prototipo tal como está escrita allá."""
    f = re.search(r'(?ms)^function %s\(.*?^\}' % nombre, proto)
    if not f:
        sys.exit('ERROR: no se encontró la función %s en el prototipo.' % nombre)
    return f.group(0)
if not ARTE.exists():
    sys.exit('ERROR: no existe %s; corre antes construccion/construir.py.' % ARTE)

TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">' + ARTE.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_page()
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(300)
    estados_ids = pg.evaluate("() => ESTADOS.map(e => e.id)")
    CIERRAN = pg.evaluate("() => ESTADOS.filter(e => e.cierra).map(e => e.id)")
    marcas_ids = pg.evaluate("() => MARCAS.map(m => m.id)")
    INHABILES = pg.evaluate("() => INHABILES")
    personal = pg.evaluate("() => PERSONAL")
    CORREO = {x['nombre']: x['correo'] for x in personal}
    PERSONAL = {dg: [x['nombre'] for x in personal if x['dg'] == dg and x['perfil'] == 'atencion'] for dg in ('DGIVA', 'DGCORENADR')}
    COORDINACION = {dg: next(x['nombre'] for x in personal if x['dg'] == dg and x['perfil'] == 'coordinacion') for dg in ('DGIVA', 'DGCORENADR')}
    CAPTURISTAS = {dg: [x['nombre'] for x in personal if x['dg'] == dg and x['perfil'] == 'capturista'] for dg in ('DGIVA', 'DGCORENADR')}
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(600)
    MATERIAS_IDS = pg.evaluate("() => MATERIAS.map(m => m.id)")
    materias = pg.evaluate("() => MATERIAS.map(m => ({id: m.id, nom: m.nom}))")
    NOMBRE_MATERIA = {m['id']: m['nom'] for m in materias}
    GRUPO = pg.evaluate("() => Object.fromEntries(MATERIAS.map(m => [m.id, m.g]))")
    canales = pg.evaluate("() => CANALES_CAPTURA.map(c => ({id: c.id, nom: c.nom}))")
    canales_ids = ['en_linea'] + [c['id'] for c in canales]
    P = plan()
    for r in P:
        r['canal'] = CANAL.get(r['i'], 'en_linea')
        if r['canal'] != 'en_linea':
            # Lo que llega por ventanilla o teléfono llega en horario de
            # oficina, un día antes de capturarse.
            recibida = datetime.datetime.fromtimestamp(r['fecha_ms'] / 1000, HOY.tzinfo)
            original = (recibida - datetime.timedelta(days=1)).replace(hour=9 + r['i'] % 8, minute=(r['i'] * 7) % 60)
            r['captura'] = {'fecha': original.strftime('%Y-%m-%d'), 'hora': original.strftime('%H:%M'),
                            'folio_origen': 'OP-%d-%04d' % (original.year, 500 + r['i']), 'recibio': 'Persona de Oficialía de prueba',
                            'soporte': SOPORTE[r['canal']]}
    hecho = pg.evaluate(ARMA, P)
    # Las opciones de género y edad, como las ofrece el paso 5 del formulario,
    # para que el tablero las cuente con los mismos nombres.
    estadistica = pg.evaluate("""() => { cargaEscenario('urbano'); irA(5);
      const o = k => [...document.querySelectorAll('#f_' + k + ' option')].filter(x => x.value).map(x => ({v: x.value, t: x.textContent}));
      return {sexo_genero: o('sexo_genero'), edad_rango: o('edad_rango')}; }""")
    nav.close()
TMP.unlink(missing_ok=True)
if not (estadistica['sexo_genero'] and estadistica['edad_rango']):
    sys.exit('ERROR: no se encontraron en el paso 5 del formulario las opciones de género y edad.')
if hecho['fuera']:
    sys.exit('ERROR: denuncias de prueba que no se pudieron armar: %s' % hecho['fuera'])
if any(c not in canales_ids for c in set(CANAL.values()) | {'en_linea'}):
    sys.exit('ERROR: un canal del generador no existe en CANALES_CAPTURA del formulario.')
if any(x not in marcas_ids for x in MARCA.values()):
    sys.exit('ERROR: una marca del generador no existe en MARCAS de la maqueta.')

denuncias = []
por_i = {r['i']: r for r in P}
for s in hecho['salida']:
    r = por_i[s['i']]
    d = {'es_ficticio': True, 'canal': r['canal'], 'datos': s['datos'],
         'archivos': [foto(r['i'], s['datos'], j, a) for j, a in enumerate(s['archivos'])]}
    if r['canal'] != 'en_linea':
        # Canal, recepción original, folio de origen, quién recibió y soporte
        # vienen en los datos, como los guarda el formulario; quién capturó lo
        # da la cuenta del módulo (AD-03).
        quienes = CAPTURISTAS[CAPTURA_DE_OTRA.get(r['i'], s['datos']['dg'])]
        quien = quienes[r['i'] % len(quienes)]
        d['captura'] = {'capturo': quien, 'cuenta': CORREO[quien], 'dg': next(x['dg'] for x in personal if x['nombre'] == quien)}
    d['acuse'] = s['acuse']
    d['tramite'] = tramite(r, s['datos'], estados_ids)
    denuncias.append(d)
# Una acumulada apunta a otra de su misma materia: la principal.
for d in denuncias:
    if d['tramite']['estado'] == 'acumulada':
        principal = next(x for x in denuncias if x is not d and x['datos']['materia'] == d['datos']['materia'])
        d['tramite']['acumulada_en'] = principal['datos']['folio']

DATOS.write_text(json.dumps(denuncias, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')

# Las capas del mapa, las mismas del mapa vectorial del formulario: contorno,
# alcaldías y suelo de conservación completos; de las Áreas Naturales
# Protegidas y de Valor Ambiental, solo las que tocan las denuncias de prueba,
# porque se dibuja lo que resulta del cruce y poco más.
zonas = {d['datos'].get('capa_nombre') for d in denuncias}
capas = {'bbox': capa('CDMX_BBOX'), 'borde': capa('CDMX_BORDE'),
         'alcaldias': [{'nombre': f['p']['nombre'], 'g': f['g']} for f in capa('CAPAS_ALCALDIAS')],
         'suelo': [f['g'] for f in capa('CAPAS_SUELO')],
         'zonas': [{'nombre': f['p']['nombre'], 'g': f['g']} for f in capa('CAPAS_GEOM') if f['p']['nombre'] in zonas]}

m = MAQUETA.read_text(encoding='utf-8')
m = entre_marcas(m, '/* ==== %s: variables de :root (construccion/generar_admin.py; no se edita aquí) ==== */' % INICIO,
                 '/* ==== %s ==== */' % FIN, '\n' + raiz.group(0) + '\n')
m = entre_marcas(m, '<!-- ==== DESDE activos-sedema: logotipo de la barra (construccion/generar_admin.py; no se edita aquí) ==== -->',
                 '<!-- ==== FIN DEL LOGOTIPO DE LA BARRA ==== -->', '\n      ' + logo + '\n')
m = entre_marcas(m, '/* ==== %s: catálogos y denuncias ficticias (construccion/generar_admin.py; no se edita aquí) ==== */' % INICIO,
                 '/* ==== %s ==== */' % FIN,
                 '\nvar HOY = ' + json.dumps(HOY.isoformat(timespec='seconds')) + ';\n'
                 'var MATERIAS = ' + json.dumps(materias, ensure_ascii=False) + ';\n'
                 'var OPCIONES_ESTADISTICA = ' + json.dumps(estadistica, ensure_ascii=False) + ';\n'
                 'var CANALES_CAPTURA = ' + json.dumps(canales, ensure_ascii=False) + ';\n'
                 'var CAPAS = ' + json.dumps(capas, ensure_ascii=False, separators=(',', ':')) + ';\n'
                 # Si un punto cae dentro de una capa se decide igual que en el formulario.
                 + '\n'.join(funcion(n) for n in ('ptEnAnillo', 'ptEnPoligono', 'ptEnGeom')) + '\n'
                 'var DENUNCIAS = ' + json.dumps(denuncias, ensure_ascii=False) + ';\n')
# El menú de pruebas del estándar, de su copia fijada (DEC-279).
menu = (RAIZ / 'construccion' / 'terceros' / MENU / 'menu-de-pruebas.js').read_bytes()
if hashlib.sha256(menu).hexdigest() != HUELLA_MENU:
    sys.exit('ERROR: menu-de-pruebas.js no es la copia fijada de %s (la huella no coincide).' % MENU)
m = entre_marcas(m, '<script data-tercero="%s">' % MENU, '</script>', '\n' + menu.decode('utf-8').strip() + '\n')
MAQUETA.write_text(m, encoding='utf-8', newline='\n')
print('maqueta de administración: %d denuncias ficticias; %.1f KB' % (len(denuncias), len(m.encode('utf-8')) / 1024))
