# Formulario web de Denuncia Ambiental · Qué resuelve el servidor del SIA

**Versión:** 1.4 · 29 de diciembre de 2026
**Para qué sirve este documento.** Es la lista de lo que el Sistema de Información Ambiental tiene que construir cuando monte el formulario en su servidor: todo lo que el prototipo **simula, deja en el navegador o pospone «para la versión funcional»**, reunido en un solo lugar con su origen y con la condición para darlo por hecho. Lo citan los documentos 01 y 04.
**Cómo se mantiene.** Cuando una decisión nueva deje algo para el servidor, se agrega aquí, con su clave `SIA-NN`, en la misma sesión en que se registra en el documento 05. Una tarea terminada no se borra: se marca con la fecha y el commit que la cerró.

---

## 1. La regla que gobierna todo

El prototipo valida para **ayudar**; el servidor valida para **defender**. Lo que el servidor no revise no está revisado, porque la computadora de quien denuncia es suya y puede saltarse cualquier control de la página (documento 15, §2).

De ahí tres consecuencias que valen para cada tarea de esta lista:

1. **Toda validación del navegador se repite en el servidor**: obligatoriedad, formatos, intervalos y punto dentro de la Ciudad.
2. **Todo lo que decide competencia o identidad lo pone el servidor**: el cruce espacial, el folio, la clave de consulta y la hora de recepción.
3. **Ningún servicio externo puede impedir que se reciba una denuncia.** Si la geocodificación o la prueba de humanidad no responden, la denuncia se recibe y se marca para revisión.

---

## 2. Tareas, por fase

Las fases son las del documento 11. La etapa 3 de la Oficina de la Secretaría, «implementación en el SIA», reúne las fases 2, 3, 4 y 6.

### Fase 2 · Contrato de datos y servicios

| Clave | Tarea | Se da por hecha cuando | Origen |
|---|---|---|---|
| **SIA-01** | **Contrato de la interfaz**: qué recibe y qué devuelve cada operación —alta de denuncia, carga de evidencia, cruce espacial, geocodificación, resolución de enlace corto y consulta por folio— | El contrato reproduce el comportamiento del prototipo validado; si aparece un caso que el prototipo no resuelve, se corrige primero el prototipo | Documento 11, fase 2 |
| **SIA-02** | **Diccionario de datos y modelo entidad-relación**, a partir del documento 09 —que se genera del código— y de los catálogos del documento 04 convertidos en tablas | Cada campo del documento 09 tiene tipo, longitud, obligatoriedad, catálogo y regla de validación | Documento 11, fase 2 |
| **SIA-03** | **Campos de canal y origen** para la captura por personal: canal, origen, fecha de recepción original, folio de origen, quién recibió, quién capturó y soporte | Están en el modelo aunque el módulo se construya en la fase 5 | AD-03, DEC-154 |

### Fase 3 · Servicios de territorio

| Clave | Tarea | Se da por hecha cuando | Origen |
|---|---|---|---|
| **SIA-04** | **Capas completas, documentadas y válidas.** Declarar dónde viven las capas completas de alcaldías, AVA y ANP y suelo de conservación —el prototipo sólo tiene las simplificadas a unos 8 m—; declarar la proyección de `alcaldias.geojson`; normalizar los atributos crudos de `suelo_conservacion.geojson` y darle una clave estable; verificar la validez topológica de las tres | Auditoría 6 corrida sin hallazgos abiertos | Documento 12, §4; antes P-12 |
| **SIA-05** | **Servicio de cruce espacial en el servidor**, contra las capas completas (PostGIS o el mismo algoritmo de punto en polígono). Devuelve alcaldía, tipo de zona, AVA o ANP, concurrencia federal-local y área que atiende | El mismo punto da el mismo resultado en el prototipo y en el servicio sobre al menos cincuenta puntos de prueba que cubran las seis situaciones de la jerarquía de turnado, bordes y traslapes | Documento 11, fase 3; antes P-12; DEC-117 |
| **SIA-06** | **Geocodificación propia**, sólo como comodidad: propone el punto a partir de la dirección y nunca lo fija. **No puede publicarse apuntando al servicio público de Nominatim**, que lo prohíbe. Ruta recomendada: buscador propio con el catálogo de colonias y la capa de vialidades de la Ciudad; Photon autoalojado como respaldo | La dirección de quien denuncia no sale de la Secretaría, y si el servicio cae el formulario sigue sirviendo | antes P-12; B-10 |
| **SIA-07** | **Catálogo oficial de colonias y códigos postales**, con su mecanismo de actualización, para validar la dirección y la estadística por colonia. Hoy el prototipo usa el IECM 2022 con su clave CVEUT | Catálogo cargado como tabla y versión registrada | P-16 |
| **SIA-08** | **Resolución de enlaces cortos de Google Maps** (`maps.app.goo.gl`). Servicio de una sola función: lista blanca de `maps.app.goo.gl`, `goo.gl` y `g.co`; se lee el encabezado `Location` sin seguir la redirección ni leer el cuerpo; tres segundos de espera, máximo dos redirecciones, sólo hacia `google.com/maps`; devuelve la coordenada o un error | Cumple las seis condiciones de la ficha de P-18 y tiene límite de peticiones por origen | P-18, DEC-88, RN-15 |
| **SIA-09** | **Ubicar al recibir las denuncias que llegan sin punto.** Con dirección y sin punto, el servidor geocodifica al guardar y aplica el cruce; lo que no resuelva va a la bandeja «por ubicar» con `ubicacion_origen` = «direccion» | El plazo para turnar no se consume esperando a que alguien ubique a mano lo que el servidor podía ubicar | DEC-123 |

### Fase 4 · Versión funcional del formulario

| Clave | Tarea | Se da por hecha cuando | Origen |
|---|---|---|---|
| **SIA-10** | **Alta y guardado de la denuncia**, con la validación completa repetida en el servidor: obligatoriedad por ruta, formatos, código postal del lugar entre 01000 y 16999, relato mínimo y prueba de texto legible, y punto dentro de la Ciudad verificado contra las capas | Una petición que se salta el navegador recibe el mismo rechazo, con el mismo motivo, que la pantalla | Documento 15, §3; RN-30 |
| **SIA-11** | **Folio y clave de consulta**, conforme al documento 19: `SEDEMA/DEN/AAAA/NNNNNN-V`, consecutivo de una secuencia de la base por año, carácter verificador Luhn sobre año y consecutivo, año del reloj del servidor en hora de la Ciudad. **Sólo se emite después de guardar**; un número perdido no se rellena ni se reasigna. Clave aleatoria de ocho caracteres sin 0, O, 1, I ni L, de la que **se guarda sólo la huella** | El navegador ya no genera folios; los casos particulares del documento 19, §6, se comportan como dice la tabla | Documento 19; DEC-151; RN-27 |
| **SIA-12** | **Evidencias.** Almacenamiento de hasta 10 archivos de hasta 25 MB (supuesto de P-06, por confirmar), con verificación del tipo real del archivo y no sólo de su extensión. Se conservan la huella SHA-256 del original y la fecha y el lugar de captura que el navegador extrajo antes de optimizar la foto. **Video y PDF escaneados pesados se optimizan en el servidor**, no en el teléfono | La huella guardada coincide con la que muestra el acuse, y una foto optimizada conserva su fecha y su lugar en el expediente | DEC-121; P-06 |
| **SIA-13** | **Acuse con los datos del servidor.** El PDF lleva el folio, la clave y la hora que emite el servidor; se apaga la marca «PROTOTIPO» y su leyenda (`ACUSE_PROTOTIPO`); el apartado «Fundamento» ya cita el Reglamento Interior según el área que recibe (P-01 resuelta, DEC-232). Conviene que el servidor guarde una copia del acuse en el expediente | El acuse descargado y el registro de la base dicen lo mismo | DEC-139, DEC-175, DEC-232 |
| **SIA-14** | **Croquis del acuse con calles.** El croquis actual se dibuja con las capas simplificadas y no trae calles. Con el servidor: mapa base con calles y nombres de vialidades, límite de la colonia y capas completas; dos vías, mosaicos del SIA con acceso entre dominios o acuse generado en el servidor | El recuadro del entorno muestra calles en zona urbana | AD-04 |
| **SIA-15** | **Prueba de humanidad**, siempre, también en la ruta anónima. El token se verifica **en el servidor**; si el servicio no responde, la denuncia se acepta y se marca para revisión. Recomendación: prueba de trabajo autoalojada; si se prefiere un servicio gestionado, la variante no intrusiva y declarada en el aviso de privacidad; nunca acertijos visuales | Tecnología elegida con la Unidad de Transparencia y verificación en servidor probada | Documento 15, control 1; DEC-86 |
| **SIA-16** | **Límite por origen y ventana de tiempo**, deslizante y por escalones, con la regla del documento 15, control 2: primero se endurece la prueba, después se muestra la pantalla de límite y al final se corta y se avisa al área. **Los valores los define el SIA, los guarda como configuración privada y no se publican** (DEC-287) | La pantalla de límite que ya trae el prototipo responde al límite real y no emite folio | Documento 15, control 2; DEC-86 |
| **SIA-17** | **Configuración fuera del código.** La clave del mapa base pasa de `configuracion-local.js` a variable de entorno; se alojan en la Secretaría la biblioteca del mapa y las tipografías, hoy servidas por `cdnjs.cloudflare.com` y `fonts.googleapis.com`; el dominio y los correos institucionales salen del código | Cambiar de dominio o de proveedor no obliga a tocar el código | B-09, B-10, DEC-36 |
| **SIA-18** | **Retirar del sitio público lo que sólo sirve para validar**: el panel de validación con sus escenarios de prueba, el modo revisión con su liga a la hoja de Google, el folio y la clave simulados, y la geocodificación de prueba. El cruce en el navegador puede quedarse como vista previa, pero **el que decide es el del servidor** | Ninguna de esas piezas carga en la versión publicada | DEC-153; documento 11, §6 |
| **SIA-19** | **Separar el archivo único y construir sobre el Estándar de formularios del SIA** (`SedemaOficina/estandares-sia`, carpeta `formularios/`; vigente al 29 dic 2026: 1.10.2). **Avanzada en DEC-276:** el prototipo ya usa las hojas, los iconos, los módulos de estilo y el marcado del estándar. **Falta:** separar los archivos, sustituir el motor de validación propio por el del estándar (`formkit.core.js`) y generar el esquema del servidor desde el HTML. Estructura, estilos y catálogos servidos por la interfaz y módulos, para que el área sustantiva actualice una materia o un giro sin tocar el código | La estructura del documento 11, §5, está en el repositorio; `auditar-campos` y `comprobar-formulario` del estándar corren sin hallazgos | Documento 11, §5; bitácora del 2 oct 2026; DEC-262; DEC-276 |
| **SIA-30** | **Limpieza de todo texto al guardar, en el servidor**, con una sola función aplicada en todas las puertas —formulario en línea, captura por personal y migración de la base histórica—: quita espacios al inicio y al final, cambia espacios raros (duro, tabulador, invisibles, guion suave) por uno normal, junta espacios dobles, cambia saltos de línea por espacio en campos de una línea y conserva párrafos en el relato, y normaliza acentos a una sola forma (Unicode NFC). No cambia mayúsculas, correos, folios ni nombres de archivo | Un mismo nombre pegado desde un PDF y escrito a mano se guardan iguales y la detección de duplicados (SIA-26) los encuentra | `reglas-sedema`, construir 4.9; DEC-262 |
| **SIA-31** | **Cada fecha con su rango, en el servidor**: fecha de los hechos no futura y con límite hacia atrás que fije la DGIVA; fecha de recepción original de la captura no futura y no anterior al inicio de la serie; se guarda en AAAA-MM-DD con la hora de la Ciudad. Fuera de rango, el rechazo dice el rango permitido | Una fecha con el año mal tecleado (2062 por 2026) se rechaza al guardar, con su motivo | `reglas-sedema`, construir 4.10; DEC-262 |
| **SIA-32** | **El modo captura sale de la sesión, nunca de la dirección.** En el prototipo se activa con `?modo=captura`; en el sistema, sólo una cuenta con perfil de capturista lo abre, el servidor rechaza un alta con medio distinto de «en línea» que no venga de esa sesión y registra quién capturó (SIA-03) | Abrir la dirección pública con `?modo=captura` no muestra la captura ni permite guardar como personal | `reglas-sedema`, interfaz 8.10.2; DEC-248; DEC-262 |
| **SIA-33** | **Forma del paquete del SIA** desde el primer día de la versión funcional: esquema propio en la base y cuenta `<siglas>_api` con lo mínimo, `territorio` leído y no copiado, bitácora que no se edita, archivo `VERSION` con el distintivo «Versión de prueba 0.N» en todas las pantallas hasta la instalación, y `docs/DECISIONES-SIA.md` con las nueve decisiones de la guía del SIA | El paquete pasa la lista de verificación de `proyecto-sia` | `proyecto-sia`; DEC-262 |
| **SIA-34** | **Cabeceras de seguridad que solo puede poner el servidor**, con el valor de partida que trae el estándar: la política de contenido como cabecera HTTP —hoy va dentro de la página, y ahí no puede impedir que otro sitio incruste el formulario (`frame-ancestors`)—, HTTPS obligatorio (`Strict-Transport-Security`), `X-Content-Type-Options`, `Referrer-Policy` y `Permissions-Policy` que permita la ubicación solo a esta página. Si el mapa base cambia de proveedor, su dirección entra en la política | Las cabeceras se ven en la respuesta del servidor y el formulario, incrustado en otro sitio, no carga | DEC-276 |
| **SIA-35** | **Quitar los datos ocultos de video, PDF y documentos** —autor, equipo, lugar y fecha— antes de que alguien los abra o descargue, y guardarlos aparte cuando sean prueba. Las fotos ya salen limpias del navegador, pero el servidor lo comprueba, y detecta la foto cortada: Firefox y Safari la abren a medias y no avisan. El nombre original de los archivos de una denuncia anónima no se guarda; en la captura anónima, el avance guardado conserva el nombre original del soporte hasta que se guarda la denuncia. Un archivo con extensión de foto que en realidad es otra cosa se conserva tal cual: el servidor debe detectarlo por su contenido, no por su nombre | Un video y un PDF de prueba con autor y ubicación se descargan del módulo sin esos datos | DEC-283 |
| **SIA-36** | **Acuse en PDF accesible y con todas las letras**: etiquetado para lector de pantalla, con idioma y título, y con tipografía incrustada. El del navegador no está etiquetado y escribe los nombres de otras lenguas con su letra base | El PDF pasa un comprobador de accesibilidad y un nombre como «Dvořák» se lee completo | DEC-283 |

### Antes del primer dato real

| Clave | Tarea | Se da por hecha cuando | Origen |
|---|---|---|---|
| **SIA-20** | **Auditoría de datos personales** (auditoría 16): control de acceso por perfil, bitácora de consultas y de cambios, cifrado en tránsito y en reposo, política de conservación y supresión, y tratamiento de los datos de terceros señalados como responsables | Auditoría corrida y política aprobada con la Unidad de Transparencia | Documento 12, §4; documento 09; AD-01 |
| **SIA-21** | **Auditoría de rendimiento** (auditoría 12), medida con red limitada | Tiempo de carga medido en teléfono con red lenta | Documento 12, §4 |
| **SIA-22** | **Prueba controlada** con un grupo reducido de personas usuarias y con personal de la DGIVA antes de la publicación abierta | Criterio de salida de la fase 4 cumplido | Documento 11, fase 4 |

### Fases 5 y 6 · Módulo interno y seguimiento ciudadano

| Clave | Tarea | Se da por hecha cuando | Origen |
|---|---|---|---|
| **SIA-23** | **Cuentas institucionales nominales** del personal, administradas por el SIA, con perfiles de capturista, directivos, atención, coordinación y administración; el de atención sólo ve las denuncias de su área y cada capturista sólo lo que capturó. Cada coordinación da de alta y de baja a su personal —capturistas, atención y coordinación—, y la baja no borra (DEC-252, DEC-256) En el módulo, el menú es la barra lateral estándar del SIA: el servidor entrega la sesión, el perfil y las pantallas que le tocan, y el perfil nunca viaja en la dirección (DEC-263). | Bitácora de accesos operando | AD-01, AD-03 |
| **SIA-24** | **Captura por personal** de lo que llega por Oficialía de Partes, teléfono, correo o comparecencia, en la misma serie de folios, con aviso de denuncias cercanas en lugar y fecha | Una semana de operación con todo lo recibido, por cualquier canal, en el sistema | AD-03; documento 11, fase 5 |
| **SIA-25** | **Bandeja, detalle, tablero y exportación** del módulo interno, con los indicadores del documento 15, §6: denuncias concluidas sin materia, expedientes acumulados por duplicado y tiempo hasta la primera valoración | El tablero distingue por canal | AD-01; documento 15, §6 |
| **SIA-26** | **Controles contra el abuso que siguen abiertos**: detección de duplicados por materia, punto y ventana de días, que acumula en lugar de abrir otro expediente; umbral de ráfaga que marca sin rechazar; y puntaje de completitud que ordena la cola. La verificación del correo no aplica mientras no haya servicio de envío | Decididos con la DGIVA y operando en el servidor | P-21, controles 3 a 6 |
| **SIA-27** | **Consulta ciudadana por folio y clave**: rechaza de inmediato un folio con carácter verificador inválido, compara la clave contra su huella y muestra sólo los estados visibles que defina P-14, sin datos personales en pantalla | Opera sobre estados que el módulo interno registra efectivamente | AD-02; P-14; documento 19, §4 |
| **SIA-28** | **Migración de la base histórica** al modelo nuevo, en lugar de recapturarla | Serie histórica comparable con la del formulario | AD-03, CP-5, DEC-289 |
| **SIA-29** | **Notificación por correo en la denuncia anónima**: servicio de envío institucional, con remitente de la Secretaría, para notificar el resultado al correo que deja quien denuncia sin nombre; el envío y su resultado quedan en el expediente, y el mensaje no lleva datos de la persona denunciada ni de terceros | Una notificación de prueba llega y queda registrada en el expediente | DEC-233 |

---

## 3. Lo que el SIA necesita de otros para cerrar su parte

| Lo que falta | Quién lo da | Detiene |
|---|---|---|
| Plazo para informar del trámite a quien pregunta por su folio (la parte abierta de P-07; P-01 ya está resuelta, DEC-226) | Dirección General de Inspección y Vigilancia Ambiental | SIA-27 |
| Aviso de privacidad reexpedido y los datos que le faltan (P-02, que absorbió P-19) | Unidad de Transparencia | La publicación; SIA-15 si se elige servicio gestionado |
| Catálogo de colonias, códigos postales y vialidades (P-16) | Agencia Digital de Innovación Pública | SIA-06, SIA-07 |
| Criterio de acumulación de duplicados | Dirección General de Inspección y Vigilancia Ambiental | SIA-26 |
| Número y peso de archivos admitidos (P-06) | Dirección General de Inspección y Vigilancia Ambiental | SIA-12 |
| Catálogo de giros o padrón de fuentes fijas | Dirección General de Inspección y Vigilancia Ambiental | SIA-02 |
| Catálogo de estados del expediente y estados visibles (P-14) | Área sustantiva | SIA-25, SIA-27 |
| Acta de validación del formulario | Dirección General de Inspección y Vigilancia Ambiental | Toda la fase 2 |

---

## 4. Registro de avance

| Clave | Fecha | Cómo se cerró |
|---|---|---|
| — | — | Ninguna tarea cerrada todavía |
