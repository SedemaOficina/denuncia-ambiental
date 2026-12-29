# Formulario web de Denuncia Ambiental · Ruta de trabajo y convenciones de código

**Versión:** 1.7 · 20 de octubre de 2026
**Para qué sirve este documento.** Fija el orden en que se construye el sistema, el criterio para dar por terminada cada fase y las reglas de código que se aplican desde la maqueta. Es el documento que se consulta antes de abrir cualquier módulo nuevo.

---

## 1. Principio rector

**Primero se congela el comportamiento, después se construye la infraestructura.** La maqueta no es un borrador desechable: es la especificación ejecutable del sistema. Cada campo, cada bifurcación y cada regla que queda validada en el prototipo se convierte, sin traducción, en el contrato de datos del servidor.

De ahí se sigue el orden: mientras el formulario ciudadano no esté validado por el área sustantiva, **no se abre ningún módulo complementario**. Un cambio de campo después de programar la base de datos, la bandeja y los tableros cuesta entre diez y veinte veces lo que cuesta hoy.

---

## 2. Fases, en orden, con criterio de salida

Ninguna fase inicia sin que la anterior cumpla su criterio de salida. El criterio es verificable: no es una opinión sobre el avance.

**Equivalencia con las tres etapas de la Oficina de la Secretaría** (documento 01): la etapa 1, validar el formulario, es la fase 1; la etapa 2, el módulo de acceso de la Secretaría, es la fase 5 y su tablero; la etapa 3, la implementación en el SIA, reúne las fases 2, 3, 4 y 6.

### Fase 1 · Maqueta del formulario ciudadano *(en cierre, DEC-229)*

> **Estado de cierre.** DEC-228 la dio por cerrada con los criterios 5, 6 y 7 sin cumplir; la auditoría del 20 de octubre de 2026 lo señaló y DEC-229 la devuelve a «en cierre». Cumplidos: 2, 3, 4 y 5 —el acta se firmó sobre la «Versión 30 · Validación DGIVA» (DEC-230)—. Falta, para cerrarla:
>
> - **Criterio 1.** Fundamento de «Plásticos de un solo uso», hoy hueco «[Art. __, fracc. __]» en el catálogo, y la opinión de Jurídica sobre las citas de otras cinco materias (DEC-285).
> - **Criterio 6.** P-02: los tres datos del aviso de privacidad.
> - **Criterio 7.** Respuesta a OBS-0024.
>
> Los tres dependen de otras áreas, no de código. El trabajo de la fase 2 que no depende de ellos —diccionario de datos y catálogos— puede adelantarse; la fase 1 no se declara cerrada hasta que los tres estén cumplidos. **Todo cambio visible desde aquí sale como «Versión 31» o posterior y se informa a la DGIVA (DEC-230).**

Prototipo navegable, sin servidor, con los datos y las capas embebidos.

**Criterio de salida**

1. Las diecinueve materias y sus fundamentos verificados contra el texto vigente.
2. Las bifurcaciones documentadas y simulables una por una desde el panel de pruebas.
3. El mapeo de campos obligatorios acordado con la Dirección General (documento 09). Hay una sola lista: el conmutador entre dos esquemas se retiró con DEC-97.
4. Auditorías de estilo, heurística y accesibilidad aplicadas y sin hallazgos abiertos de severidad alta.
5. **Acta de validación de la Dirección General de Inspección y Vigilancia Ambiental**, sobre una versión identificada del prototipo.
6. Pendientes jurídicos P-01 y P-02 resueltos: sin naturaleza del canal ni aviso de privacidad no hay publicación posible.
7. Observaciones de la hoja de revisión (DEC-153) con estado «Atendida» o «Descartada» y su respuesta; ninguna «Pendiente».

### Fase 2 · Contrato de datos y servicios *(preparación adelantada; abre al cerrar la fase 1, DEC-229)*

> **Antes de abrir esta fase: cambiar el entorno de trabajo a Claude Code.**
> **Acordado (DEC-221, 20 oct 2026).** Primera tarea de la fase: instalar Claude Code en la computadora de Liber. Con eso el commit y el `push` dejan de ser manuales; hasta entonces se sigue con «Push origin» en GitHub Desktop.
> Hasta aquí el trabajo ha sido un archivo y unos documentos, y la app de escritorio basta.
> De la fase 2 en adelante hay muchos archivos que correr y probar, migraciones, y trabajo
> continuo con el repositorio: eso pertenece a una herramienta que vive en la máquina, con
> la red y las credenciales de git de quien dirige el proyecto.
>
> **Qué se gana:** el `push` deja de depender de otra aplicación; se puede verificar
> cualquier servicio externo contra la red real; se prueba el archivo en su lugar, sin
> subirlo y bajarlo; y desaparecen los permisos de borrado que git necesita para operar.
>
> **Qué hay que prever:** se instala con una sola línea en PowerShell y no requiere
> Node.js, pero es una ventana de comandos. Las skills guardadas en la cuenta de claude.ai
> siguen funcionando ahí; la memoria del entorno actual no viaja, y por eso todo lo que
> importa vive en estos documentos y en el repositorio.
>
> **Qué se queda aquí:** el artefacto de validación con su historial de versiones, los
> documentos visibles desde el navegador y el teléfono, y la tarea programada de revisión
> de la Gaceta Oficial. No es una mudanza: es trabajar el código allá y la validación aquí,
> sobre el mismo repositorio.

Se congela lo validado y se traduce a especificación técnica, **antes de escribir código de servidor**.

**Productos**

- Diccionario de datos: nombre, tipo, longitud, obligatoriedad por esquema, catálogo de valores y regla de validación de cada campo.
- Catálogos como tablas: materias, tipos de establecimiento, tipos de denunciado, supuestos de derivación, estados del expediente.
- Contrato de la interfaz: qué recibe y qué devuelve cada operación —alta de denuncia, consulta de estatus, carga de evidencia, cruce espacial, geocodificación—.
- Modelo entidad-relación y política de conservación y supresión de datos personales.
- Campos de canal y origen para la captura por personal (AD-03, DEC-154): canal, origen, fecha de recepción original, folio de origen, quién recibió, quién capturó y soporte.

**Criterio de salida.** El contrato reproduce exactamente el comportamiento del prototipo validado. Si al escribirlo aparece un caso que el prototipo no resuelve, se corrige el prototipo primero y se vuelve a validar esa parte, nunca al revés.

### Fase 3 · Servicios de territorio

El cruce espacial deja el navegador y las geometrías simplificadas.

- Servicio propio de cruce contra las capas completas, en servidor (SIA-05 del documento 20; antes P-12).
- Catálogo oficial de colonias y códigos postales (P-16).
- Normalización de las categorías de la capa de origen (P-11).

**Criterio de salida.** El mismo punto arroja el mismo resultado en el prototipo y en el servicio, sobre un conjunto de al menos cincuenta puntos de prueba que cubra las seis situaciones de la jerarquía de turnado, incluidos los bordes y los traslapes.

### Fase 4 · Versión funcional del formulario

Persistencia, folio con consecutivo administrado, carga real de archivos y acuse en PDF con el folio que emite el servidor.

**Criterio de salida.** Prueba controlada con un grupo reducido de personas usuarias reales y con personal de la Dirección General, antes de la publicación abierta.

### Fase 5 · Módulo interno: captura por personal (AD-03) y seguimiento (AD-01)

En este orden (DEC-154):

1. **Captura por personal (AD-03).** El mismo formulario, con cuenta institucional, para registrar lo que llega por Oficialía de Partes, teléfono, correo o comparecencia. Va primero porque sin él el tablero mide sólo el canal en línea.
2. **Bandeja y detalle (AD-01).** Estados, asignación y turnado.
3. **Tablero, buscadores y exportación (AD-01).** Con todos los canales ya en la base.

**Criterio de salida.** Una semana de operación en la que todo lo recibido por cualquier canal está en el sistema y el tablero lo distingue por canal.

### Fase 6 · Seguimiento ciudadano (AD-02)

Consulta de estatus por folio y aportación posterior de información. La notificación de avance por correo sólo si se contrata un servicio de envío (DEC-134).

**Regla de precedencia.** AD-02 no se construye antes que AD-01: sólo puede mostrar estados que el área sustantiva registre efectivamente.

---

## 3. Convenciones de código

Se aplican desde la maqueta, no a partir del servidor.

### 3.1 Una sola fuente de verdad por concepto

Todo dato que gobierna el comportamiento se declara **una vez**, en una estructura con nombre, y todo lo demás se deriva de ella. El prototipo ya opera así y la regla se conserva:

| Estructura | Gobierna |
|---|---|
| `OBLIG` | Marca de opcionalidad en pantalla, validación y documento de mapeo de campos |
| `MATERIAS` y `GRUPOS_MATERIA` | Catálogo de supuestos, buscador, fundamento y texto del acuse |
| `DERIVA` | Supuestos de otras autoridades y sus pantallas |
| `ANP_COADMIN` | Las ocho Áreas Naturales Protegidas federales atendidas localmente |
| `LIMITES` y `ARCHIVOS` | Longitudes, tamaños y extensiones admitidas, en pantalla y en validación |
| `BIFURCACIONES` y `ESCENARIOS` | Tabla de variantes y escenarios de prueba cargables |

**Prohibido** repetir un valor que ya vive en una de estas estructuras. Si un número o una etiqueta aparece dos veces en el código, una de las dos está por quedar desactualizada.

### 3.2 Declarar en lugar de improvisar

Un valor que se usa más de una vez se declara. Una regla que se aplica en más de un lugar se convierte en función con nombre. Un estilo que se repite se convierte en clase. No se admiten literales sueltos ni estilos en línea repetidos.

### 3.3 Nomenclatura

- Identificadores y comentarios en **español**, sin acentos en los identificadores.
- Funciones: verbo en infinitivo o tercera persona —`consultaCapas`, `esObligatorio`, `bloqueDenunciado`—.
- Catálogos y constantes: mayúsculas —`MATERIAS`, `LIMITES`—.
- Campos del formulario: el nombre del campo es el mismo en `OBLIG`, en el `id` del control, en el `estado` y en el contrato de datos. Un campo, un nombre, en toda la cadena.

### 3.4 Comentarios

El comentario explica **por qué**, no qué. El código ya dice qué hace. Se comenta:

- La regla de negocio o la disposición normativa que sustenta una decisión, con su artículo.
- Toda solución no evidente, con el problema que resuelve.
- Todo supuesto provisional, marcado de modo que pueda localizarse —el prototipo usa `[pendiente]`—.

No se comenta lo obvio ni se deja código comentado: para eso está el control de versiones.

### 3.5 Accesibilidad y estilo

Las decisiones de las auditorías de estilo, heurística y accesibilidad son parte de las convenciones, no una revisión posterior: paleta y tipografía institucionales, contraste mínimo AA, foco visible,controles reales, sin código dentro de las etiquetas (DEC-276), y etiqueta asociada a cada control.

---

### 3.6 Organización de las hojas de estilo

Es donde más fácil se encima el trabajo, porque **el navegador no avisa**: si un selector se declara dos veces, no hay error; gana la última declaración y el resultado se ve raro sin que nada indique dónde. Las reglas siguientes existen para que eso no pueda ocurrir.

**Regla 1 · Un selector, una declaración.** Cada selector se declara **una sola vez** en el archivo. Si hace falta una excepción —un control que necesita otro alto mínimo—, se declara inmediatamente después de la regla base y **con un comentario que diga que es una excepción deliberada**. Una excepción anotada es mantenible; una repetición silenciosa, no.

**Regla 2 · Orden fijo de bloques.** La cascada resuelve sola los conflictos si el archivo respeta siempre este orden, de lo general a lo particular:

1. **Variables** de la identidad gráfica en `:root` —color, tipografía, tamaños, radios, espacios—.
2. **Reinicio y base de elementos** —`*`, `body`, `h1`–`h4`, `input`, `select`, `textarea`—.
3. **Estructura** —encabezado, contenedor, pie, renglones de campos, rejillas—.
4. **Componentes** —campo, botón, aviso, tarjeta, tabla, mapa, panel—.
5. **Estados** —`.campo.invalido`, `[aria-pressed="true"]`, `:focus-visible`, `:hover`—.
6. **Utilidades** —`.sub-seccion`, `.nota-gris`, `.oculto`—.
7. **Adaptaciones** —`@media` y `@supports`—, al final del componente al que pertenecen.

Una regla nueva se coloca en su bloque, **no al final del archivo**. Añadir al final es exactamente lo que produce el encimado.

**Regla 3 · Especificidad plana.** Se estiliza por **clase**. No se usan identificadores —`#algo`— para dar estilo, ni cadenas de descendencia de más de dos niveles. A igual especificidad, el orden manda y el orden está fijado por la Regla 2; en cuanto hay especificidades desiguales, la única forma de vencer una regla es escribir otra más específica, y ahí empieza la escalada que termina en `!important`.

**Regla 4 · Nada de `!important`.** La única excepción admitida es el bloque de `prefers-reduced-motion`, donde se anulan animaciones que el usuario pidió no ver. Cualquier otro `!important` es señal de que una regla anterior está mal colocada: se corrige la colocación, no se fuerza el resultado.

**Regla 5 · Una propiedad, un dueño.** Color, tipografía, tamaño, radio y espaciado provienen **siempre** de las variables de `:root`. No se escribe un valor de color fuera de ese bloque. Si un color hace falta y no existe como variable, se declara la variable.

**Regla 6 · Componente y modificador, sobre el mismo elemento.** El componente lleva su clase y la variante se añade como modificador en el mismo elemento —`.fila-op` y `.fila-op.otra`, `.btn` y `.btn-primario`, `.campo` y `.campo.invalido`—. No se crea una clase global nueva para una variante: se modifica la que ya existe.

**Regla 7 · El estado se lee del atributo, no de una clase paralela.** El resaltado de una opción elegida cuelga de `[aria-pressed="true"]`, no de una clase `.activa` que haya que sincronizar aparte. Así el estado visible y el estado que anuncia el lector de pantalla **no pueden divergir**, que es el defecto clásico de mantener ambos a mano.

**Regla 8 · `@media` y `@supports` sólo redeclaran lo que cambia.** Dentro de una adaptación se escribe únicamente la propiedad que varía en ese contexto. Repetir ahí la declaración completa del componente es duplicarlo, y a partir de ese momento hay dos lugares que mantener.

**Regla 9 · Sin estilos en línea.** Desde DEC-276 no se admite ninguno en el formulario: la política de seguridad de la versión publicada los bloquea. Lo que el código calcula se asigna como propiedad del elemento.

**Regla 10 · El estándar no se edita aquí.** Las hojas del Estándar de formularios viven en `construccion/terceros/estandar-formularios-1.10.2/` y entran al prototipo con `traer_estandar.py`. Lo propio del formulario va en su bloque, después. Si al estándar le falta algo, se anota en `APRENDIZAJES.md` y se propone (DEC-276).

**Verificación, en cada cierre de bloque de cambios**

1. Ningún selector declarado dos veces fuera de `@media` y `@supports`; las excepciones deliberadas, comentadas: `textarea`, `select` e `input[type=date]`, que tienen la regla común de los campos y una propia (DEC-227).

*Desde DEC-227 esta verificación la corre la batería 35 en cada cambio, sobre el prototipo y el artefacto.*
2. Ninguna propiedad declarada dos veces para el mismo selector.
3. Ningún `!important` fuera del bloque de movimiento reducido.
4. Ninguna clase declarada y no usada, considerando también las que se construyen por concatenación en el código.
5. Ningún valor de color fuera de `:root`.
6. Ningún estilo en línea (batería 61).

---

## 4. Regla contra el código zombi

**Código zombi** es todo aquello que permanece en el archivo sin ejecutarse: funciones que nadie llama, variables que se escriben y nunca se leen, clases de estilo sin uso, declaraciones duplicadas donde la segunda anula a la primera, y restos de versiones anteriores.

Importa por tres razones: induce a error a quien lea el código después, oculta defectos reales —una función duplicada puede estar ejecutando la versión equivocada—, y crece con cada iteración hasta volver el archivo inmanejable.

**Procedimiento, al cerrar cada bloque de cambios:**

1. Verificación de sintaxis del archivo completo.
2. Listado de funciones declaradas contra sus llamadas: cero funciones sin uso.
3. Listado de claves del estado escritas contra leídas: cero claves escritas y nunca leídas.
4. Listado de clases de estilo declaradas contra usadas, incluidas las que se construyen por concatenación.
5. Detección de declaraciones duplicadas.
6. Recuento de estilos en línea: los repetidos se convierten en clase.
7. Recorrido automatizado de los seis pasos y de todos los escenarios del panel, sin errores en consola.

Lo que se elimina se anota en la bitácora de este documento, con el motivo. **Nada se borra en silencio.**

---

## 5. Cuándo dejar el archivo único

El prototipo vive en un solo archivo por una razón: se abre con doble clic, se envía por correo y se revisa sin instalar nada. Esa ventaja se pierde en cuanto haya servidor.

**Punto de corte: al iniciar la Fase 4.** Desde DEC-276 el archivo único ya usa las hojas, los iconos y el marcado del Estándar de formularios; lo que falta es separarlo y adoptar su motor de validación. La separación queda así:

```
/publico
  index.html              estructura y accesibilidad
  /estilos
    identidad.css         variables de la identidad gráfica
    componentes.css       campos, botones, avisos, tablas
    pantallas.css         cada paso
  /datos
    materias.json         catálogos, servidos por la interfaz
    obligatoriedad.json
  /app
    estado.js             estado del formulario y persistencia
    campos.js             constructores de campo
    pasos.js              armado de cada pantalla
    validacion.js         reglas de obligatoriedad y formato
    mapa.js               mapa y cruce espacial
    envio.js              envío, folio y acuse
/servidor
  ...
```

Los catálogos dejan de ser literales en el código y pasan a servirse desde la interfaz: es lo que permite que el área sustantiva actualice una materia o un giro sin tocar el código.

---

## 6. Qué no se hace todavía

- No se abre el módulo de administración antes del acta de validación.
- No se programa persistencia mientras el diccionario de datos no esté cerrado.
- No se sustituye el cruce en navegador antes de tener el servicio de territorio probado contra el prototipo.
- No se incorpora ninguna cita normativa sin verificarla contra el texto vigente; donde falte, el hueco queda visible.

---

---

## 7. Cómo se piden y se cierran los cambios

Este apartado no es sobre el código: es sobre el **procedimiento de trabajo**. La persona que dirige el proyecto no programa, y no tiene por qué hacerlo: lo que necesita es un método que impida que los cambios se encimen.

### 7.1 Por qué se encima el trabajo

Tres causas, todas de procedimiento y ninguna de conocimiento técnico:

1. **Se pide el resultado, no el lugar.** «Quita eso» o «muévelo» sobre un archivo de cientos de páginas: si no se busca primero dónde ya está escrita esa regla, se escribe una nueva **encima** de la anterior. Las dos quedan; gana la última; nada avisa.
2. **Se pide a goteo.** Un ajuste suelto cada pocos minutos no deja momento para verificar. Los restos se acumulan entre petición y petición.
3. **No hay cierre.** Sin un punto donde se revisa y se anota lo hecho, nunca se sabe qué quedó vivo y qué quedó muerto.

### 7.2 Las tres defensas

**Primera · La regla se aplica sola.** Las convenciones de este documento están además guardadas como regla operativa, de modo que se apliquen en toda sesión de trabajo sobre el prototipo sin que haya que recordarlas ni repetirlas. Antes de añadir cualquier cosa se busca si ya existe; si existe, **se modifica lo que existe**; si se sustituye, lo viejo se elimina en el mismo movimiento.

**Segunda · Historial.** Antes de abrir un bloque de cambios se conserva la versión anterior en `prototipo/historial/` con la fecha y un nombre corto de lo que se va a hacer. Permite comparar y volver atrás sin depender de la memoria. El artefacto de prueba conserva además sus versiones numeradas.

**Tercera · Trabajo por bloques cerrados.** Un bloque es un conjunto de cambios con un mismo propósito —«ajustes de la pantalla de ubicación», «correcciones de la auditoría de accesibilidad»—. Se abre, se ejecuta completo, se verifica y se cierra. **No se abre un bloque nuevo con otro abierto.**

### 7.3 Cómo pedir un cambio

Cuatro datos. Con ellos, el cambio se hace en el lugar correcto y no se duplica:

| Dato | Ejemplo |
|---|---|
| **Dónde** | «En el paso 2, en el bloque de identificación del sitio» |
| **Qué debe lograr** | «Que el nombre comercial no se pida dos veces» |
| **Corrección o añadido** | «Es corrección: ya existe y está mal» / «Es añadido: no existe» |
| **Por qué**, si lo hay | «Porque el área lo pidió así» / «Porque la ley lo exige» |

El dato que más ahorra es el tercero. **«Es corrección» obliga a buscar lo que ya existe y modificarlo; «es añadido» autoriza a crear.** Decirlo evita la mayor parte de los solapamientos.

Lo que conviene evitar: pedir «y de paso…» con un bloque abierto. Se anota y entra en el bloque siguiente.

### 7.4 Cómo cerrar un bloque

Basta con decir **«cierra el bloque»**. Eso obliga a entregar, siempre lo mismo:

1. Verificación de sintaxis del archivo completo.
2. Auditoría de código muerto —las siete comprobaciones del apartado 4—.
3. Auditoría de hojas de estilo —las seis del apartado 3.6—.
4. Recorrido automatizado de los seis pasos y de todos los escenarios del panel, sin error en consola.
5. Prueba específica de lo que se acaba de cambiar.
6. Anotación en la bitácora de este documento: qué se eliminó y por qué.
7. Versión publicada del artefacto, con etiqueta de lo que contiene.

Si algo de eso no se entrega, el bloque no está cerrado.

### 7.5 Qué exigir siempre, sin pedirlo

- Que ningún número de artículo, fracción o numeral se escriba sin estar verificado contra el texto vigente; donde falte, el hueco queda visible.
- Que toda decisión quede en el documento de decisiones, con su motivo.
- Que nada se borre en silencio: lo eliminado se anota.
- Que se advierta cuando una petición contradiga una decisión anterior, en vez de ejecutarla sin más.

## 8. Bitácora de limpieza

### 18 de septiembre de 2026 · primera auditoría de código muerto

| Elemento | Naturaleza | Motivo de la eliminación |
|---|---|---|
| `function marca(k)` | Declaración duplicada | Declarada dos veces con cuerpo idéntico; la segunda anulaba a la primera. Se conservó una |
| `function aFC(capa,filtro)` | Función sin uso | Auxiliar de filtrado de capas de una versión anterior del cruce espacial; ninguna llamada |
| `function cargarEjemplo()` | Función sin uso | Cargador de datos de demostración, sustituido por `ESCENARIOS` y `cargaEscenario(id)` |
| `estado.decreto`, `estado.superficie` | Claves escritas y nunca leídas | Alimentaban la ficha bajo el mapa, suprimida por DEC-15. La fecha de decreto y la superficie permanecen en el catálogo `ANP_COADMIN` como dato documental |
| `estado.capa_grupo` | Clave escrita y nunca leída | El grupo de la capa se consume directamente del resultado del cruce |
| `.fallback`, `.req` | Clases de estilo sin uso | Restos de versiones anteriores de la barra de gobierno y del marcado de campos obligatorios |
| `.tipo-titulo` | Selector sin uso | Retirado de la lista de selectores de encabezado |
| Seis estilos en línea idénticos | Repetición | Convertidos en la clase `.sub-seccion`; cinco más, en `.nota-gris`. De 74 estilos en línea se pasó a 61 |

**Verificación posterior:** sintaxis correcta, doce escenarios cargados sin error, recorrido de los seis pasos sin error en consola, clases nuevas aplicadas en las pantallas correspondientes.

**Estado al cierre:** cero funciones sin uso, cero claves de estado sin lectura, cero clases de estilo huérfanas, cero declaraciones duplicadas.

### 18 de septiembre de 2026 · auditoría de hojas de estilo

| Elemento | Naturaleza | Efecto real |
|---|---|---|
| `.fila`, `.fila-3`, `.fila-2-1` | Selector declarado **cuatro veces**, con `display` y `grid-template-rows` en conflicto | Dentro de `@supports` se fijaba `grid-template-rows:subgrid` en el **renglón**, que no tiene rejilla padre de la cual heredar, y dos líneas después otra regla del mismo selector lo corregía a `auto auto auto auto`. Funcionaba por accidente: la segunda regla anulaba a la primera. Consolidado en una declaración por selector, con el comentario que explica por qué el renglón no lleva `subgrid` |
| `input[type=date]{min-height:46px}` | Regla redundante | Repetía el valor que ya fija la regla base de todos los controles |
| `textarea{min-height:130px}` | Excepción legítima | Se conserva y queda **anotada como excepción deliberada** a la regla base |
| Estilos en línea | Repetición | Ver la auditoría anterior: seis y cinco ocurrencias convertidas en `.sub-seccion` y `.nota-gris` |

**Verificación posterior:** cero selectores duplicados fuera de `@media` y `@supports` salvo la excepción anotada de `textarea`; `!important` únicamente en el bloque de movimiento reducido; alineación por subgrid comprobada por medición —los controles de un mismo renglón comparten el mismo borde superior al píxel—; seis pasos y doce escenarios sin error en consola.


### 18 de septiembre de 2026 · bloque «titularidad, repositorio y minimización»

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `LEEME.md` → `README.md` | Renombrado | Es el archivo que muestra la plataforma al abrir el repositorio; mantener los dos habría duplicado el mismo contenido |
| `.gitignore` | Añadido | Excluye la normativa de referencia (26 MB públicos y re-descargables), `prototipo/historial/` —la historia la lleva git— y `_to_delete/`. Cada exclusión razonada en el propio archivo |
| `OBLIG` | Ampliado | Cada campo declara `uso`, `dp` y `fin`. No se eliminó nada |
| `abreMapeo()` | Ampliado | Dos columnas nuevas en el comparativo: dato personal y uso declarado |
| `table.comp td.uso-campo` | Clase nueva | Columna de texto largo y secundario; declarada en el bloque de componentes, no al final del archivo |

**Verificación de cierre.** Sintaxis correcta. Cero funciones duplicadas, cero funciones sin uso, cero claves de estado sin lectura, cero clases de estilo huérfanas, cero `!important` indebidos. Un selector declarado dos veces: `textarea`, que es la excepción deliberada al alto mínimo, anotada como tal. Seis pasos y doce escenarios recorridos sin error en consola. Prueba específica: el comparativo muestra 47 campos con su uso, 20 marcados como dato personal, y totales 19 / 25 / 20, coincidentes con el documento 09. Auditoría de repositorio corrida antes del primer registro: sin secretos.

### 18 de septiembre de 2026 · bloque «dirección primero en el paso 2»

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Orden del paso 2 | Reordenado | La dirección va primero —calle, número, alcaldía, colonia, código postal— y el mapa debajo. Es como la gente piensa el lugar. **Invierte la dependencia declarada antes**, pero no la regla: el cruce que determina la competencia se sigue resolviendo sobre la coordenada (DEC-04) |
| `buscaDireccion()` → `ubicaPorDireccion()` | Sustituida | El buscador de texto libre desapareció: los campos de dirección **son** la búsqueda. La consulta se arma con calle, número, colonia y alcaldía |
| `.buscador` | Clase retirada | Quedó sin uso al retirar el buscador libre |
| `geocodificaInverso()` | Acotada | Sólo rellena campos vacíos: mover el punto ya no sobrescribe la dirección que la persona escribió |
| `alcaldia_difiere` | Clave nueva | El punto manda sobre la alcaldía —de ella depende el turnado— y cuando difiere de la elegida **se avisa en vez de cambiarla en silencio** |
| `resp_domicilio` en el bloque de empresa | Retirado | La razón social más el lugar de los hechos bastan para el emplazamiento, y es un dato que quien denuncia rara vez conoce. Se conserva en el bloque de persona física, donde puede ser el único modo de ubicarla |
| `sabe_permisos`, `reporto_antes` | Preguntas filtro nuevas | Dos campos de texto largos que la mayoría dejaba vacíos quedaron tras una pregunta de sí o no. La respuesta misma informa: saber que alguien ya reportó ante otra autoridad distingue el caso |
| Construcción del artefacto | Ajustada | El artefacto no tiene servicio de búsqueda: se retira el botón de ubicar y se corrige el texto del estado vacío, que nombraba un botón inexistente |

**Verificación de cierre.** Sintaxis correcta. Cero funciones duplicadas o sin uso, cero claves de estado sin lectura, cero clases de estilo huérfanas, cero `!important` indebidos; el único selector declarado dos veces es `textarea`, la excepción anotada. Orden del paso 2 comprobado por lectura del DOM: calle → número → alcaldía → colonia → código postal. Las dos preguntas filtro muestran y ocultan su campo según la respuesta. El bloque de empresa ya no pide domicilio; el de persona sí. El aviso de alcaldía discrepante persiste y desaparece cuando el punto llega a la alcaldía indicada. Seis pasos y doce escenarios sin error en consola.

**Nota sobre el método.** Durante la verificación se dio por defectuoso el aviso de alcaldía con base en una prueba cuyo patrón de búsqueda estaba mal escrito y nunca podía coincidir. El código estaba bien. Es el caso de «el método de verificación también se verifica»: la corrección aplicada —comparar contra la alcaldía que eligió la persona y no contra la última calculada— se conserva porque es más robusta, pero **no corrigó un defecto que estuviera ocurriendo**.

### 19 de septiembre de 2026 · bloque «un solo sentido y barra navegable»

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Variante A de identificación | Retirada | Criterio ya descartado que reabría la discusión en cada sesión (DEC-40) |
| `geocodificaInverso()` | Eliminada | El punto deja de escribir en la dirección. Una llamada menos a un servicio externo (DEC-41) |
| `alcaldia_difiere` → `alcaldia_punto` | Clave sustituida | Ya no marca una discrepancia resuelta: guarda la alcaldía que arroja la capa, sin tocar la capturada |
| `usaAlcaldiaDelPunto()` | Función nueva | Única vía por la que el mapa escribe en la dirección, y sólo a petición expresa |
| Etapas de la barra de progreso | `div` → `button` | Navegación entre pasos, con `aria-current` en el actual |
| `vaAlPaso(n)` | Función nueva | Reutiliza `valida()`: no se crea una segunda puerta con criterios propios |
| 79 secuencias `\uXXXX` | Convertidas a caracteres reales | **Defecto propio.** En las cadenas funcionaban, pero en los comentarios quedaban como basura ilegible. Se verificó que el texto renderizado de los seis pasos es idéntico antes y después |

**Verificación de cierre.** Sintaxis correcta. Cero funciones duplicadas o sin uso, cero claves de estado sin lectura, cero clases huérfanas, cero escapes literales; el único selector declarado dos veces es `textarea`, la excepción anotada. Comprobado que al colocar el punto en otra alcaldía **ninguno de los cinco campos de dirección cambia**, que la ficha muestra la alcaldía del punto y que la corrección sólo ocurre al pulsar el botón. En la barra: retroceder con un clic funciona; avanzar en modo de prueba funciona; con obligatoriedad activada y campos vacíos **no avanza y muestra el resumen de errores**; y con el punto fuera de la Ciudad **no avanza ni siquiera en modo de prueba**. Seis pasos y doce escenarios sin error en consola.

### 19 de septiembre de 2026 · bloque «barra fija»

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `.barra-fija` | Contenedor nuevo | Agrupa la barra de avance y el recordatorio de materia, y los fija arriba (DEC-43) |
| `chipMateria()` | Reubicado | Deja de pintarse dentro del contenido, que se reconstruye en cada paso, y se pinta una sola vez en la barra |
| `html{scroll-padding-top}` | Declaración nueva | Con la barra fija, todo desplazamiento automático debe detenerse por debajo de ella |

**Corrección durante el propio cierre.** La primera versión repartía `scroll-margin-top` entre `.campo`, `.tarjeta h2`, `.sub-seccion` y `.resumen-errores`, **cuatro selectores que ya estaban declarados en otro sitio**. La auditoría de hojas de estilo lo detectó: es exactamente la regla «un selector, una declaración». Se sustituyó por una sola declaración de `scroll-padding-top` en el contenedor de desplazamiento, que además cubre cualquier elemento y no sólo esos cuatro.

**Verificación de cierre.** Sintaxis correcta. Cero funciones duplicadas o sin uso, cero claves de estado sin lectura, cero clases huérfanas; el único selector declarado dos veces vuelve a ser `textarea`, la excepción anotada. Comprobado por medición que el recordatorio sigue visible tras desplazar 1 200 y 3 000 px, en pantalla de 1 100 y de 390 px; que no queda duplicado dentro del contenido; que no aparece en el paso 1 ni en el acuse; y que la barra ocupa 110 px en un teléfono de 760 px de alto. Seis pasos y doce escenarios sin error en consola.

### 19 de septiembre de 2026 · bloque «mejoras desde la ciudadanía» (segunda parte: estructura)

Segunda mitad de lo aprobado en el documento 13. La primera —contenido y redacción: anonimato y qué pasa después en la pantalla de inicio, ejemplo por supuesto, etiquetas en lenguaje común— cerró en el commit anterior.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `.bloque-opcional` / `.enc-opcional` / `.cuerpo-opcional` | Componente nuevo | Plegable de campos accesorios. Se usa en el paso 2 sobre referencias adicionales e identificación del establecimiento (DEC-44, M-03) |
| `mas_lugar` | Clave de estado nueva | Sólo abre y cierra el bloque. **No entra en `OBLIG`**: no es un dato de la denuncia y no aparece en el acuse ni en el documento generado |
| `.cuerpo-opcional .opc{display:none}` | Regla nueva | Dentro del bloque no se repite «opcional»: lo dice el encabezado una vez (DEC-46, M-07) |
| `estoyEnElLugar()` | Función nueva | La ubicación del dispositivo, con el encuadre de DEC-45. Propone el punto; no toca la dirección (M-04) |
| Red de seguridad en `valida()` | Guarda nueva | Si un campo obligatorio quedara dentro del bloque plegado, el resumen de errores enlazaría a algo que no está en la pantalla. La lista `ENVUELTOS_LUGAR` despliega el bloque antes de mostrar el error |

**Tres defectos propios corregidos durante el cierre, los tres en la cadena de construcción del artefacto.** Ninguno era visible en el archivo local; los tres habrían llegado a la versión en línea que se usa para validar con la Dirección General.

1. **`construir.py` retiraba el bloque de acciones por una expresión que ya no coincidía.** El marcado había ganado `flex-wrap:wrap` y la sustitución fallaba **en silencio**, dejando en el artefacto un botón que allí no funciona. Se acotó la expresión al botón que de verdad sobra —el que necesita servicio de geocodificación— y, sobre todo, **se hizo que el guion se detenga con error cuando una sustitución no encuentra su objetivo**. Una transformación que no encuentra qué transformar no puede seguir adelante como si nada.
2. **La nota del artefacto sustituía al contenedor `resBusqueda` en lugar de precederlo.** Como `estoyEnElLugar()` escribe ahí sus mensajes y empieza con `if(!cont) return;`, en el artefacto la opción **no habría hecho absolutamente nada, sin aviso alguno**. La nota ahora va antes y el contenedor se conserva.
3. **`quitaPunto()` del módulo de mapa vectorial se había desfasado del prototipo.** Al cargarse después, lo sobrescribe: en el artefacto no limpiaba `alcaldia_punto` —de modo que un aviso de alcaldía podía sobrevivir a quitar el punto— y sí limpiaba cinco claves que ya no existen. Se igualaron las listas. También se retiraron de ese módulo `geocodificaInverso()` y `buscaDireccion()`, ya sin llamador, y se añadió el encuadre del punto que el mapa vectorial no tenía.

**Verificación de cierre.** Treinta y seis comprobaciones automatizadas sobre el artefacto construido, todas en verde. Sintaxis correcta en las dos piezas. Cero funciones sin uso; el único selector declarado dos veces sigue siendo `textarea`, la excepción anotada. Comprobado: el bloque nace plegado y sus campos **no están en el árbol del documento**, de modo que no los recorre el teclado ni el lector de pantalla; abre y cierra; lo capturado dentro sobrevive al plegado; ningún campo plegado es hoy obligatorio, y forzando que uno lo fuera, `valida()` frena y despliega el bloque; sin permiso de ubicación se muestra un mensaje y no un vacío; con permiso, el punto queda donde el navegador lo indica, el mapa se acerca, **la alcaldía capturada no cambia** y la del punto sí se registra. Siete pantallas sin error propio en consola.

**Medición, contra la línea base del documento 13** (mismo método: alto del contenedor del formulario, teléfono de 390 × 760 px).

| Paso | Antes | Ahora | |
|---|---|---|---|
| 1 · Qué denuncias | 2 251 px | 2 251 px | sin cambio |
| 2 · Dónde ocurre | 3 609 px | **2 163 px** | −1 446 px · de 4.7 a 2.8 pantallas · de 513 a 282 palabras |
| 3 · Qué ocurre | 2 969 px | **2 013 px** | −956 px, por las preguntas filtro de permisos y gestiones |
| 4 · Pruebas | 838 px | 880 px | +42 px, por las etiquetas en lenguaje común |
| 5 · Tus datos | 1 993 px | 1 884 px | −109 px |
| 6 · Revisión | 2 273 px | 2 321 px | +48 px |
| **Total** | **13 933 px · 18.3 pantallas** | **11 512 px · 15.1 pantallas** | **−17 %** |

La palabra «opcional» pasa de veintiocho a dieciocho apariciones. La pantalla más larga es ahora **la revisión final, con 3.1** — que es justo lo que propone plegar M-10, pendiente junto con M-06.

**Corrección de la propia medición.** La primera cifra que se anotó en este cierre —23.8 pantallas— medía el alto de todo el documento, con encabezado de gobierno, pie y ventanas modales incluidos, mientras que la línea base del documento 13 mide sólo el contenedor del formulario. Comparadas así, las dos versiones decían que el formulario había crecido cuando en realidad se había acortado un 17 %. **Una medición sólo sirve si repite el método de aquella contra la que se compara**; se rehízo con el método original y son las cifras de arriba las que valen.

**Nota sobre el método.** Una de las treinta y seis comprobaciones falló en su primera ejecución por culpa de la prueba, no del código: forzaba la obligatoriedad de un campo marcando sólo la bandera del esquema vigente, cuando el panel estaba en el esquema de la propuesta de la Dirección General. Se corrigió la prueba para marcar ambas y no depender del esquema seleccionado. Es la segunda vez que el método de verificación resulta ser lo defectuoso; conviene anotarlo cada vez.

### 19 de septiembre de 2026 · reconstrucción del repositorio remoto

Al intentar sincronizar, GitHub Desktop devolvió **«Unable to merge unrelated histories»**. No era un fallo de la herramienta: al retirar de la historia el documento de trabajo de la Dirección General, `filter-branch` no editó los commits sino que **creó commits nuevos con raíz nueva**, de modo que la historia local (`b28e8b5`) y la publicada (`fef6652`) no compartían ningún ancestro.

**Antes de decidir nada se comprobó qué había de cada lado.** Los cuatro commits del remoto eran los cuatro primeros del local, con los mismos mensajes, en su versión previa a la limpieza; la única diferencia de contenido era el documento. El remoto no tenía nada propio. Se auditó además toda la historia local: 32 archivos, el documento en cero commits, y **ni la llave de CARTO ni los PDF de normativa ni `configuracion-local.js` en ninguno**.

Se descartó resolverlo con `--allow-unrelated-histories`, que habría injertado de vuelta la historia con el documento, deshaciendo la limpieza. Entre las dos vías reales —forzar el envío sobre el repositorio existente, o borrarlo y crearlo de nuevo— se eligió **la segunda**: el envío forzado deja los objetos sueltos accesibles por su identificador durante un tiempo indeterminado, mientras que borrar el repositorio los elimina con él.

**Verificación posterior al envío.** Punta remota y local coinciden en `ee48daf`; dieciséis commits arriba; ninguna diferencia de contenido; el documento aparece cero veces en la historia remota; la raíz remota es `b28e8b5`, la limpia.

**Lo que esto no arregla, y conviene no olvidar.** El documento **estuvo publicado**. Quien lo haya clonado o descargado en esos días lo conserva. La lección operativa es anterior a todo esto: **el `.gitignore` se escribe antes del primer commit, no después del primer push.** Hoy ya excluye ese documento, los PDF de normativa, el historial del prototipo y el archivo de configuración con la llave de CARTO.

**Nota de herramienta.** La primera escritura de estos dos archivos se hizo desde el entorno de trabajo y la herramienta reportó «éxito» habiendo dejado en disco una versión anterior. Se detectó al comprobar el contenido en disco, no al leer la respuesta de la herramienta. **Vale para cualquier escritura: lo que confirma que un archivo quedó bien es leerlo, no que la herramienta diga que sí.**

### 19 de septiembre de 2026 · bloque «el lugar sin domicilio y las tres rutas de identificación»

Dos asuntos que parecían de la misma clase y no lo eran: el primero es un **defecto**, el segundo una decisión de diseño.

#### El defecto

El formulario exigía calle, colonia y código postal. En un bosque, un área natural protegida, una barranca, un camino o un canal esos datos no existen. Comprobado antes de tocar nada, poniendo un punto dentro del Bosque de Tlalpan: **el sistema identificaba correctamente el área natural protegida, la alcaldía y que la denuncia correspondía a la Dirección General de la Comisión de Recursos Naturales y Desarrollo Rural —y acto seguido no dejaba continuar**, porque pedía un domicilio inexistente. El formulario servía bien a la mitad urbana de lo que la Secretaría atiende.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `tiene_direccion` | Pregunta nueva, obligatoria | Encamina el paso. Obligatoria porque, sin respuesta, el formulario elegía una rama en silencio (DEC-47) |
| `nombre_lugar` | Campo nuevo | Sustituye al domicilio donde no lo hay. **Se propone desde la capa oficial que contiene el punto**: si el punto cae en el Bosque de Tlalpan, el nombre aparece solo |
| `usaNombreDelPunto()` | Función nueva | Gemela de `usaAlcaldiaDelPunto()`. El sistema propone; corrige quien denuncia (DEC-41) |
| Orden del paso | Bifurcado | Con domicilio, la dirección primero y el punto después. Sin domicilio, el punto primero —es el único localizador— y la identificación del sitio después, porque el nombre se propone desde la capa |

#### La obligatoriedad, a donde pertenece

Las condiciones —qué campo se pide y cuándo— vivían sueltas en `valida()`. El documento 09 se genera de `OBLIG`, de modo que **afirmaba que el domicilio de notificación era obligatorio siempre**, cuando sólo se pide a quien rechaza la notificación electrónica. El documento con el que se sustenta la minimización ante la Unidad de Transparencia no puede decir algo distinto de lo que el formulario hace. Diecisiete campos declaran hoy su condición en `OBLIG`, con un texto legible que el documento 09 publica en una columna propia, y `valida()` quedó reducida a comprobar presencia (DEC-48).

#### Dos observaciones del propio usuario, ambas correctas

**«Color o características del sitio» y «Otras referencias» eran la misma pregunta hecha dos veces.** Dos cajas vacías donde bastaba una, y el efecto habitual: quien no sabe en cuál escribir, no escribe en ninguna. Peor aún, este mismo bloque estaba a punto de añadir una tercera —«cómo se llega»— para la ruta sin domicilio. Las tres son ahora una sola: **«Cómo se reconoce y cómo se llega al sitio»**, obligatoria sólo donde no hay domicilio, porque ahí es lo único que permite al personal de inspección llegar a una coordenada.

**La pregunta del establecimiento estaba en el paso equivocado, y el código lo estaba diciendo.** Existía `avisoHeredado()`, una función cuyo único trabajo era explicar en el paso 3 lo contestado en el paso 2: «En el paso anterior señalaste que...». **Cuando hace falta un puente así, la pregunta está mal colocada.** No es un detalle del lugar: es la primera pregunta sobre quién responde, y propone la respuesta a la siguiente. Movida al paso 3, el aviso puente se eliminó entero y con él la redundancia con «¿a quién denuncias?» que estaba anotada desde la revisión heurística (DEC-49).

#### Las tres rutas de identificación

Anónima, datos escritos y cuenta Llave CDMX. **La tercera no es un adorno de la segunda:** escribir el nombre a mano identifica para contacto pero no acredita a nadie, y la reserva de identidad frente a la persona denunciada sólo tiene sentido si hay identidad. La elección se pide **en el paso 5 y no en la primera pantalla**, por tres razones que constan en DEC-50; la tercera es de calendario: así el formulario puede salir sin la integración y esperarla, en vez de depender de ella. La cuenta se simula y **la pantalla dice que se simula**, porque P-15 sigue abierto.

#### Lo que se recuperó

El generador del documento 09 **no estaba en ninguna parte**: se había escrito en una sesión anterior y se perdió con ella, de modo que el documento sólo podía mantenerse a mano —justo lo que no debe pasar con un documento generado—. Se reescribió y quedó en `construccion/`, y se detiene con error si no encuentra la parte redactada a mano, en vez de publicar un documento mutilado. Las tres baterías de pruebas se reunieron en `construccion/pruebas/` con un solo corredor.

**Verificación de cierre.** **101 comprobaciones automatizadas, todas en verde**, incluidas las dos baterías anteriores, que se conservan: una prueba vieja en verde es lo que avisa cuando un cambio nuevo rompe algo viejo. Sintaxis correcta. Cero funciones sin uso, cero duplicadas, cero claves de estado escritas y nunca leídas, cero clases de estilo huérfanas; los cuatro `!important` están todos dentro de `prefers-reduced-motion`, que es su uso legítimo, y el único selector declarado dos veces sigue siendo `textarea`, la excepción anotada. Documento 09 regenerado: **50 campos, 20 datos personales, 17 con obligatoriedad condicionada, ninguno sin uso declarado**. Comprobado que la denuncia en el Bosque de Tlalpan ya puede presentarse, que sin domicilio no se piden calle ni colonia ni código postal y sí el nombre y el acceso, que con domicilio todo sigue igual que ayer, que las tres rutas de identificación piden lo suyo y sólo lo suyo, y que el resumen final distingue la identidad acreditada de la que no lo está.

**Nota sobre el método.** Dos de las comprobaciones antiguas fallaron al correrlas de nuevo. Ninguna era una regresión: una nombraba un campo que hoy está fundido en otro, y la otra forzaba la obligatoriedad de un campo que ahora tiene condición propia, de modo que medía la condición y no la red que pretendía probar. Se corrigieron las pruebas, no el código —y se anota, porque es la tercera vez en el proyecto que lo defectuoso resulta ser el método de verificación, y la única defensa contra eso es comprobar siempre qué falló antes de tocar nada.

### 19 de septiembre de 2026 · los datos accesorios del lugar, arriba del mapa y sin plegar

Cambio pedido por el usuario, con una razón que no se había visto al plegarlos: **el mapa partía en dos el bloque de dirección**. Calle, número, alcaldía, colonia y código postal arriba; el mapa y el panel de capas en medio; y luego, abajo, entre calles y cómo se reconoce el sitio —que son dirección también—. Puestos donde corresponden, el paso se lee de corrido: la dirección completa, y después el mapa que la confirma.

Sobre el plegado, **lo que cambió es el tamaño del bloque**. Cuando se plegó (DEC-44) tenía siete campos; hoy tiene tres, porque el propio usuario detectó que dos de ellos preguntaban lo mismo (DEC-47). A tres campos, esconderlos cuesta más de lo que ahorra: quien tiene el dato no encuentra dónde ponerlo.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Posición del bloque | Movido | De debajo del panel de capas a justo después del código postal, cerrando la dirección (DEC-51) |
| `.enc-opcional` | `button` → `h3` | Ya no despliega nada; es el encabezado de una sección |
| `mas_lugar` | Clave retirada | Sin plegado no hay estado de plegado que guardar |
| `ENVUELTOS_LUGAR` en `valida()` | Red retirada | Existía para desplegar el bloque antes de mostrar un error dentro. Sin nada plegado sería código muerto |

**Lo que se conserva de DEC-44** es lo que sigue valiendo: «opcional» se dice **una vez, en el encabezado**, y no campo por campo. La regla `.cuerpo-opcional .opc{display:none}` sigue en pie y el paso mantiene seis apariciones de la palabra en lugar de las nueve que tendría.

**Medición.** El paso 2 pasa de 2 163 a 2 864 px: de 2.8 a 3.8 pantallas de teléfono. **Cuesta una pantalla**, y conviene decirlo sin adornos. Sigue por debajo de los 3 609 px con que empezó el día anterior, y la contrapartida es que ya no hay tres campos escondidos tras un clic que la mayoría no daba.

**Verificación de cierre.** 94 comprobaciones en verde. Sintaxis correcta. Cero funciones sin uso, cero claves escritas y nunca leídas, cero clases de estilo huérfanas. Comprobado por medición del árbol que el bloque queda **después del código postal y antes del mapa**, que no queda ningún plegable, que los tres campos se ven de entrada, que lo capturado sobrevive a salir y volver al paso, y que dentro del bloque no se repite la palabra «opcional».

**Nota sobre las pruebas.** La batería que comprobaba el plegado se reescribió para comprobar lo contrario, y se renombró: se llamaba `01-plegado-y-ubicacion.py` y describía un comportamiento que ya no existe. **No se borró.** Su encabezado ahora cuenta las dos decisiones —por qué se plegó y por qué se dejó de plegar—, que es justo lo que alguien necesita saber dentro de seis meses antes de proponer plegarlo otra vez.

### 20 de septiembre de 2026 · la pantalla de inicio

Observación del usuario: «mucho texto y poco atractiva». Medida antes de tocar nada, le sobraba razón: **232 palabras repartidas en cuatro cajas de aviso visualmente idénticas**, donde nada distinguía lo importante de lo accesorio, y el botón de empezar a **1 268 px** —casi dos pantallas de teléfono de desplazamiento antes de poder hacer nada—.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Título y bajada de la tarjeta | **Eliminados** | Repetían casi literalmente el encabezado institucional que está justo arriba. Era la mitad de la sensación de exceso: lo mismo dicho dos veces seguidas |
| Tres datos de entrada | Bloque nuevo | Sin tu nombre · 10 minutos · Con folio. Es lo que alguien necesita saber antes de decidir si empieza |
| Botón de iniciar | Subido | De después de 232 palabras a inmediatamente después de los tres datos |
| «Qué pasa después» | Cuatro frases → cuatro pasos | Numerados, con título corto y una línea de detalle. Se lee de un vistazo en vez de leerse |
| «Ten a la mano» | Cuatro viñetas → tres etiquetas | «Dónde ocurre», «Qué ocurre y desde cuándo», «Fotos o videos, si tienes» |
| Cajas `.aviso` en la portada | De cuatro a cero | Lo que las justificaba era la advertencia, no la enumeración |

**Medición.** De **232 a 123 palabras**, de **1 162 a 880 px** de alto, y el botón de iniciar de **1 268 a 411 px**: visible sin desplazar tanto en teléfono como en escritorio.

**Un defecto propio, encontrado al mirar la captura y no al medir.** La primera versión ponía el título y el detalle de cada paso como dos celdas sueltas de la misma rejilla, de modo que el detalle caía en la columna de 28 píxeles del número y **se partía una palabra por renglón**. Ninguna comprobación automática lo habría visto: el texto estaba, era correcto y no había error en consola. **Hay una clase de defecto que sólo aparece mirando**, y por eso el cierre incluye siempre una captura. Se corrigió envolviendo cada paso en su propia celda, y la prueba nueva mide el ancho del texto para que no vuelva a pasar inadvertido.

**Verificación de cierre.** 112 comprobaciones en verde, incluidas dieciocho nuevas sobre la portada, en teléfono y en escritorio: tope de palabras, botón visible sin desplazar, cero cajas apiladas, que la tarjeta no repita el título ni la bajada del encabezado, que el texto de los pasos no se parta, y sin desbordamiento horizontal. Cero funciones sin uso y cero clases de estilo huérfanas.

### 20 de septiembre de 2026 · barra de pasos, paleta y datos del lugar

Tres cambios pedidos por el usuario en la misma sesión, todos de forma más que de fondo.

**El aviso de denuncia sin terminar (DEC-54).** Se pidió borrar la parte que nombraba el supuesto y decía que el borrador se guardó en el navegador. Se acortó, pero **se conservó una frase que no se había pedido conservar**: que la denuncia aún no se ha presentado. Sin ella alguien puede cerrar el navegador creyendo que ya denunció. De 36 a 22 palabras, y una prueba automatizada fija que esa frase no se pierda en una limpieza futura.

**La barra de pasos y la paleta (DEC-55).** La barra era un filete de avance con seis etiquetas debajo. Ahora es un círculo por paso: palomita verde en los recorridos, círculo oscuro relleno con el número en el actual, número gris en los pendientes, unidos por una línea que se pinta de verde conforme se avanza. **El estado no se confía al color** —la palomita y el número lo dicen igual—, de modo que sirve también a quien no distingue verde de gris. En pantalla estrecha se ocultan las seis etiquetas y queda el renglón que nombra el paso actual: los círculos caben, seis etiquetas no.

Sobre la paleta, la observación fue «está saturadísimo todo de guinda». Medido: **cincuenta reglas de estilo lo usaban**. El efecto de eso es que nada destaca, porque todo destaca. Quedan diecinueve.

| Uso | Color | Por qué |
|---|---|---|
| Barra de gobierno, encabezado, pie | **Guinda** | Identidad institucional. No se toca, por indicación expresa |
| Título de cada paso y botón de acción principal | **Guinda** | Uno por pantalla: eso es lo que la hace reconocible sin saturarla |
| Lo que se toca y lo que quedó elegido | **Azul `#1A56A8`** | Opciones, enlaces, tarjetas seleccionadas, zonas de carga. Es donde más se repetía |
| Avance | **Verde `#1B6B43`** | Ya estaba declarado como color de «hecho»; la barra de pasos lo usa |
| Estructura y jerarquía | **Neutros** | Subtítulos, encabezados de resumen, etiquetas: se resuelven con tipografía, no repitiendo el color de la institución |

El recordatorio de materia, que va fijo en todas las pantallas, pierde el fondo guinda y conserva un **filete dorado** —que es el uso para el que ese color está declarado en la paleta: «sólo filetes y rellenos, nunca texto»—.

**Los datos accesorios del lugar (DEC-56).** Se pidió eliminar el encabezado «Más datos del lugar — todo esto es opcional» y la línea que lo explicaba, dejando los campos como parte de la dirección. Hecho: los tres siguen a la colonia y el código postal sin caja que los envuelva. **Con eso, «opcional» vuelve a marcarse campo por campo, y es correcto**: entre campos visibles de un mismo bloque la palabra sí distingue —la calle se pide, las entre calles no—, que es exactamente el caso que DEC-46 reservaba para ella. Las tres clases de estilo del bloque se retiraron al quedar sin uso.

**Verificación de cierre.** 118 comprobaciones en verde. Sintaxis correcta. Cero funciones sin uso, cero claves de estado escritas y nunca leídas, cero clases de estilo huérfanas. Revisión visual en capturas a 900 y a 390 px: la barra de pasos se lee en ambas, las etiquetas se ocultan en la estrecha y queda el renglón del paso actual, y no hay desbordamiento.

**Nota sobre las pruebas.** Dos comprobaciones fallaron al correrlas de nuevo y ninguna era regresión. Una fijaba la existencia del bloque plegable, que acaba de disolverse; se reescribió para comprobar lo contrario. La otra miraba la marca de «opcional» **sin activar la obligatoriedad**, de modo que en modo de prueba veía todos los campos marcados y daba por defectuoso lo que era correcto. Es el mismo error de método de la vez anterior: la prueba medía una cosa creyendo medir otra.

### 20 de septiembre de 2026 · la portada, segunda pasada

El usuario revisó la portada rehecha y señaló dos cosas: falta un texto de presentación, y el aviso de denuncia sin terminar «casi tiene el mismo peso que iniciar».

**Las dos observaciones son correctas, y la primera corrige algo que yo hice.** Al recortar las 232 palabras se fue con ellas lo que presentaba el trámite. Quedaron tres tarjetas y un botón, sin una línea que dijera para qué sirve nada de eso: eficiente y abrupta. La lección es que **recortar no es lo mismo que jerarquizar**: lo que sobraba era la repetición y las cuatro cajas iguales, no la presentación.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Párrafo de presentación | Recuperado | Dos frases: qué puede hacer la Secretaría y qué necesita para hacerlo. No repite el encabezado, que dice qué es el sitio, no para qué sirve |
| Orden | Ajustado | Presentación → los tres datos → botón. La información antes de pedir la acción, que es lo que se pidió |
| Aviso de denuncia sin terminar | Caja → tira | Era una caja con relleno y un botón guinda, es decir, un segundo botón principal compitiendo con el primero. Ahora es una tira con filete dorado, botón secundario y un enlace para descartar |

**Medición.** 172 palabras —frente a las 232 de origen y las 123 de la versión anterior—, y el botón de iniciar a **573 px en teléfono y 472 en escritorio**: visible sin desplazar en ambos, que era la condición que no había que perder. El aviso de borrador ocupa el **19 %** del área del botón principal en escritorio.

**Un defecto de alineación.** El párrafo nacía centrado como bloque, con un ancho máximo menor que el de las tarjetas, de modo que su borde izquierdo no coincidía con el de nada. Se alineó a la izquierda de la tarjeta y la prueba lo mide: los dos bordes deben coincidir dentro de dos píxeles. En teléfono, además, a 20 px ocupaba siete renglones y empujaba el botón al filo de la pantalla; al tamaño de cuerpo ocupa cinco.

**Verificación de cierre.** 124 comprobaciones en verde. Cero funciones sin uso y cero clases de estilo huérfanas. Revisión visual en capturas de 1 300 y 390 px.

**Nota sobre las pruebas.** Una comprobación falló porque buscaba el aviso de borrador por su clase anterior, que acababa de cambiar. Es el tipo de fallo que conviene que ocurra: la prueba estaba atada a lo que el aviso *era*, no a lo que hace, y al cambiar avisó. Se actualizó el selector y se añadió una comprobación de lo que sí importa —que el botón de continuar no tenga relleno, para que no compita con el de empezar—.

### 20 de septiembre de 2026 · cuatro ajustes de forma pedidos en revisión

**«Qué pasa después», en horizontal (DEC-58).** Cuatro frases apiladas se leen como una lista; cuatro columnas unidas por una línea se leen como una secuencia. Usa la misma gramática visual que la barra de pasos —círculo numerado y línea—, de modo que el formulario dice «esto son pasos» de una sola manera. En pantalla estrecha van dos por renglón y sin línea. La nota de plazos por confirmar salió de la columna, donde no cabía, y va debajo.

**El aviso de borrador, fuera del formulario (DEC-59).** Se preguntó si podía ser una ventana nativa del navegador. **Se descartó, y conviene dejar escrito por qué**: `confirm()` bloquea la página hasta que se responde, así que no se puede mirar nada para decidir; aparece encabezada con «La página en … dice», que es el formato que la gente cierra por reflejo sin leer; no admite formato, de modo que no lleva identidad institucional; y algunos navegadores suprimen esos diálogos al cargar, en cuyo caso **el borrador quedaría irrecuperable y sin aviso**. Lo que sí resuelve la intención —sacarlo del formulario— es una franja de sistema entre el encabezado y la tarjeta, a todo lo ancho, sólo en la pantalla de inicio.

**El paso 2 no muestra nada hasta contestar (DEC-60).** La pregunta del domicilio decide la forma de todo lo demás. Mostrada junto con el resto se contesta de paso sin leerla, y la persona puede acabar en la ruta equivocada, que es el defecto que DEC-47 vino a corregir. Sola en pantalla se lee. Mientras no se contesta tampoco hay Continuar.

**Asterisco en lo obligatorio, en vez de rótulo en lo opcional (DEC-61).** La palabra llegó a aparecer veintiocho veces en el recorrido; cuando casi todo es opcional deja de significar algo y el formulario **parece más largo de lo que es**. Invertida la marca, lo que lleva señal es lo poco que se exige. El asterisco por sí solo no es accesible, así que lo acompaña la palabra «obligatorio» en texto visible sólo para lectores de pantalla, y la leyenda del panel lo explica. Medido en el paso 2: **de nueve apariciones de «opcional» a cero**, con cinco asteriscos.

**Texto corregido desde un comentario en el artefacto.** La ayuda de la pregunta del domicilio nombraba los sitios sin domicilio en lenguaje coloquial. Pasa a los términos que usa la Secretaría: área natural protegida, barranca, bosque urbano, terreno forestal o de cultivo, camino o canal.

**Verificación de cierre.** **132 comprobaciones en verde**, ocho de ellas nuevas. Sintaxis correcta. Cero funciones sin uso, cero claves escritas y nunca leídas, cero clases de estilo huérfanas. Documento 09 regenerado. Comprobado por medición: el paso 2 sin contestar muestra un solo campo y sólo el botón de Regresar, y al contestar muestra nueve campos y los dos botones; la franja de borrador **no está dentro del formulario**, va encima de la tarjeta y desaparece al entrar al cuestionario; los cuatro momentos van en una fila en pantalla ancha y en dos en la estrecha.

**Nota sobre las pruebas.** Cuatro comprobaciones fallaron al correrlas de nuevo y ninguna era regresión: dos miraban el aviso de borrador por la clase y el contenedor anteriores, una fijaba un ancho mínimo que dejó de tener sentido al pasar a columnas, y otra leía la marca de obligatoriedad por la palabra «opcional», que acababa de desaparecer. **Es el patrón de toda la sesión**: cuando una prueba se ata a cómo se ve algo y no a lo que garantiza, cambia el diseño y la prueba se rompe sin que haya nada roto. Las cuatro se reescribieron contra la garantía —que el aviso quede fuera del formulario, que el texto no caiga en la columna del número, que lo obligatorio lleve marca— y no contra la apariencia.

### 20 de septiembre de 2026 · limpieza de textos de ayuda

Revisión en pantalla, señalando uno por uno los textos que estorban. Todos eran de la misma clase: **explicar con palabras lo que el propio control enseña al usarlo**.

| Texto retirado | Dónde | Por qué sobraba |
|---|---|---|
| «Por ejemplo: Avenida Río Churubusco» | Calle | Nadie necesita un ejemplo de cómo es una calle |
| «Si el punto del mapa cae en otra, el formulario te lo advierte» | Alcaldía | Sigue siendo cierto —el aviso existe—, pero anunciarlo antes de que ocurra no ayuda: cuando ocurre, el aviso se explica solo |
| «No hace falta que suene formal» | Descripción | La caja vacía ya invita a escribir; decirlo no cambia lo que la persona escribe |
| «Por ejemplo: "De la chimenea de la fábrica…"» | Descripción | Ejemplo por supuesto, de M-05 |
| «Si es así, lo habitual es que el establecimiento sea el responsable, y el formulario lo propone» | Establecimiento | Describe lo que la persona va a ver ocurrir un segundo después |
| «Elige el que más se parezca» | Tipo de establecimiento | Es lo que cualquiera hace ante una lista |

**Dos cambios de fondo, no de recorte.**

El título de la descripción **daba por hecho que los hechos siguen ocurriendo**: «Describe lo que está ocurriendo». Una denuncia puede ser de ayer o de hace dos meses, y el campo de temporalidad que viene después contempla las tres cosas. Pasa a **«Cuenta qué pasó o qué está pasando»**.

Lo que de verdad orienta —qué se hace, quién lo hace, en qué horario, con qué frecuencia y qué efecto produce— estaba en una caja de aviso debajo del campo. **Pasa a ser el marcador dentro del propio campo**: se lee en el momento en que hace falta, desaparece al empezar a escribir y no ocupa espacio permanente. `campoArea()` ganó un parámetro para ello.

**Esto revierte M-05**, que añadió un ejemplo de descripción por cada supuesto. Se retiran la función y los dieciocho textos: dejarlos sin llamador sería exactamente el código zombi que la norma prohíbe. Quedan en el historial si se quisieran recuperar.

**Los subtítulos de sección vuelven al guinda.** En la reducción de saturación habían pasado a neutro, pero un h2 grande en guinda para el paso y un h3 menor en guinda para la sección son jerarquía de tipografía **y** color a la vez, no repetición. Fue una corrección pedida al verlo en pantalla, y es correcta.

**Corrección desde un comentario en el artefacto.** La ayuda de la pregunta del domicilio pasa a los términos con que la Secretaría nombra esos sitios: área natural protegida, barranca, bosque urbano, terreno forestal o de cultivo, camino o canal.

**Verificación de cierre.** 132 comprobaciones en verde. Sintaxis correcta, cero funciones sin uso, cero clases de estilo huérfanas. Comprobado por lectura del árbol que la calle y la alcaldía ya no llevan ayuda, que el número exterior dice «escribe S/N», y que el campo de descripción tiene el marcador dentro y ninguna ayuda ni ejemplo alrededor.

### 20 de septiembre de 2026 · jerarquía visual de los seis niveles

Petición: que se distingan bien el paso, el título de sección, la subsección, las preguntas y las respuestas. **Medido antes de tocar nada, había dos defectos, no una impresión:**

1. **El título del paso y el de sección eran idénticos**: 20 px, Cabin 600, guinda los dos. Lo único que los separaba era el círculo con el número.
2. **La respuesta se veía más grande que la pregunta**: el control a 16 px y su etiqueta a 14. La jerarquía al revés, en todos los campos del formulario.

| Nivel | Antes | Ahora |
|---|---|---|
| **Paso** | 20 px Cabin 600 guinda | **24 px Cabin 700 guinda**, con el número en círculo |
| **Sección** | 20 px Cabin 600 guinda | 20 px Cabin 600 guinda, **con filete dorado encima** |
| **Subsección** | 14 px | **13 px en mayúsculas espaciadas, gris, con filete inferior** |
| **Pregunta** | 14 px Roboto 500 | **16 px Roboto 600** |
| **Respuesta** | 16 px Roboto 400 | igual, dentro de un control con borde |
| **Ayuda** | 13 px gris | igual |

De paso, el encabezado «¿Desde cuándo ocurre?» dejó de ser un estilo escrito en línea que repetía a mano el tamaño del título de sección, y pasa a usar la clase.

**Lo que se comprueba es la regla, no la tabla.** La batería nueva mide los seis niveles y exige dos cosas: que cada nivel se separe del contiguo por **al menos dos rasgos** —tamaño, peso, familia, color, mayúsculas o el hecho de ir dentro de un control con borde— y que **ninguna respuesta se vea mayor que su pregunta**. Fijar la tabla de tamaños congelaría el diseño; fijar la regla deja rediseñar sin volver a caer en lo mismo. Pregunta y respuesta comparten tamaño, y se separan por peso y por el borde del control: dos rasgos, que es el mínimo exigido.

**Nombres de establecimiento (DEC-63).** «Como aparece en el anuncio o la fachada» **supone que el sitio tiene anuncio**, y muchos no lo tienen —una escuela, una bodega, un predio en obra—. Y «nombre comercial» excluye a lo que no es comercio. Pasa a «Nombre del establecimiento», con ejemplos que cubren los dos casos.

**Verificación de cierre.** **147 comprobaciones en verde**, quince de ellas nuevas. Sintaxis correcta, cero funciones sin uso, cero clases de estilo huérfanas. Documento 09 regenerado. Revisión visual en captura a 1 000 px.

### 20 de septiembre de 2026 · ubicación sin geolocalización, y confirmación del punto

Bloque largo de revisión en pantalla. Lo sustantivo son tres cosas.

**Se retira la detección de ubicación del dispositivo (DEC-67).** Revierte DEC-45, que se había implementado el día anterior. El formulario deja de pedir ese permiso al navegador y **no queda una sola mención a la API de geolocalización en el código**. El argumento es el que no se tuvo al añadirla: un permiso de ubicación en un formulario de denuncia es, para quien denuncia, justo la clase de petición que da motivo a desconfiar, y ahorrar un clic no lo compensa.

**Lo sustituye algo mejor (DEC-69):** pegar las coordenadas o el enlace de Google Maps. La persona pega lo que ya tiene —el pin que dejó en el mapa— y el punto se coloca. **El enlace se lee en el navegador, con una expresión regular sobre el texto**; el sistema no lo abre ni consulta nada fuera, y una prueba vigila que la operación no genere ninguna petición de red. Se reconocen las tres formas en que ese servicio escribe la coordenada en la dirección web: `@lat,lon`, `q=lat,lon` y `!3dlat!4dlon`. Los enlaces cortos no la llevan dentro, de modo que no hay nada que leer: **se pide el enlace completo en vez de resolverlo por fuera**, que es exactamente lo que se quiso evitar.

**El punto debe confirmarse (DEC-70).** El punto se arrastra, y un roce basta para moverlo unas calles; de esa coordenada dependen el área que atiende y el tipo de suelo que se invoca. Aparece una casilla bajo el resultado del cruce —debajo de lo que ese punto acaba de determinar— y **cualquier colocación o arrastre posterior la borra**. Ésa es la única parte que la hace útil: una confirmación que sobrevive al movimiento no confirma nada.

**Una regla que hubo que escribir dos veces, y esta vez a tiempo.** El mapa vectorial del artefacto sobrescribe `ponMarcador`, así que la limpieza de la confirmación tuvo que repetirse en `mapa_svg.js`. Es la segunda regla del LEEME de la carpeta de construcción, anotada el día anterior después de que un desfase parecido llegara al artefacto sin que nadie lo viera. Esta vez se aplicó **antes** de que fallara.

**Un defecto propio, encontrado al probar.** La casilla se colocó primero fuera del panel de capas, que es lo único que se vuelve a dibujar al mover el punto: aparecía sólo tras un render completo, de modo que quien pegaba unas coordenadas no la veía. Se movió dentro del panel, que además es su sitio natural.

| Otros cambios | |
|---|---|
| Tarjetas de la portada | Retiradas (DEC-65). **Con ellas se va de la primera pantalla el aviso de que se puede denunciar sin dar el nombre**, que era M-01: la opción sigue existiendo, pero ya no se anuncia antes de empezar |
| «Ten a la mano» | Tenía borde redondeado y fondo blanco, es decir, el aspecto de un control: pasa a lista con viñeta dorada |
| Pie de página | Las dos vías de presentación juntas, con el correo primero, y las dos áreas que atienden. **Nombrando a la dirección general y no a la coordinación**, conforme a DEC-30 |
| Botones de sí y no | 40 px con ratón, 48 con el dedo: la regla del blanco táctil se condiciona al tipo de puntero, que es lo que mide, y no al ancho de pantalla (DEC-68) |

**Verificación de cierre.** **166 comprobaciones en verde.** Sintaxis correcta en las dos piezas, cero funciones sin uso, cero claves escritas y nunca leídas, cero clases huérfanas. Documento 09 regenerado: 52 campos, 18 con obligatoriedad condicionada. Comprobado que sin punto no se pide confirmarlo, que al colocarlo aparece sin marcar, que sin confirmar el paso no avanza, y que **mover el punto borra la confirmación, destilda la casilla y vuelve a frenar el paso**.

### 20 de septiembre de 2026 · el peso de las tres acciones

«Regresar» tenía borde y pesaba lo mismo que los botones de sí y no, justo en la pantalla donde lo único que hay que hacer es leer una pregunta y contestarla. **Retroceder es navegación, no una respuesta**, y no debía parecerlo. Pasa a «‹ Regresar», sin borde ni relleno, en los siete lugares donde aparece.

| Acción | Cómo se ve |
|---|---|
| Avanzar | Relleno guinda. **Una por pantalla** |
| Responder | Borde y fondo neutro |
| Retroceder | Ni borde ni relleno: flecha y texto |

El blanco táctil de 44 px se conserva por relleno interior y no por caja visible, que es lo que la norma pide: superficie para el dedo, no un recuadro dibujado.

**Lo que se comprueba es la regla.** La batería de jerarquía gana cuatro comprobaciones: que retroceder no lleve borde ni relleno, que responder lleve borde y fondo neutro, que avanzar sea lo único con relleno de color, y que retroceder conserve los 44 px.

**Una prueba mal escrita, corregida.** La primera versión daba por «relleno» cualquier fondo no transparente, de modo que consideraba rellenos los botones de sí y no, que son blancos sobre blanco. Blanco sobre blanco no distingue nada: lo que la regla quiere decir es **relleno de color**, y así se escribió.

**Pregunta abierta que quedó registrada como P-18.** Si el sistema debe resolver los enlaces cortos de Google Maps para sacar la coordenada. No se puede hacer desde el navegador —la política de origen cruzado lo impide—, así que exige servidor; y aceptar que el servidor pida una dirección web escrita por el público es una vulnerabilidad conocida, admisible sólo con lista blanca estricta. La recomendación es hacerlo en la versión funcional, con esas condiciones, porque el beneficio recae en el caso más difícil: el sitio sin domicilio, donde el pin del mapa es lo único que la persona tiene.

**Verificación de cierre.** 171 comprobaciones en verde. Cero clases de estilo huérfanas.

### 20 de septiembre de 2026 · reseño del paso 2, a partir de la auditoría

Quien construye el formulario se declaró confundido sobre cómo debía funcionar el paso del lugar. **Esa confusión se tomó como el hallazgo y no como el punto de partida:** si quien conoce cada decisión no sabe explicar el paso, nadie que llegue de la calle podrá recorrerlo. Se auditó y el resultado está en el documento 14.

#### El defecto que la auditoría encontró

**La alcaldía existía dos veces**: la escrita y la que calcula el cruce espacial. El turnado usaba la del punto; el acuse mostraba la escrita; **el formulario no exigía que coincidieran**. Comprobado capturando una dirección en Coyoacán y el punto dentro del Bosque de Tlalpan: la denuncia se enviaba diciendo, en el mismo resumen, que ocurre en «Av. México 10, Del Carmen, C.P. 04100, Coyoacán» y que ocurre en «Área Natural Protegida local — Bosque de Tlalpan», turnada a la DGCORENADR. **Un expediente que nace contradiciéndose.**

Se resolvió de raíz y no administrando el conflicto: **la alcaldía deja de preguntarse y la determina el punto** (DEC-72), que es el mismo dato con el que se resuelve el turnado. Reconoce además algo cierto: los límites de alcaldía no se conocen con precisión, así que se pedía un dato que el sistema determina mejor.

#### Lo demás

| Cambio | Motivo |
|---|---|
| Dos bloques rotulados | «La dirección del lugar» —para que el personal llegue— y «El punto en el mapa» —decide qué área atiende—. Dicho una vez arriba y una vez en cada bloque (DEC-73) |
| Las tres vías, juntas | Buscar la dirección escrita, pegar coordenadas o enlace, o dar clic en el mapa: en una lista, con el mismo peso. Antes estaban repartidas y el subtítulo describía sólo una (DEC-74) |
| «Ubicar en el mapa» a secundario | Había dos acciones con relleno compitiendo por ser el siguiente paso |
| Sin «Quitar el punto» | El punto es obligatorio: su único destino era un error (DEC-74) |
| La confirmación, junto a los botones | Y diciendo qué se confirma: alcaldía y área identificada, al día con el punto (DEC-75) |

#### Código que quedó sin dueño y se retiró

`alcaldia_punto`, `usaAlcaldiaDelPunto()`, el aviso de discrepancia, `quitaPunto()` y el catálogo `ALCALDIAS` completo, que existía sólo para llenar el selector.

#### Dos defectos propios, los dos encontrados al probar

**La casilla quedó duplicada.** Se añadió la nueva encima de los botones sin retirar la que estaba dentro de la ficha del cruce: **dos elementos con el mismo identificador**. Se retiró la vieja y la que queda tiene contenedor propio, refrescado junto con la ficha, porque el punto cambia sin rehacer la pantalla —rehacerla reiniciaría el mapa y perdería el encuadre—.

**El guion de construcción se detuvo con error**, como se le pidió que hiciera: la vía que requiere geocodificación cambió de marcado y de texto. Se actualizó. **Es la primera vez que esa salvaguarda avisa en lugar de dejar pasar el fallo en silencio**, que era exactamente para lo que se puso.

**Verificación de cierre.** **177 comprobaciones en verde.** Sintaxis correcta, cero funciones sin uso, cero claves escritas y nunca leídas, cero clases huérfanas. Documento 09 regenerado. Comprobado que la alcaldía ya no se pregunta, que la determina el punto, y que **el resumen del paso 6 usa la misma alcaldía con la que se turna**, que es el defecto que abrió todo esto.

---

## Bloque: la portada, la estadística, el aviso de privacidad y el relleno

**20 de septiembre de 2026.** Cinco encargos que llegaron seguidos y que resultaron ser el mismo tema: qué dice el formulario de sí mismo, y a quién se lo dice.

### La portada ya no describe un trámite

La versión anterior abría diciendo lo que la Secretaría puede hacer. Era correcta y era fría, y sobre todo era **breve donde tenía que informar**: quien nunca ha denunciado llega con tres preguntas y la pantalla no contestaba ninguna.

La nueva abre con el derecho —*Denunciar el daño ambiental es tu derecho*— y las contesta en orden: **qué me reconoce la ley**, cuatro enunciados con palomita; **por qué importa**, un párrafo que dice lo que ninguna otra pantalla decía —que la Ciudad no tiene personal en cada calle y que buena parte del daño sólo se conoce porque alguien lo reportó—; y **qué pasa después**, que ya estaba. El tope de palabras sube de 180 a 340 y **sigue habiendo tope**, comprobado a 390 px: el botón de empezar tiene que verse sin desplazar (DEC-76).

Con los cuatro enunciados **vuelve a la primera pantalla la promesa de denunciar sin dar el nombre** (M-01), que se había perdido sin que nadie lo notara al retirar las tarjetas de datos (DEC-77).

### Dos preguntas para la estadística

Género y rango de edad, al final del paso 5 y fuera del bloque de contacto. Se piden **también en la ruta anónima**, que es donde se perdería la mitad del universo, porque un género y un rango de edad no identifican a nadie ni entran al expediente. En desplegable y no en botones, para que se lean como lo que son. Ambas admiten «Prefiero no decirlo», que no es cortesía: **la identidad de género es dato sensible** y sólo puede tratarse con consentimiento expreso (DEC-78, P-20).

### El aviso de privacidad salió de la ventana del navegador

La PAOT pone su aviso simplificado en la pantalla, antes de enviar. Aquí estaba detrás de un enlace que abría una alerta con un texto provisional. Ahora es un bloque de seis rótulos —quién trata tus datos, para qué, con qué fundamento, cuánto se conservan, a quién se transfieren, cómo ejerces tus derechos—, colocado inmediatamente antes de la casilla con la que se consiente.

**Cuatro de los seis están incompletos y así se ven.** El nombre del sistema de datos personales, el ciclo de vida, el catálogo de transferencias y los datos de la Unidad de Transparencia quedan como huecos a la vista, con el mismo tratamiento que el resto de los pendientes. Ninguno se rellenó con una aproximación: estas pantallas van a nombre de la Secretaría (DEC-79, P-19).

### El relleno de teclado

Se probó el formulario de la PAOT llenando todos los campos con letras al azar: **se envió**. El formulario mide ahora tres señales del relato —cuántas palabras tiene, qué proporción de vocales y si hay caracteres repetidos— y no deja avanzar cuando ninguna se cumple, con un mensaje que dice cuál es el problema en lugar de «este dato es necesario».

El criterio de diseño fue **no castigar a quien escribe mal**: un relato con faltas de ortografía, sin acentos y sin puntuación pasa, y así está comprobado en la batería 06. Lo que no pasa es una cadena sin vocales o una tecla repetida.

**Y se dejó escrito lo que esto no resuelve.** Una validación en el navegador ayuda a quien escribe de buena fe; a quien quiere hacer daño no lo detiene, porque el navegador es suyo y puede saltárselo. Las defensas que sirven —prueba de humanidad, límite por origen, verificación del correo, detección de duplicados, umbral de ráfaga y puntaje de completitud— viven en el servidor y son decisiones, no código. El documento 15 las desarrolla con su costo y su efecto, y P-21 las pone a decisión (DEC-80).

### El acuse toma dos cosas del de la PAOT

Que el correo puede caer en la carpeta de no deseados, que es un aviso práctico. Y **la ratificación**: ante la Procuraduría, la denuncia electrónica debe ratificarse en tres días hábiles o se tiene por no presentada. Quien ha denunciado antes lo espera, y su ausencia se lee como omisión. El acuse lo dice, lo contrasta con esta vía —que no lo exige— y ofrece la remisión a la Procuraduría para quien quiera la denuncia formal con respuesta obligada (DEC-81).

**Verificación de cierre.** **208 comprobaciones en verde** en seis baterías, incluida la nueva 06 sobre estadística, aviso y relleno. Documento 09 regenerado: 54 campos, 22 datos personales, 19 condicionados, cero sin uso declarado.

### Añadido: el enlace corto de Google Maps

**20 de septiembre de 2026.** El enlace que la aplicación de mapas comparte —`maps.app.goo.gl/…`— **no lleva la coordenada dentro**. Es un identificador que alguien tiene que canjear, y el navegador no puede hacerlo: la política de origen cruzado se lo impide. No es una limitación del prototipo.

La salida no fue resolverlo, fue **dejar de necesitarlo**. El código plus —el que Google Maps muestra en la ficha de cualquier lugar, `WQGR+9V`— sí lleva la coordenada dentro: es la coordenada escrita en veinte caracteres, y se decodifica con aritmética, sin red y sin depender de ningún servicio. En el teléfono se copia con un toque, que es justo donde el enlace corto deja a la persona atorada.

Se implementó el decodificador completo y la recuperación del código corto respecto de la Ciudad. **Comprobado contra los ejemplos publicados de la especificación** —`8FVC2222+22` y `796RWF8Q+WF`— y en los cuatro rumbos de la Ciudad, incluido el sureste de Milpa Alta, que cae en otro bloque de un grado que el centro y es donde una recuperación ingenua se equivoca por un grado entero.

Y quien pegue un enlace corto ya no recibe un reproche: recibe el propio enlace para abrirlo en otra pestaña y la instrucción de qué copiar de vuelta, en dos pasos.

**P-18 —que el servidor resuelva el enlace corto— sigue abierto, pero bajó de prioridad**: ya no es la diferencia entre poder denunciar y no poder, sino entre dos toques y uno.

**Verificación.** **232 comprobaciones en verde** en siete baterías. La batería 01 tenía una comprobación que buscaba la palabra «cortos» en el aviso; se verificó que no era regresión —el aviso ahora dice más, no menos— y se actualizó para fijar lo que no puede perderse: que el enlace no trae la coordenada y qué hay que copiar en su lugar (DEC-82).

### Corrección el mismo día: el código plus no era la respuesta

La observación fue exacta: **nadie sabe qué es un código plus**. Quien no sabe sacar una coordenada tampoco va a ir a buscar un código de ocho caracteres en la ficha de un lugar. Lo que la gente sí sabe hacer es **compartir la ubicación desde Google Maps**, y ese gesto produce justamente el enlace que el navegador no puede leer.

De modo que el código plus quedó donde le corresponde —como alternativa que funciona, no como instrucción— y el campo se reordenó en torno al gesto real: *«Pegar la ubicación de Google Maps o las coordenadas»*. El aviso dejó de explicar una imposibilidad y ahora dice **quién lo va a resolver y cuándo**, con su marca de pendiente. Se añadió un «Ver cómo funcionará» que coloca un punto de demostración **sólo a petición y advirtiéndolo con todas sus letras**, igual que la cuenta simulada de Llave CDMX: sin esa advertencia, alguien probaría el prototipo con un enlace suyo y daría por buena una coordenada inventada.

**Y P-18 cambió de naturaleza.** Deja de ser una mejora opcional y pasa a ser **requisito de la versión funcional**: no es la diferencia entre dos toques y uno, es la diferencia entre que la persona marque el sitio o abandone, y pesa más justo donde el formulario es más necesario —el lugar sin domicilio—. Para que no quede como un problema abierto, el pendiente lleva ahora la especificación completa del servicio: lista blanca de tres dominios, petición que no sigue la redirección, lectura sólo del encabezado, tiempo de espera de tres segundos y salida limitada a la coordenada. Son las condiciones que evitan la falsificación de petición del lado del servidor.

Tiene además un efecto favorable que conviene decir en voz alta: resolviéndolo en el servidor, **el navegador de la persona nunca habla con Google**, de modo que Google no sabe que alguien está presentando una denuncia (DEC-83).

**Verificación.** **237 comprobaciones en verde** en siete baterías. Dos comprobaciones de la batería 01 y 07 buscaban el texto anterior del aviso; se verificó que no eran regresiones y se actualizaron para fijar lo que no puede perderse: que el enlace no trae la coordenada, que se dice quién lo resolverá, y que la demostración se advierte.

---

## Bloque: el Manual Administrativo entra como fuente

**20 de septiembre de 2026.** El Manual Administrativo de la Secretaría se incorporó a `insumos/normativa`. Resuelve tres cosas que estaban abiertas desde el principio, y corrige una que teníamos mal.

### Lo que teníamos mal

La unidad de la DGCORENADR **no se llama** «Coordinación de Inspección y Vigilancia Ambiental». Se llama **Coordinación de Inspección Ambiental en Suelo de Conservación y Áreas Naturales Protegidas**. Y la de la DGIVA es **Coordinación de Inspección y Vigilancia Ambiental en Suelo Urbano**, con el complemento que la distingue. Ambos nombres estaban mal en el turnado y en el pie de página; quedaron corregidos.

### El reparto de competencias deja de ser interpretación

Las dos atribuciones están redactadas en paralelo y la única diferencia es el tipo de suelo: la DGIVA recibe las denuncias «relacionadas con suelo urbano y áreas de valor ambiental» (fracción XXX) y la DGCORENADR las de «suelo de conservación y áreas naturales protegidas» (fracción XXXVIII). **Es exactamente la regla que el formulario aplica al cruzar el punto con las capas.** Hasta hoy se sostenía en la lectura de la Ley; ahora la sostiene también el Manual.

### Los plazos dejan de estar por confirmar

| | Suelo urbano (DGIVA) | Suelo de conservación (DGCORENADR) |
|---|---|---|
| Recibir y turnar | 3 días hábiles | 3 días hábiles |
| Analizar el caso | 10 días hábiles | 10 días hábiles |
| **Procedimiento completo** | **93 días hábiles** | **90 días hábiles** |

Los tres avisos de «plazo por confirmar» —portada, revisión y acuse— se sustituyeron por estas cifras, con la advertencia del propio Manual: son días hábiles y pueden variar si otra dependencia tarda en responder o si la persona denunciada interpone un medio de defensa.

### Dos hallazgos que conviene que la Secretaría vea

**La DGIVA tiene una Jefatura de Unidad Departamental de Seguimiento a Denuncias** cuya función expresa es atender a las personas denunciantes que preguntan por el avance y elaborarles informes. Es la unidad que faltaba nombrar en el acuse, y ya aparece ahí.

**La DGSANPAVA no recibe denuncias.** El Manual no le asigna ninguna función de recepción, trámite o seguimiento. Pero el artículo 190, fracción XXII, del Reglamento Interior **sí le atribuye operar el sistema de inspección y vigilancia en Áreas Naturales Protegidas y Áreas de Valor Ambiental**. Es una incongruencia entre el Reglamento y el Manual, no del formulario. Hasta que se aclare, el formulario no la nombra como área que atiende, y así queda registrado en P-10.

**Verificación.** 237 comprobaciones en verde. La portada creció diez palabras al sustituir el aviso por las cifras, de modo que el tope subió de 340 a 350 —es dato, no relleno— y sigue comprobándose que el botón de empezar se ve sin desplazar a 390 px (DEC-84).

### Añadido: por qué no se podían corregir todos los campos

La pregunta tenía respuesta, y era mala: **no había regla**. La pantalla de revisión resume veinticuatro renglones y sólo siete llevaban «Editar», uno por paso, colocado en el primer renglón de cada grupo. Como los grupos no se ven, lo que quedaba era un patrón arbitrario, y lo que una persona lee ahí es que los demás datos no se pueden cambiar. Quien detecta un error en un renglón sin botón hace una de dos cosas: envía algo que sabe incorrecto, o abandona.

Ahora cada renglón lleva su botón. Y corregir **aterriza en el campo**, con el foco puesto en el control: el paso 3 es largo, y llevar a la persona al principio del paso la obliga a buscar lo que ya sabía que estaba mal. Como `irA()` rehace la pantalla, el enfoque se aplica después de reconstruirla.

Los dos únicos renglones sin botón son los que **calcula el cruce del punto con las capas** —tipo de suelo y área que atiende—. No pueden editarse porque no se capturan, y en vez de quedarse callados lo dicen: «Lo determina el punto del mapa». Quien quiera cambiarlos tiene que mover el punto, que es la verdad del sistema.

La comprobación que fija esto no cuenta botones: exige que **ningún renglón se quede sin decir cómo se corrige**, de modo que un campo nuevo que se olvide de declararlo hace fallar la batería (DEC-85).

**Verificación.** 251 comprobaciones en verde en ocho baterías.

---

## Bloque: defensas del envío, categorías normalizadas y dos pendientes respondidos

**20 de septiembre de 2026.**

### Los dos primeros controles contra el envío masivo

**Prueba de humanidad**, pegada al botón de enviar y exigida siempre —también en la ruta anónima, que es la que no tiene ninguna otra barrera, y también con la validación de campos apagada, porque lo que protege no es la calidad del dato sino el canal—. Y **límite por origen y ventana de tiempo**, con su pantalla.

En el prototipo existe **el lugar y el texto**, que es justamente lo que el servidor no puede inventar; la comprobación y el conteo se construyen del otro lado. Dos reglas de diseño quedaron fijadas: **el límite no rechaza, endurece** —el primer umbral sube el costo, sólo el último corta— y **si el servicio de verificación no responde, el envío no se bloquea**: se acepta la denuncia y se marca para revisión, porque perder una denuncia real es peor que recibir una falsa.

Se descartó el acertijo visual: excluye a personas con baja visión y es el que más denuncias legítimas pierde. Las tres familias de prueba de humanidad, con su comparación y la recomendación, están en el documento 15 (DEC-86).

### Las categorías de las capas, normalizadas en el dato

El origen traía la misma categoría escrita de dos formas —«Zona Ecologica y Cultural» y «Zona Ecológica y Cultural»—: **catorce categorías distintas que en realidad son diez**. Agrupar por ese texto cuenta dos veces lo mismo.

La pantalla lo tapaba con una tabla de equivalencias al vuelo, que arregla lo que se ve y no lo que se agrupa, y obliga a mantener dos catálogos. Ahora la normalización ocurre **al ingresar la capa**, con un guion propio: `categoria` es el nombre correcto, `categoria_clave` la clave estable con la que se agrupa, y **`categoria_origen` queda intacta** como rastro de auditoría frente al decreto. La tabla de equivalencias y su función se retiraron.

Las alcaldías estaban peor y se normalizaron igual: sin acentos, con formas cortas, con listas en distinto orden —«Tláhuac, Iztapalapa» frente a «Iztapalapa, Tláhuac», que son el mismo conjunto— y con una errata, «Cujimalpa». Ahora cada rasgo trae los nombres correctos ordenados y sus claves de INEGI.

**El guion se detiene ante un valor que no esté catalogado.** Es lo que hace que una errata nueva se vea, en lugar de colarse como categoría propia (DEC-87).

### El Histórico Coyoacán (P-03)

**No está en el convenio de coadministración**, de modo que la totalidad del polígono es competencia federal. El formulario ya se comportaba así: se verificó colocando un punto dentro y deriva a la PROFEPA. No hubo cambio de código, hubo confirmación de la regla.

**El polígono sí existe**, viene de la CONANP y se enlazó por alias. Dos reservas anotadas: veintitrés vértices —trazo grueso, suficiente para decidir competencia e insuficiente para un plano— y superficie decretada en cero, que el origen no trajo.

### Los plazos (P-07)

Respondido en parte con el Manual. Queda abierto lo que el Manual no dice: **en cuántos días se responde a quien pregunta por su folio**, que es lo que el acuse promete. El plazo del procedimiento está escrito; el de informar a la persona denunciante, no.

**Verificación.** **279 comprobaciones en verde** en diez baterías, con dos nuevas: las defensas del envío y la normalización de las categorías.

### Decidido: el enlace de Google Maps lo resuelve el servidor (P-18, opción B)

Queda decidido. El servidor sigue la redirección del enlace corto y devuelve **sólo la coordenada**. Para la persona es un paso menos justo en el caso más difícil —el sitio sin domicilio, donde el punto es lo único que tiene—.

Y tiene un efecto que conviene decir en voz alta, porque no es evidente: **el navegador de quien denuncia nunca habla con Google**. Quien consulta es el servidor, de modo que Google no obtiene su dirección de red ni sabe que alguien está presentando una denuncia ambiental. Resolverlo del lado del servidor no sólo es más cómodo: es más privado que la alternativa de mandar a la persona a abrir el enlace.

Se construye con las condiciones ya escritas: lista blanca de tres dominios, petición que **no sigue** la redirección, lectura únicamente del encabezado, tres segundos de espera y salida limitada a la coordenada. Son las que evitan la falsificación de petición del lado del servidor.

El prototipo no cambia de comportamiento —no hay servidor— pero sus textos dejan de decir «pendiente» y dicen «por construir», y ahora explican también el efecto sobre la privacidad (DEC-88).

---

## Bloque: quién atiende dentro de un parque federal, y auditoría de los quince documentos

**20 de septiembre de 2026.**

### El convenio, leído: una duda que no decide el prototipo (DEC-89, P-22)

El prototipo turnaba a la DGCORENADR las Áreas Naturales Protegidas federales coadministradas, **como si el convenio le diera a la Secretaría facultades de inspección**. Leído el Convenio Marco de Coordinación CONANP-CDMX —firmado el 10 de marzo de 2025 y vigente hasta el 30 de septiembre de 2030—, resulta que no se las da, y lo dice con todas sus letras: su cláusula SEGUNDA define la administración *«sin perjuicio de las facultades que en materia de inspección y vigilancia otorga el Título Sexto de la Ley General del Equilibrio Ecológico y la Protección al Ambiente»*, cuyo artículo 161 las atribuye a la autoridad federal.

**Leído así, el convenio reparte administración y manejo, no inspección.** De modo que el formulario pasa a turnar las nueve Áreas Naturales Protegidas federales a la PROFEPA: con convenio, la Secretaría coadyuva en la administración, recibe la denuncia, la remite y queda enterada; sin convenio, ni siquiera participa. En los dos casos **recibe y remite**, no devuelve a la persona: el artículo 189 de esa misma ley admite que la denuncia federal se presente ante otras autoridades.

**Y aquí hubo que frenar.** La lectura es defendible —una inspección ordenada donde la Secretaría no puede ordenarla es un acto viciado— pero **interpretar un convenio frente al Reglamento Interior y al Manual le toca a las áreas y a la unidad jurídica, no al prototipo**. Se cambió una regla de competencia leyendo una cláusula, y eso es precisamente lo que el proyecto no debe hacer solo.

De modo que **DEC-89 queda como decisión provisional** y la pregunta se abre en **P-22**, con las tres opciones, lo que el convenio dice, lo que no resuelve y a quién corresponde —incluida la Dirección Regional Centro y Eje Neovolcánico de la CONANP, que es la responsable designada en su cláusula SÉPTIMA—. Mientras tanto el formulario asume la competencia federal, que es la lectura que no compromete nada si resulta la correcta, **y lo advierte en pantalla con su marca de pendiente**. Si las áreas resuelven lo contrario, el cambio es de una línea.

Lo que **sí queda firme**, porque no depende de interpretación: las ocho áreas que enumera la cláusula PRIMERA y los tres datos del catálogo que el convenio corrigió. La batería 11 sujeta el comportamiento vigente —ningún punto dentro de un parque federal se turna a la Secretaría— en los nueve polígonos, buscando un punto interior de cada uno; si P-22 se resuelve en otro sentido, la batería cambia con la regla.

**El convenio corrigió además tres datos del catálogo**: la fecha de decreto de Cumbres del Ajusco y las superficies de Cerro de la Estrella y de Insurgente Miguel Hidalgo y Costilla, que el prototipo traía mal.

### Un defecto del generador que ocultaba un campo

El lector del catálogo `OBLIG` exigía coma final en cada entrada. La última no la lleva, de modo que **el documento 09 perdía justo ese campo —el de la protesta de decir verdad y el aviso de privacidad— sin avisar**, y todas las cifras salían una unidad cortas: decía 55 campos donde hay 56. Es el documento con el que la Unidad de Transparencia redacta el aviso, y el único campo que faltaba era el del consentimiento.

Se corrigió la expresión y, sobre todo, **se le puso una salvaguarda**: el guion cuenta cuántas entradas declara el catálogo y cuántas reconoció, y se detiene si no coinciden. La salvaguarda avisó en la primera corrida, que es para lo que se puso.

### Auditoría de los quince documentos

Se revisó la documentación completa contra el prototipo. El resultado, ordenado por gravedad:

**Primero.** El documento de reglas de negocio afirmaba, sin matiz, que las Áreas Naturales Protegidas federales coadministradas se atienden «en el ámbito local». Es la regla que gobierna el turnado, en el documento que la Dirección General lee para validar. Se corrigió en RN-04 y RN-05, y en los documentos 01 y 10, **marcando el criterio como provisional y remitiendo a P-22**: la afirmación contraria tampoco debe escribirse como cosa juzgada.

**Segundo.** La recomendación de P-04 —aún abierto— descansaba en la premisa de que la Secretaría «ya ejerce atribuciones» en esas áreas. DEC-89 la desmiente, de modo que la recomendación se invirtió: precedencia federal, con vista al área local.

**Tercero.** Varios documentos seguían llamando «Coordinación de Inspección y Vigilancia» a la unidad de la DGCORENADR y presentaban su atribución como sin verificar. Es lo que más rápido llega a un oficio con firma.

También se corrigieron los conteos de campos, escenarios y peso del documento 12; el estado de M-04, M-05 y M-07 en el documento 13, que figuraban como implementadas cuando dos se revirtieron y una fue superada; y se añadió al documento 03 el apartado del convenio con su cláusula SEGUNDA.

**Las tres auditorías fechadas —06, 07 y 14— no se actualizaron.** Se les antepuso una nota de vigencia: son fotografía de una fecha y reescribirlas destruiría el registro de que el hallazgo existió. La nota dice además cuándo se tiene por cerrado un hallazgo: cuando una decisión lo declara cerrado **y** una comprobación automática lo sujeta.

**Verificación.** **299 comprobaciones en verde en once baterías**, con una nueva: el turnado de las Áreas Naturales Protegidas federales. Documento 09 regenerado con 56 campos y 22 datos personales.

### Los colores: de siete familias a cinco

La pregunta fue cuántos colores hay. La respuesta era peor de lo que parecía: **treinta y dos valores en siete familias, once escritos sueltos fuera de la paleta** —lo que explicaba que nadie supiera cuántos había—.

Pero la cantidad no era el problema. El problema era el reparto:

- **El ámbar hacía dos trabajos**: advertir a la persona que denuncia y marcar un pendiente de la Secretaría. Dos cosas que no se parecen en nada, con dos amarillos distintos que sí se parecían. Ahora el aviso al ciudadano va en **neutro con filete** —un aviso es algo que hay que leer, no una alarma— y el ámbar queda para una sola cosa.
- **El verde estaba en tres lugares**: la barra de pasos, los avisos de confirmación y el acuse. Sale de la barra, que es donde más pesaba porque aparece en todas las pantallas, y donde además no aportaba nada: que un paso esté hecho lo dicen la palomita y el número. Queda reservado a la pantalla que dice que la denuncia se recibió.
- **El morado existía para una sola pantalla.** La ficha del cruce usaba cuatro colores —guinda, verde, morado y rojo— para decir qué área atiende, que es justo lo que la ficha ya dice con letras. Pasa a un solo panel neutro; el rojo se queda donde el punto cae fuera de la Ciudad, que es lo único que impide continuar.
- **La prueba de humanidad marcada pasa a azul**, que es el color de lo elegido en todo el formulario. Estaba en verde por inercia.

Quedan **cinco familias con un trabajo cada una** —rojo: error; ámbar: pendiente; verde: recibida; azul: tocable y elegido; neutro: todo lo demás— más la identidad institucional donde ya se había decidido que importa: encabezado, pie y acción principal. La paleta declara ahora, en un comentario, qué hace cada una.

**La batería 12 no comprueba el gusto, comprueba el reparto**: que ningún color viva fuera de la paleta, que el verde no aparezca en ninguno de los siete pasos y sí en el acuse, que el ámbar sólo lo use la marca de pendiente, y que el paso hecho se distinga sin color (DEC-95).

**Verificación.** 317 comprobaciones en verde en doce baterías.

### El panel de validación: de seis grupos a tres interruptores

El panel había dejado de ser una herramienta y se había vuelto un archivo. Guardaba dos decisiones ya tomadas y las presentaba como si siguieran abiertas.

La **variante C —identificación obligatoria, sin anonimato—** contradecía a DEC-03, que admitió la denuncia anónima desde el primer día. No era un adorno: quien abría el panel podía apagar la ruta anónima sin saber que estaba revirtiendo una decisión. Se retira, y una comprobación cuida que las tres rutas se ofrezcan siempre, sin configuración capaz de cambiarlas.

El **conmutador entre «esquema DGIVA» y «formato vigente»** es de cuando el formulario se presentaba a una sola Dirección General y había que comparar dos propuestas de obligatoriedad. El formulario es de la Secretaría y tiene una sola lista de campos obligatorios. Con el conmutador se va `cfg.esquema`, y la bandera `dgiva` del catálogo pasa a llamarse **`oblig`**: el nombre viejo decía de quién era la propuesta, no qué gobierna.

**`vigente` se conserva, pero cambia de naturaleza**: deja de ser una bandera de comportamiento y queda como dato documental. Sigue registrando, campo por campo, qué pedía la Ficha de Denuncia de 2016, que es la única manera de responder con precisión qué dato se dejó de exigir y cuál se agregó. Una comprobación verifica que forzar la bandera vieja no cambie absolutamente nada de lo que el formulario exige.

Con eso, el panel pasa de seis grupos y siete controles a una nota, tres interruptores, los escenarios y tres enlaces. La nota que lo explica va ahora **al principio** —antes cerraba el panel, donde no la leía nadie— y está escrita a nombre de la Secretaría.

### Dos defectos que aparecieron al hacerlo

**El documento 10 decía estar generado y no lo estaba.** Sus tablas se mantenían a mano: por eso seguía documentando la variante C y los dos esquemas, y prometía competencia local en las Áreas Naturales Protegidas federales después de que el criterio cambió a PROFEPA. Es el mismo defecto que ya había mordido al documento 09, y es peor que la desactualización simple: **un documento que afirma estar generado miente con más autoridad que uno que no lo afirma.** Se cierra igual, con `generar_doc10.py`, que lee las estructuras del prototipo y conserva la parte redactada a mano, deteniéndose si no la encuentra (DEC-98).

**La variable `--error-txt` se definía a sí misma.** Quedó como `--error-txt: var(--error-txt)` en el trabajo de color (DEC-95): una definición circular que el navegador descarta en silencio, de modo que el resumen de errores, la caja de confirmación y el aviso de bloqueo se pintaban con el color heredado y no con el rojo oscuro previsto. No rompía nada visible a simple vista, que es por lo que sobrevivió a la batería de color: esa batería comprueba **dónde** se usa cada familia, no que cada valor esté bien escrito. Corregido a `#8C1D18`, 9.1:1 sobre blanco.

**Verificación.** **343 comprobaciones en verde en trece baterías**, con una nueva sobre el propio panel: que no reaparezcan las variantes retiradas, que una sola bandera gobierne la obligatoriedad, que el dato de 2016 no mande, y que los doce escenarios carguen sin romperse. Documentos 09 y 10 regenerados.

### La auditoría general del 20 de septiembre

Se auditó el proyecto entero con tres revisiones independientes y simultáneas —documental, de código y jurídica—, cada una obligada a verificar antes de afirmar. El resultado está en el **documento 16**, que se escribe una vez y no se actualiza. Aquí queda lo que importa para el método.

**Las 343 comprobaciones estaban en verde y ninguna detectó ninguno de los ocho defectos graves.** No fallaron por pocas ni por flojas: fallaron por una razón que conviene nombrar porque volverá a presentarse. **Se comprobaba el estado y no la pantalla.** La batería del turnado federal verificaba que `dg_nombre` dijera PROFEPA —y lo decía— y que el aviso del criterio provisional apareciera —y aparecía—. Nunca leyó el resto del panel, donde un recuadro verde, residuo de DEC-07, afirmaba que «la denuncia se atiende en el ámbito local». Era lo último que leía la persona, y estaba en el color de lo confirmado.

La misma familia explica el resto: el botón de descartar el borrador **existía**, y nadie comprobó que hiciera algo —anclaba la confirmación en un contenedor del paso 6 y se pulsaba desde la portada—; el renglón «Punto en el mapa» **se listaba**, y nadie comprobó que llevara a alguna parte; el límite de archivos **estaba escrito en la pantalla**, y nadie comprobó que se aplicara. Entraban archivos de 300 MB y los sobrantes se descartaban en silencio.

De ahí la **batería 14**, que mira lo que la persona ve y lo que la persona pulsa: recorre cada parque federal leyendo el panel entero, pulsa los veinte botones «Editar» y verifica dónde aterriza cada uno, pasa archivos inadmisibles y exige que se rechacen **y se diga**, comprueba que ningún campo del catálogo sea un fantasma —eso cazó a `responsables`, declarado en el documento 09 y sin pantalla donde llenarse— y barre las reglas de estilo buscando selectores que el documento ya no usa, que es el mismo barrido que habría cazado la variable `--error-txt`.

**Queda una regla:** una comprobación que sólo lee el estado no ha comprobado el formulario.

### Las tres citas penales

El artículo 344 BIS se citaba en tala, terráceos y cascajo. El documento 08 lo registraba como «pendiente de verificar el texto vigente» mientras el documento 12 afirmaba, con la misma fecha, que ninguna cita estaba sin verificar. Las dos cosas no podían ser ciertas.

Se verificó contra el Código Penal para el Distrito Federal con las reformas del 24 de diciembre de 2025, que estaba en la carpeta desde el 20 de septiembre. **Dos de las tres estaban mal:** la tala es el 345 BIS —«al que de forma ilegal o con dolo derribe, tale u ocasione la muerte de uno o más árboles»— y el cascajo es el 344 —residuos de la industria de la construcción en lugar no autorizado—. El 344 BIS es el de terráceos y ahí sí correspondía. Se precisó además el ordenamiento, que se citaba como «Código Penal» a secas.

Es exactamente el tipo de cita que el proyecto se propuso no escribir nunca, y estuvo tres días en pantalla en dos materias donde no correspondía. La lección no es que la regla fuera mala: es que **una regla sin comprobación automática que la sujete es una intención**. Quedan doce fundamentos de materia sin respaldo declarado, y el criterio de salida 1 de la fase 1 los exige verificados.

### Dos hallazgos que resultaron falsos

A dos de las tres revisiones se les entregó una copia parcial del proyecto, y ambas concluyeron —correctamente, para lo que veían— que faltaban veintiún archivos de normativa y que `normalizar_capas.py` no existía. Verificado contra la carpeta de trabajo: los veintidós archivos están con su nomenclatura correcta y el guion existe. Se registra porque **un auditor sólo puede responder por lo que se le entrega**, y la próxima vez la copia va completa.

**Verificación.** **381 comprobaciones en verde en catorce baterías.** Documentos 09 y 10 regenerados: 53 campos, 21 datos personales, ninguno sin uso declarado.

### 22 de septiembre de 2026 · bloque «el orden del paso 1, los plásticos y manzana y lote»

Primer bloque que **no sale de una revisión en pantalla sino de un dato**: el análisis de la base histórica de denuncias de la CIVASU —2,175 registros de 2024 a 2026— que quedó en el documento 17. De sus veinte decisiones derivadas se traen aquí las que no dependen de ninguna respuesta de la Dirección General.

#### Antes de tocar nada, se verificó qué faltaba de verdad

De las seis que se iban a aplicar, **tres ya estaban hechas**, y sólo se supo leyendo el archivo:

| Propuesta | Lo que había |
|---|---|
| Campos de entre calles permanentes | Ya existe `entre_calles`, y mejor resuelto: DEC-90 fundió los dos campos del formato de papel en uno solo |
| Priorizar barrancas y AVA al proponer el nombre del lugar | Ya lo hace `consultaCapas()`, con la precedencia declarada y el nombre propuesto desde la capa que contiene el punto |
| Conservar las conductas de suelo de conservación | Las seis están en el catálogo. Es un acuerdo de no retirarlas, no un cambio |

Vale anotarlo porque la propuesta se escribió leyendo el documento 09 **del espacio de trabajo**, que va una decena de decisiones por detrás del repositorio. **El documento que manda es el del repositorio**, y la verificación se hace contra el archivo, no contra la documentación.

#### Los cambios

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Orden de bloques y materias | Reordenado | Por volumen observado, no por orden del catálogo legal (DEC-108) |
| `GRUPOS_MATERIA` | Reestructurado | De arreglo de cadenas a objetos con clave; `m.g` pasa de índice a clave de texto. Con índices, reordenar los bloques desalinea en silencio las materias que los apuntan: es la fragilidad que esta misma operación habría disparado |
| `NOTAS_GRUPO` | Reclavado | De índice numérico a clave del grupo |
| Materia `plasticos` | Añadida | Cuarta en volumen de la base, cero incompetencia en tres años, 76.7 % de visita, y no estaba en el catálogo (DEC-109). Fundamento como hueco visible; icono provisional, reutilizado del de residuos |
| `manzana`, `lote` | Campos nuevos | 5.8 % de los domicilios de la base se identifican así, y hoy esa referencia acaba dentro del campo de calle (DEC-110) |
| `.lista-op.sola` | Clase nueva | Un bloque de una sola tarjeta ocupa el renglón entero (DEC-112) |
| `construir.py` | Corregido | Rutas fijas de otra máquina: el comando del LEEME no corría desde el repositorio (DEC-111) |
| «18 materias» en `BIFURCACIONES` | Texto corregido | Pasa a 19 |
| Documento 02, RN-01 | Actualizado | Diecinueve materias, en el orden en que se ven, con las dos excepciones deliberadas escritas |

#### Medición, en teléfono de 390 × 760 px

| | Antes | Ahora |
|---|---|---|
| Primera tarjeta | Emisiones a la atmósfera, a 672 px | **Impacto ambiental de una obra**, a 672 px |
| «Impacto ambiental de una obra» | **2,363 px** · tercera pantalla | **672 px** · primera |
| Tarjetas visibles sin desplazar | 2 | **1** |
| Cobertura de lo visible, sobre la base | 21.9 % de las denuncias | **28.5 %** |
| Alto del paso 1 | 2,290 px · 3.0 pantallas | 2,363 px · 3.1 pantallas |

**El cambio tiene un costo y conviene decirlo sin adornos:** se ve una tarjeta menos sin desplazar, porque un bloque de una sola materia cuesta su encabezado. Lo que sube es la cobertura, no el número de tarjetas.

#### Un defecto que sólo apareció mirando

Con el orden nuevo, el primer bloque tiene una sola tarjeta y la rejilla de dos columnas le dejaba **media fila vacía a su derecha**, en lo primero que se ve de la pantalla. Ninguna comprobación lo habría visto: la tarjeta estaba, el texto era correcto y no había error en consola. Se corrigió con una excepción anotada a la rejilla (DEC-112). **Es la enésima vez que el cierre lo encuentra la captura y no la medición**, y por eso el cierre incluye siempre una.

#### Una función que parecía muerta y no lo estaba

La auditoría de código muerto señaló `olvidaBusqueda()`: declarada una vez, sin una sola llamada **ni en el prototipo ni en el artefacto**. Se retiró, y la batería 01 dejó de correr con `ReferenceError`. **Quien la llama son las pruebas**, que necesitan olvidar la última búsqueda entre un caso y el siguiente para que la memoización no les devuelva el resultado anterior.

Se restituyó con una nota que dice quién la llama. Y queda la lección, que es del método y no del código: **la auditoría de código muerto tiene que buscar también en `construccion/pruebas/`**, no sólo en el prototipo y en el artefacto. Un símbolo no está muerto porque una búsqueda no lo encuentre donde uno miró.

Los otros cuatro hallazgos de esa misma auditoría —`.encima`, `.w3`, `.humano`, `.listo`— resultaron **falsos positivos** al comprobarlos uno por uno: tres se aplican por concatenación o por `classList`, y `.w3` no era una clase sino un fragmento de un SVG incrustado como `data:` dentro de la hoja de estilos. **Cinco señalamientos, un solo hallazgo verdadero, y el verdadero estaba equivocado.**

#### Verificación de cierre

**419 comprobaciones en verde en quince baterías**, una de ellas nueva: `15-orden-del-paso-1.py`, con 25 comprobaciones. Sintaxis correcta. Cero funciones duplicadas, cero claves de estado escritas y nunca leídas, cero selectores declarados dos veces, cero colores fuera de `:root`, y los cuatro `!important` siguen todos dentro de `prefers-reduced-motion`. Documentos 09 y 10 regenerados: **55 campos, 20 datos personales, 22 con obligatoriedad condicionada, ninguno sin uso declarado**.

**Lo que la batería nueva sujeta es la regla, no la tabla.** La primera versión fijaba por su nombre las cinco primeras tarjetas, que es exactamente el error de método que este proyecto ya cometió cuatro veces: una prueba atada a cómo se ve algo se rompe cuando el diseño cambia a propósito. Se sustituyó por la comprobación de que **la pantalla pinta el orden del catálogo**, que es el invariante, y el orden concreto se imprime como información.

#### Dos cosas que quedan anotadas para el bloque siguiente

1. **El icono de plásticos de un solo uso es el de residuos sólidos**, de modo que la tarjeta queda con el mismo icono que su vecina «Residuos de un establecimiento». Es un defecto visible y pide un icono propio del set institucional.
2. **`num_ext` y `entre_calles` no declaran su condición en `OBLIG`** aunque sólo se pidan en la ruta con domicilio, de modo que el documento 09 dice de ellos «Siempre» donde debería decir «Sólo cuando el lugar tiene calle y número». `manzana` y `lote` nacen con la condición declarada; los dos viejos siguen sin ella. Es una línea en cada uno, y no se tocó por no abrir un asunto dentro de un bloque abierto.

---

### 29 y 30 de septiembre de 2026 · bloque «de DEC-117 a DEC-146»

Treinta decisiones en dos días. El detalle de cada una está en el documento 05; aquí queda lo que cambió de fondo.

- **La dirección se volvió estructurada.** Colonia del catálogo del IECM 2022 acotada por la alcaldía elegida, código postal de la Ciudad, número exterior obligatorio, manzana y lote a pregunta, y celda UGA que asigna el punto sin mostrarse (DEC-117, DEC-118, DEC-120, DEC-124).
- **El punto dejó de ser obligatorio con dirección.** Quien no sabe usar un mapa denuncia con la dirección; la Secretaría ubica el lugar después (DEC-123). La guía para copiar la ubicación de Google Maps lleva dibujos propios (DEC-125).
- **Sin Llave CDMX y sin correos automáticos.** La identificación queda en dos rutas, con datos o anónima (DEC-130); no se pregunta por notificación electrónica, el domicilio se pide siempre y admite domicilios fuera de la Ciudad (DEC-134 a DEC-136).
- **El acuse lo descarga la persona**, en PDF armado en el navegador, con folio, fecha, todo lo revisado y las huellas de las fotos (DEC-139).
- **Sin plazos en pantalla** (DEC-138), con aviso de privacidad reducido a dos apartados mientras se desarrolla el completo.
- **Portada y pie rehechos.** Oficina según la zona, tarjetas del mismo alto, preguntas frecuentes, un solo estilo por nivel y pie con redes sociales (DEC-137, DEC-140 a DEC-145).
- **Versión de prueba en GitHub Pages** para la aprobación (DEC-127) y **mapeo de campos que siempre refleja la última versión**, con los datos que viajan sin verse (DEC-128).
- **Auditoría de cierre (DEC-146).** Fuera el código sin uso y los comentarios que describían versiones anteriores; `construir.py` ya no tiene reglas que no sustituyen nada y detiene la construcción si una deja de encontrar su texto; los documentos 01, 02, 04, 11, 12, 13, 15 y 16 y el `README` quedaron al día; el proyecto de Claude recibe las mismas versiones.

### 2 de octubre de 2026 · bloque «ajustes del diagnóstico contra el estándar de formularios del SIA»

Diagnóstico del prototipo con las comprobaciones mecánicas del estándar de formularios del SIA (siete anchos de 320 a 1920 px, axe-core, objetivos táctiles, red): sin desplazamiento horizontal, sin violaciones de axe en 390 y 1280 px, todos los controles con etiqueta y todos los botones con nombre. Las diferencias restantes son de estructura (archivo único, manejadores en línea, `max-width`, catálogo `OBLIG` en lugar de atributos, recursos externos) y se resuelven en la Fase 4 construyendo sobre el estándar, no en el prototipo. Sólo se aplicaron los dos ajustes de pantalla que no esperan a esa fase:

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `.pie-redes a` 36 × 36 → 44 × 44 px | CSS | Objetivo táctil mínimo de 44 px (regla FRM-62 del estándar; WCAG 2.5.8). El icono interior sigue en 20 px |
| `descargaAcuse()`: `disabled` → `aria-disabled` + `aria-busy` | JS | El botón conserva el foco mientras prepara el PDF y el lector de pantalla oye su estado; un segundo clic durante la preparación se ignora (FRM-37) |
| `.btn[aria-disabled="true"]` | CSS | Mismo aspecto que `:disabled`, en el mismo selector (un selector, una declaración) |

**Verificación de cierre.** En Chromium a 390 px táctil: los doce enlaces del pie miden 44 × 44; al pulsar «Descargar acuse (PDF)» el botón queda con `aria-disabled="true"`, `aria-busy="true"` y el foco; un segundo clic inmediato no hace nada; al terminar vuelve a «Descargar de nuevo» sin atributos. Sin errores en consola. `construccion/construir.py` y `publicar_pages.py` regenerados (artefacto 1001.8 KB; `docs/index.html` 996.5 KB). `construccion/pruebas.py` sobre el artefacto regenerado: **todo en verde, 925 comprobaciones en 28 archivos** (incluida la 25, del acuse en PDF, que ejercita el botón modificado). Quedan fuera, por ser enlaces dentro de texto corrido (excepción de WCAG 2.5.8): los teléfonos y enlaces del pie de 16 px de alto.

### 19 y 20 de octubre de 2026 · bloque «observaciones de la DGIVA y medios de otras autoridades»

Versiones 2 a 6 del formulario (DEC-188 a DEC-197), a partir de la revisión de la DGIVA en la hoja de observaciones: 27 de 32 observaciones atendidas, 1 descartada y 4 en discusión. El 20 de octubre se cerró OBS-0012 con la ley de datos personales de la Ciudad (DEC-196) y se incorporaron los medios de la PROFEPA, la PAOT y el INVEA a las derivaciones (DEC-197).

| Cambio | Naturaleza | Motivo |
|---|---|---|
| «Teléfono y liga por confirmar con la DGIVA» en PROFEPA, PAOT e INVEA | Retirado | Sustituido por sus medios, tomados de `CONTACTOS` |
| `CONTACTOS` y `mediosDe()` | Añadidos | Una sola fuente por autoridad; la derivación y la ficha del ANP federal los leen de ahí |
| Texto fijo «Versión 5» en la prueba 04 | Sustituido | Se compara contra `VERSION_FORMULARIO`: la prueba se rompía en cada versión nueva sin que nada estuviera roto |

**Verificación de cierre.** **1 031 comprobaciones en verde en treinta baterías**, con una nueva: `30-medios-de-otras-autoridades.py`, en teléfono y escritorio. Sintaxis correcta. Revisión visual de la derivación de uso de suelo a 390 px. Documento 09 regenerado y versión publicada al día.

### 20 de octubre de 2026 · manzana y lote, obligatoria (DEC-198)

«¿El predio se identifica por manzana y lote?» pasa a obligatoria en el lugar y en el domicilio; con «Sí», manzana y lote también. `camposMzLote()` dejaba la obligatoriedad escrita como `false` en la llamada a `campo()`: ahora la lee de `OBLIG`, que es la regla 3.1. Los once escenarios responden «No». Tres pruebas anteriores (02, 15 y 22) llenaban una dirección sin contestar la pregunta o exigían que fuera opcional: se ajustaron al cambio, que fue deliberado.

**Verificación de cierre.** **1 055 comprobaciones en verde en 31 baterías**, con una nueva: `31-manzana-y-lote-obligatoria.py`, en teléfono y escritorio. Documento 09 regenerado y versión publicada al día.

**Ajuste el mismo día (DEC-199).** Con «Sí», sólo la manzana es obligatoria; el lote queda opcional. Pruebas 15 y 31 ajustadas.

### 20 de octubre de 2026 · bloque «campos anidados, código postal y establecimiento» (DEC-200 y DEC-201)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `.anidado` y `anidado()` | Añadidos | Los campos que abre una respuesta van sangrados y con filete dorado bajo su pregunta: manzana y lote (lugar y domicilio), establecimiento, autoridad o señas del responsable, gestiones previas |
| `cp`, `dom_cp` | Obligatorio → opcional | Mucha gente no lo sabe; la colonia y su alcaldía ya ubican. Si se escribe, se revisa |
| Tipo y nombre del establecimiento | Reacomodados | En un renglón; «Especifica» debajo del tipo |
| `resp_obra` | Retirado | De `OBLIG`, pantalla, revisión y escenario |

Las pruebas 01, 02 y 19 fijaban el comportamiento anterior (búsqueda que esperaba el CP, CP obligatorio, «Especifica» al lado del tipo) y se reescribieron contra el nuevo.

**Verificación de cierre.** **1 074 comprobaciones en verde en 32 baterías**, con una nueva: `32-campos-anidados-y-cp.py`, en teléfono y escritorio. Revisión visual de los pasos 2 y 3. Documento 09 regenerado: 59 campos. Versión publicada al día.

### 20 de octubre de 2026 · bloque «obligatorias del paso 3 y responsable en lista» (DEC-202 y DEC-203)

Pasan a obligatorias la referencia del sitio (también con dirección), la temporalidad, la pregunta del establecimiento con su tipo y su especificación, la del responsable, el ámbito y el nombre de la autoridad, y la de gestiones previas. Eran opcionales desde DEC-97; DEC-191 sólo las rotuló. El ámbito suma «No lo sé», que no pregunta «¿Cuál?». «¿Quién es responsable de los hechos?» pasa a lista desplegable. La temporalidad gana su renglón de error. Dos constructores dejaban la obligatoriedad escrita a mano como `false` (referencias con dirección y «Especifica el tipo»): ahora la leen de `OBLIG`.

Las pruebas 01, 02, 22 y 29 fijaban esos campos como opcionales y se ajustaron; la 32 suma ocho comprobaciones.

**Verificación de cierre.** **1 074 comprobaciones en verde en 32 baterías** antes de ampliar la 32, que pasa completa. Revisión visual del paso 3. Documento 09 regenerado y versión publicada al día.

### 20 de octubre de 2026 · bloque «dirección en un renglón, fecha, establecimiento, listas, autoridad y aviso» (DEC-205 a DEC-210)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Alcaldía · colonia · código postal | Un renglón, sin ayudas | La ayuda de dos líneas sólo en la colonia desfasaba los controles (DEC-205) |
| `conoce_fecha` | Pregunta nueva | Pide la fecha sólo a quien la conoce (DEC-206) |
| `fecha_nosabe`, `fecha_mes`, `fecha_anio`, `cambiaFechaNoSabe()`, `aniosAtras()`, `MESES` | Retirados | Sustituidos por la pregunta de sí o no |
| `selTipoEstab()`, `campoNombreEstab()` | Añadidos | Con «Otro», especifica al lado del tipo (DEC-207) |
| `.en-fila` | Retirada | Quedó sin uso |
| `campoOpciones()` y `.si-no.envolver` | Retirados | Tres o más respuestas, en lista desplegable (DEC-208) |
| `autoridad_denunciada` | Obligatoria → opcional | Quien sabe el ámbito y no la institución no se detiene (DEC-209) |
| `resp_area` | Condicionada | No aparece con ámbito «No lo sé» |
| `APARTADOS_PRIVACIDAD` → `AVISO_PRIVACIDAD` | Sustituido | El aviso simplificado con su texto y tres huecos visibles (DEC-210) |

Ocho pruebas fijaban el comportamiento anterior (06, 14, 17, 19, 20, 22, 29 y 32) y se reescribieron contra el nuevo; la 32 suma la autoridad y el aviso.

**Verificación de cierre.** **1 084 comprobaciones en verde en 32 baterías.** Revisión visual de la dirección, la fecha y el aviso. Documento 09 regenerado: 57 campos. Versión publicada al día.

### 20 de octubre de 2026 · bloque «fecha aproximada, secciones, autoridad y alturas» (DEC-211 y DEC-212)

**Qué cambió.** La ayuda de la fecha admite que sea aproximada (DEC-211, Versión 16). Después (DEC-212, Versión 17): los títulos de sección dejan de tener forma de pregunta —«Responsable de los hechos», «Cuándo ocurre»— y «¿Desde cuándo ocurre?» queda como pregunta con la tipografía de las demás; se retira el aviso del artículo 331 del paso 3; ámbito y «¿Cuál?» comparten renglón; las listas desplegables toman interlineado de campo y miden 46 px, como los campos de texto.

**Verificación de cierre.** Medición en navegador: alcaldía, colonia, código postal, calle, ámbito y «¿Cuál?» miden 46 px; ámbito y «¿Cuál?» en el mismo renglón; títulos del paso 3: «Cuándo ocurre», «Responsable de los hechos», «Gestiones previas».

**Revisión en teléfono (DEC-213, Versión 18).** Liber probó en iPhone y encontró: la lista del tipo de establecimiento se abría dos veces, «Número exterior» partido en dos líneas, colonias subrayadas como ligas y campos sin ejemplo. Se corrigió la causa de cada uno (foco devuelto a un `<select>` tras reconstruir la pantalla; renglón 2:1 sin colapsar en pantallas angostas; separación de filas de la rejilla metida entre etiqueta y control; detección de fechas y direcciones del sistema) y se agregó una tabla única de marcadores. Batería 33 nueva: secciones, alturas y teléfono, en escritorio y a 390 px.

**Verificación de cierre.** Batería completa en verde (33 baterías); revisión visual de los pasos 2 a 5 a 390 px de ancho. Lo que sólo puede confirmarse en un iPhone real —que la lista ya no se reabra y que las colonias no salgan subrayadas— queda para la siguiente prueba de Liber en su teléfono.

### 20 de octubre de 2026 · segunda prueba en iPhone (DEC-214)

**Qué cambió.** En la Versión 18 publicada, Liber vio en iPhone los campos de un renglón pegados entre sí y la colonia sin marcador después de elegir alcaldía; pidió además quitar «Denuncia sobre» del paso 3. Causa del primero: Safari no aplica el margen inferior de un elemento con subgrid, y DEC-213 había retirado la separación de filas de la rejilla; Chrome sí lo aplicaba, por eso la revisión en la nube no lo mostró. Ahora el espacio no depende de ese margen. Causa del segundo: al habilitar la colonia se borraba el atributo del marcador.

**Verificación de cierre.** Batería 33 ampliada (37 comprobaciones): espacio tras un renglón igual al de un campo suelto, campos en bloque en teléfono, marcador de la colonia antes y después de elegir alcaldía, sin «Denuncia sobre». Batería completa en verde. Lo de Safari sólo se confirma en el iPhone de Liber.

### 20 de octubre de 2026 · portada en teléfono (DEC-215)

**Qué cambió.** «La visión de la Secretaría» y «¿Qué necesitas?» pasan de tarjetas con ícono a listas con viñeta; las preguntas frecuentes ganan separación y relleno. Prueba 04 reescrita: ya no exige un ícono por idea, exige viñetas sin ícono y aire entre preguntas.

**Verificación de cierre.** Batería completa en verde; revisión visual de la portada a 390 px.

### 20 de octubre de 2026 · ficha de otra autoridad a la vista (DEC-216)

**Qué cambió.** La ficha de derivación se genera dentro de la lista, inmediatamente después del supuesto elegido (`fichaDeriva()`), y `eligeDeriva()` la lleva a la vista y le pasa el foco. Batería 33 ampliada: ficha debajo del supuesto, visible sin desplazarse al elegir el último de la lista, foco en su título, ancho de la lista y cierre al tocar de nuevo, a 390 y 1 100 px.

**Verificación de cierre.** Batería completa en verde; revisión visual en teléfono y escritorio.

### 20 de octubre de 2026 · fecha, aviso, estadística y casilla (DEC-217 y DEC-218)

**Qué cambió.** Marcador sobrepuesto en el campo de fecha; aviso de privacidad plegado; ayuda de estadística en una línea; fuera «Prefiero no decirlo»; una sola regla para las casillas. Pruebas 06, 19, 20 y 32 abren el aviso antes de leerlo; la 06 comprueba que llegue plegado y que no exista «Prefiero no decirlo»; la 33 suma fecha vacía con marcador, casilla de 20 px en teléfono, aviso plegado y estadística breve. El escenario «conservación» contesta ahora género y edad con valores de la lista.

**Verificación de cierre.** Batería completa en verde; revisión visual del paso 5 a 390 px.

### 20 de octubre de 2026 · entrada de la portada (DEC-219)

**Qué cambió.** Se quita la frase de la visita de inspección del párrafo de entrada. Prueba 04 comprueba que no vuelva. Batería completa en verde.

### 20 de octubre de 2026 · textos simplificados (DEC-220) y Claude Code en la fase 2 (DEC-221)

**Qué cambió.** Se revisó el texto visible de todas las pantallas y variantes; Liber aceptó las propuestas salvo dos. Pruebas 01, 04, 25 y 29 reescritas contra los textos nuevos; la hoja de control de observaciones registra el cambio en OBS-0007, OBS-0018 y OBS-0019. Se dejó acordado el paso a Claude Code al abrir la fase 2 (nota en la fase 2).

**Verificación de cierre.** Batería completa en verde.

### 20 de octubre de 2026 · reunión con la DGIVA, primeras respuestas (DEC-222)

**Qué cambió.** OBS-0004: se retiran olores y anuncios o luz excesiva de «Mi caso no está en la lista» (quedan siete casos). OBS-0016 atendida tal como está. OBS-0020: el arbolado urbano es de la DGIVA; queda abierta la parte de viviendas y condominios. P-17: el teléfono sigue obligatorio. Pruebas 14, 29 y 30 ajustadas; hoja de control y Excel de validación al día.

**Verificación de cierre.** Batería completa en verde.

### 20 de octubre de 2026 · OBS-0020 atendida (DEC-223)

**Qué cambió.** Viviendas, condominios, unidades habitacionales y vía pública: la DGIVA recibe, inspecciona y, si corresponde, deriva a la alcaldía; construcción, siempre la DGIVA. El formulario no cambia. Hoja de control y Excel de validación al día; quedan para discusión OBS-0024 y OBS-0027.

### 20 de octubre de 2026 · textos libres sin relleno (DEC-224)

**Qué cambió.** `pareceRelleno()` revisa los seis campos de texto libre además del relato; entra en la tabla `FORMATO` con una función de prueba en lugar de expresión regular, así que el aviso al salir y la validación al continuar no pueden decir cosas distintas. Batería 34 nueva: detección, ausencia de falsos positivos sobre los escenarios y respuestas cortas reales, bloqueo en obligatorio y en opcional con relleno, campo opcional vacío, aviso al salir y relato con relleno intercalado.

**Verificación de cierre.** Batería completa en verde.

### 20 de octubre de 2026 · limpieza de pendientes (DEC-225)

**Qué cambió.** Se retiró «antro» de los tipos de establecimiento; OBS-0027 atendida; P-20 resuelta; P-19 consolidada en P-02. En el seguimiento, las acciones duplicadas se fundieron en la pregunta o el criterio al que servían, y lo resuelto quedó cerrado. Queda abierta, de las observaciones, sólo OBS-0024 (otros giros fuera de la CIVASU).

### 20 de octubre de 2026 · acta de validación recibida (DEC-226)

**Qué cambió.** La DGIVA validó el mapeo de campos y entregó el acta firmada, en físico. P-01, P-05 y P-22 resueltas; P-12 retirada. En el formulario: la denuncia anónima dice que se atiende pero no se notifica, y en las Áreas Naturales Protegidas federales la DGCORENADR recibe y remite a la PROFEPA, sin aviso de criterio provisional. Pruebas 11 y 14 reescritas contra la regla resuelta.

**Para cerrar la fase 1 quedan:** el fundamento de «Plásticos de un solo uso» (criterio 1), la auditoría de código sobre la versión validada (criterio 4) y la respuesta a OBS-0024 (criterio 7). Los tres datos que faltan en el aviso de privacidad (P-02) no impiden cerrar la fase, pero sí publicar.

### 20 de octubre de 2026 · auditoría de código y estilos (DEC-227, criterio 4)

**Qué cambió.** Se corrigieron una línea muerta, dos nombres de función repetidos, cinco selectores duplicados, dos colores fuera de `:root`, dos `!important`, treinta y ocho selectores por identificador y seis estilos en línea repetidos. La auditoría quedó como la batería 35, que corre sobre el prototipo y el artefacto.

**Verificación de cierre.** Batería completa en verde (35 baterías). Revisión visual del mapa, del panel de validación y del modo revisión.

### 20 de octubre de 2026 · cierre de la fase 1 (DEC-228)

**Qué cambió.** Se da por cerrada la fase 1 y se abre la fase 2. Pendientes que pasan: fundamento de «Plásticos de un solo uso», OBS-0024, versión del acta y cambios posteriores (oficio a la DGIVA), y P-02 para publicar. Primeras tareas de la fase 2: enviar los commits pendientes, instalar Claude Code (DEC-221) y empezar el diccionario de datos con los catálogos —incluido el de estados del expediente, que espera P-14—.


### 20 de octubre de 2026 · la fase 1 vuelve a «en cierre» (DEC-229)

**Qué cambió.** La auditoría profesional del mismo día (documento 24) encontró que DEC-228 cerró la fase con tres criterios de salida sin cumplir: el 5 (acta sobre una versión identificada), el 6 (P-02) y el 7 (OBS-0024). La fase 1 queda «en cierre» y la fase 2 sólo adelanta trabajo que no depende de esos puntos. Se ordenó el documento 05: columna de estado en la tabla de decisiones, DEC-90 a DEC-93 registradas, conteo de preguntas corregido y P-12 retirada con su razón. Los textos que aún llamaban «provisional» al turnado de las Áreas Naturales Protegidas federales se alinearon con P-22. Nueva batería 36, de coherencia documental.

**Por qué.** Un criterio de salida que se da por cumplido sin estarlo deja de ser verificable, y ese es el único valor del criterio.


### 20 de octubre de 2026 · versión del acta registrada (DEC-230)

**Qué cambió.** El acta de validación se firmó sobre la «Versión 30 · Validación DGIVA», que es la vigente. El criterio 5 queda cumplido y A-15 se atiende sin oficio, porque después de esa versión no cambió ninguna pantalla. Desde aquí, todo cambio visible sale como «Versión 31» o posterior y se informa a la DGIVA.

### 20 de octubre de 2026 · Claude Code y pruebas en Windows (DEC-231)

**Qué cambió.** Primera sesión con Claude Code en la computadora de Liber, antes de abrir la fase 2 (adelanta DEC-221). Las 34 baterías con navegador usan el Chromium de Playwright cuando no se da la variable `CHROMIUM`, en lugar de una ruta de Linux. `pruebas.py` lee y corre las baterías en UTF-8. La batería 25 pide a `pdftotext` salida en UTF-8. Se instalaron Chromium de Playwright, `qpdf` y Poppler. `construccion/LEEME.md` dice qué necesita la batería y desde qué terminal correrla. El formulario no cambia; no hay versión nueva.

**Por qué.** CLAUDE.md pide que la batería quede en verde antes de cada commit; en Windows no arrancaba.

**Verificación de cierre.** Batería completa en verde: 1 175 comprobaciones en 36 baterías, las mismas que en el entorno anterior.

**Corrección.** El primer commit del bloque incluyó por error veintidós páginas temporales que dejan las baterías (`construccion/pruebas/_paginaNN.html`): `.gitignore` sólo excluía `_pagina.html`. Se retiraron del repositorio y la exclusión cubre ahora `_pagina*.html`. Se comprobó que ninguna contenía la clave del mapa base.

### 20 de octubre de 2026 · bloque 2 de la auditoría: fundamento y acuse (DEC-232, Versión 31)

**Qué cambió.** El acuse cita su fundamento: el Reglamento Interior, artículo 191, fracción XXX (DGIVA) o 188, fracción XXXVIII (DGCORENADR), cotejados contra el texto vigente en `insumos/normativa/`; en la ruta de autoridad suma el artículo 331 de la Ley Ambiental. Nuevo apartado «Otras vías» con la Procuraduría y la Fiscalía, salvo en la ruta federal, sin plazos ni ratificación: la batería 06 recordó que el formulario no menciona plazos (DEC-138, DEC-162), y la redacción que proponía la auditoría con «treinta días hábiles» se ajustó a esa regla. La pantalla final y el PDF leen las mismas tres fuentes (`pasosQueSiguen`, `fundamentoAcuse`, `otrasVias`): el PDF ya no promete visita de inspección en las Áreas Naturales Protegidas federales ni ante una autoridad. «¿Entre qué calles?» tiene marcador «Ej. Sur 20 y Sur 24» y una sola regla, `entreCalles`, antepone «entre» sin duplicarlo; cinco escenarios traían en ese campo referencias que no son calles y ahora traen calles escritas como el marcador; la batería 27 exige que cada escenario llene todos los campos visibles. El PDF ya no usa el estilo amarillo de pendiente, que sólo tenía el fundamento, y sus barras «Otras vías» y «Fundamento» no quedan solas al pie de una página. Batería 25 ajustada; batería 37 nueva.

**Por qué.** El PDF es lo que la persona conserva: prometía una visita en rutas donde no la hay y decía que el fundamento dependía de una decisión ya tomada.

**Verificación de cierre.** Batería completa en verde: 1 278 comprobaciones en 37 baterías. Revisión del texto del PDF en los ocho escenarios que llegan al acuse.

**Anotado para el bloque siguiente.** (1) Los documentos 12, 16 y 20 siguen nombrando la «naturaleza jurídica del canal» (P-01) como pendiente; el 20 la lista como asunto por resolver para el fundamento del acuse (bloque 3). (2) El PDF no lleva «Puedes seguir aportando información» ni «Dónde dar seguimiento», que sí están en la pantalla. (3) La barra de apartado del PDF ocupa 11 pt más que el lugar que pide; «¿Qué sigue?» y el croquis lo piden sin contarlos. (4) La batería 26 falló una vez por tiempo («y ya enviadas, el navegador deja de guardarlas»: espera fija de 600 ms) y pasó en las tres corridas siguientes; conviene que espere la condición en lugar de un tiempo fijo.

### 20 de octubre de 2026 · anónima notificada por correo y género sin casilla propia (DEC-233 y DEC-234, Versión 32)

**Qué cambió.** Liber Saltijeral resolvió los puntos 4 y 5 de «Para decidir» de la auditoría. **Anónima (D1-10):** se le notifica el resultado en el correo, que sigue obligatorio; la Secretaría puede usarlo también para aclarar algo, sin efecto procesal. Cambian la opción del paso 5, el nombre del campo, la pregunta frecuente, la revisión, el acuse en pantalla y en PDF, dos frases del aviso de privacidad, las reglas RN-17 y RN-21 y la regla de CLAUDE.md. El envío lo dará el SIA (SIA-29, nueva). **Género (D1-09):** basta la casilla general de consentimiento; no cambia la pantalla. Baterías 19 y 25 ajustadas; la 19 comprueba ahora que paso 5, pregunta frecuente, acuse y aviso dicen lo mismo de la anónima.

**Por qué.** RN-17 y RN-21 se contradecían sobre para qué sirve el correo de la anónima, y P-20 se había aceptado con una casilla que el formulario no tenía.

**Advertencias registradas.** DEC-233 contradice DEC-226, DEC-134 y DEC-195; se le advirtió a Liber y la confirmó. Lo que pasa a la Unidad de Transparencia, en P-02: validar los dos cambios al aviso; confirmar que la casilla general cumple el artículo 14 de la Ley de datos personales para el género, dato sensible; y la cita del «artículo 15» en el aviso, derogado en el texto vigente (las transferencias sin consentimiento están en el 64).

**Verificación de cierre.** Batería completa en verde: 1 281 comprobaciones en 37 baterías.

### 20 de octubre de 2026 · bloque 4 de la auditoría: especificación de datos (DEC-235, Versión 33)

**Qué cambió.** Todo campo de texto tiene su tope en `LIMITES` (32 campos; antes 8), el control lo toma como `maxlength` y la validación detiene un texto más largo. `dg` vale DGIVA o DGCORENADR; la remisión a la PROFEPA va en `remite_a`, y un borrador con «FEDERAL» se convierte al retomarlo. `fecha_acuse` se guarda en ISO 8601 con la hora y la zona de la Ciudad (`horaDeLaCiudad`), el año del folio sale de ella y la pantalla y el PDF la dicen en palabras (`fechaRecepcionTexto`). La tabla de ramas tiene 17 renglones, cada uno con sus `campos`, y los conteos los calculan `conteoRama` en el panel y `generar_doc10.py` en el documento 10. El comentario de los límites de captura, que había quedado sobre la tabla de marcadores, vuelve a `LIMITES`. Batería 38 nueva; batería 37 ajustada.

**Por qué.** El diccionario de datos de la fase 2 se deriva del prototipo: sin longitudes, con una clave de área que no es una unidad, con una fecha en palabras y con ramas sin documentar, el contrato heredaría los cuatro defectos.

**Anotado para el bloque siguiente.** (1) `valida()` repite el mínimo de 40 caracteres del relato en lugar de leerlo de `LIMITES.hechos.min`. (2) Queda un comentario huérfano, «Hora en dos controles: horas y minutos», sin el código que describía (DEC-119 retiró la hora). Los dos son del bloque 6, limpieza.

**Verificación de cierre.** Batería completa en verde: 1 306 comprobaciones en 38 baterías.

### 20 de octubre de 2026 · bloque 3 de la auditoría: documentos jurídicos y de datos (DEC-236)

**Qué cambió.** Documento 03, versión 2.0: el fundamento por materia es el de `MATERIAS` —la tabla se armó leyendo el catálogo—, P-01 aparece resuelta y el apartado 7 dice qué se cotejó el 20 de octubre contra los textos vigentes. Documento 09: los apartados 3 y 4 sin cifras ni afirmaciones viejas; el generador suma a la cabecera los datos personales de terceros. Documento 04, versión 2.1, al día con DEC-200, DEC-226, DEC-233 y DEC-235. Encabezados y textos atrasados en los documentos 01, 02, 11, 12, 13, 17 y 20. Batería 39 nueva. El formulario no cambia y la versión sigue siendo la 33.

**Por qué.** Quien redacte el contrato con estos documentos como referencia reintroduciría citas ya corregidas y datos personales que el formulario ya no pide.

**Verificación de cierre.** Batería completa en verde: 1 323 comprobaciones en 39 baterías.

### 20 de octubre de 2026 · bloque 5 de la auditoría: accesibilidad y robustez (DEC-237, Versión 34)

**Qué cambió.** Las tres ventanas manejan el foco con una sola regla: entra al título, no sale con Tab y vuelve a quien las abrió; de paso salió de la lista de ventanas un identificador `modal` que no existía. Un borrador dañado se descarta con aviso en la portada en lugar de dejar la pantalla en blanco. Once constructores dejan de fijar la obligatoriedad a mano —los nueve de la auditoría, más género y rango de edad, que encontró la batería nueva—. La revisión de letras al azar alcanza calles, entre calles y nombre del establecimiento, y no los nombres de persona. Batería 40 nueva.

**Por qué.** Quien usa teclado o lector de pantalla perdía el lugar al cerrar una ventana; un borrador dañado dejaba a la persona sin salida; y una obligatoriedad escrita a mano es la que se queda atrás cuando la DGIVA cambia un campo, como pasó dos veces (DEC-198, DEC-202).

**Pregunta de Liber durante el bloque.** «¿Quién es responsable de los hechos?» aparece con «Una empresa o negocio» marcada. Se comprobó: sólo se marca sola cuando se responde «Sí» a «¿Los hechos ocurren dentro de un establecimiento?» (DEC-26), y se puede cambiar; al empezar, o con «No», no hay nada marcado. Además, tres escenarios del panel la traen elegida porque llenan todos los campos (DEC-177). Al precisar Liber que la vio tras marcar «Sí» y luego «No», resultó un defecto: se corrige aparte, en la versión siguiente.

**Verificación de cierre.** Batería completa en verde: 1 340 comprobaciones en 40 baterías. La batería 38 probaba el tope de la calle con «xxxx…», que ahora se rechaza como letras al azar; usa una calle real.

### 20 de octubre de 2026 · la empresa propuesta se retira al cambiar a «No» (DEC-238, Versión 35)

**Qué cambió.** `heredaEstablecimiento()` recuerda si la empresa la puso el formulario (`responsableHeredado`); si la persona cambia a «No», la retira y limpia lo que dependía de ella. Elegir en la lista, cargar un escenario, retomar un borrador o reiniciar olvidan la marca. La tabla de ramas lo dice. Batería 41 nueva.

**Por qué.** Liber Saltijeral lo vio al probar: con «Sí» y luego «No», el responsable quedaba como «Una empresa o negocio» sin que nadie lo hubiera elegido.

**Verificación de cierre.** Batería completa en verde: 1 349 comprobaciones en 41 baterías.

### 20 de octubre de 2026 · bloque 6 de la auditoría: limpieza (DEC-239)

**Qué cambió.** Comentarios al día con DEC-210, DEC-218, DEC-233 y P-12; sin el comentario huérfano de la hora; `valida()` toma el mínimo del relato de `LIMITES`; sin la variable `dg` sobrante; cada `catch` vacío con su razón; el artefacto conserva las metaetiquetas del teléfono y el idioma. La batería 35 revisa ahora variables locales, `catch` vacíos, comentarios con preguntas cerradas y el encabezado del artefacto; la 26 espera la condición y no un tiempo fijo. `_v.html` ya no estaba. Sin cambio de versión.

**Por qué.** Un comentario que describe un estado anterior engaña a quien lee el código, y un error callado sin razón no se puede revisar.

**Una revisión que no habría visto lo que buscaba.** La primera versión de la revisión de variables locales contaba `val('dg')` como uso de `dg` y no detectaba el caso de la auditoría; se corrigió quitando el contenido de las cadenas antes de contar, y se comprobó contra ese caso.

**Verificación de cierre.** Batería completa en verde: 1 355 comprobaciones en 41 baterías.

### 21 de octubre de 2026 · bloque 7 de la auditoría: pruebas sobre la versión publicada (DEC-240)

**Qué cambió.** Leaflet 1.9.4 fijado en `construccion/terceros/leaflet-1.9.4/`, con huellas cotejadas contra cdnjs y el aviso de su licencia. `publicada_de_prueba.py` arma una copia de `docs/index.html` que no sale a internet, y `pruebas.py` corre sobre ella, además de todo lo demás, las ocho baterías del paso 2 y la nueva 42. Las baterías 01 y 22 distinguen lo propio de cada versión. Sin cambio de versión.

**Por qué.** Lo que ve la DGIVA es la versión publicada, y su mapa y su búsqueda de direcciones no tenían prueba. Peor: si Leaflet no cargaba, la página escondía el mapa y todo seguía en verde.

**Con esto se cierra el plan de corrección de la auditoría del 20 de octubre**: los siete bloques están hechos (DEC-229 a DEC-240).

**Verificación de cierre.** Batería completa en verde: 1 643 comprobaciones en 42 baterías, de ellas 278 sobre la versión publicada, con Leaflet local y sin red.

### 21 de octubre de 2026 · «Atrás» del navegador regresa al paso anterior (DEC-241, Versión 36)

**Qué cambió.** `render()` anota cada cambio de paso en el historial (`anotaHistorial`), y un solo manejador de `popstate` atiende «Atrás» y «Adelante». Cada entrada lleva el paso y la carga de la página: una de otra carga lleva a la portada; desde el acuse no se regresa. Batería 43 nueva, también en la segunda vuelta sobre la versión publicada.

**Por qué.** Lo decidió Liber Saltijeral sobre el punto 3 de «Para decidir» de la auditoría: en el teléfono, el gesto de regreso sacaba a la persona del formulario.

**Verificación de cierre.** Batería completa en verde: 1 657 comprobaciones en 43 baterías, de ellas 285 sobre la versión publicada.

### 21 de octubre de 2026 · bosquejo del módulo de administración, versión 0.2

**Qué cambió.** El documento 22 se puso al día con las decisiones del 5 al 21 de octubre, a petición de Liber Saltijeral, como primer paso para trabajar el módulo. Lo principal: la anónima se notifica por correo (DEC-233), y el bosquejo decía que el correo no entraba; el área que recibe y la remisión a la PROFEPA son dos datos (DEC-235); el expediente muestra el fundamento del acuse (DEC-232) y la fecha en hora de la Ciudad; se proponen el estado «Notificada», la vista «Por notificar», el indicador de notificaciones por correo y la pregunta MA-12, sobre quién firma ese correo. Tiene al inicio una tabla de lo que cambió respecto de la versión 0.1, para revisarla con las áreas.

**Una precisión sobre el orden.** El acta ya se firmó (DEC-230), con lo que se cumplió la condición de DEC-19 y DEC-32. La construcción del módulo sigue en la fase 5, y el documento 11, §6, prohíbe programar persistencia antes de cerrar el diccionario de datos; una maqueta navegable con datos ficticios, que no guarda nada, no choca con esa regla y puede hacerse ya, como el propio bosquejo preveía.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque A: cascarón y datos de prueba (DEC-242)

**Qué cambió.** Nace `prototipo/administracion/maqueta-administracion.html`: franja de maqueta, encabezado institucional, selector de perfil simulado, menú con las pantallas de cada perfil, dirección por pantalla para que «Atrás» funcione y, en cada pantalla, qué tendrá, en qué bloque se construye y cuántas denuncias de prueba vería ese perfil. `construccion/generar_admin.py` inyecta lo que viene del formulario y arma las cuarenta denuncias ficticias con su lógica; corrido tres veces, da el mismo archivo. Batería 44 nueva; la 35 revisa también la maqueta, con `ESTADOS` y `CANALES` como excepción anotada mientras sólo los lea el generador.

**Por qué así.** La maqueta necesita las mismas materias, campos y reglas que el formulario; si los copiara, se separarían. Y unas denuncias de prueba que el formulario no aceptaría enseñarían un módulo que no existe.

**De la cadena.** `generar_admin.py` va después de `construir.py`, porque usa el artefacto.

**Verificación de cierre.** Batería completa en verde: 1 696 comprobaciones en 44 baterías. Generador corrido tres veces con el mismo resultado. Revisión a la vista en escritorio y en teléfono: al abrir, el foco ya no se marca sobre el título; sólo se mueve al cambiar de pantalla.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque B: la bandeja (DEC-243)

**Qué cambió.** La pantalla «Bandeja» de la maqueta deja de ser un aviso y lista las denuncias: once columnas, diez vistas del bosquejo más «Todas», ocho filtros combinables, búsqueda por folio, establecimiento, calle y hechos, orden por recepción y páginas de quince. En teléfono, cada denuncia es una ficha y los filtros empiezan plegados. El generador agrega el par de posibles duplicados, las tres marcas de revisión, la hora de oficina de lo capturado, el «hoy» fijo y los nombres de las materias. El texto de «Inicio» aclara que sus cinco listas no son estados. Bajo el listado, una nota dice que los estados, las marcas y el umbral son una propuesta por acordar (MA-07, P-14). Batería 45 nueva; la 35 revisa también funciones y variables locales de la maqueta, y ya no exceptúa `ESTADOS` ni `CANALES`, que la bandeja usa.

**Por qué así.** Cada vista y cada columna sale de la tabla del documento 22, y la batería 45 compara contra ella: si el bosquejo cambia una vista, la prueba lo nota. Las cuentas esperadas se calculan en la batería con las reglas del bosquejo, aparte de la maqueta, para que un error en la maqueta no se confirme a sí mismo; se comprobó metiendo dos errores a propósito —contar sábados y que un perfil vea otra área— y la batería los atrapó.

**De paso, para un bloque siguiente.** Lo que la maqueta propone y debe acordarse con las áreas —estados que cierran, marcas de revisión, umbral de duplicado y quién ubica lo que llega sin punto (MA-13)— queda dicho en el documento 22, §3.2, para la sesión del paso 4. El vencimiento de plazos por etapa se verá en «Inicio» (bloque D).

**Verificación de cierre.** Batería completa en verde: 1 729 comprobaciones en 45 baterías, 285 de ellas sobre la versión publicada. La batería 45 atrapó los dos errores metidos a propósito. Revisión a la vista en escritorio a 1280 px y en teléfono a 390 y 360 px: a 1280 px las once columnas caben; desde unos 1 180 px hacia abajo la tabla se desplaza dentro de su marco, que recibe el foco del teclado, y por debajo de 861 px cada denuncia es una ficha.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque C: el expediente (DEC-244)

**Qué cambió.** El folio de la bandeja abre el expediente: encabezado fijo con el plazo vigente, las acciones del perfil y las seis secciones del documento 22, §3.3. Los estados llevan el plazo que corre en cada uno; los perfiles, su rol. El generador guarda en cada denuncia de prueba lo capturado en el orden del acuse y el fundamento que citó, tal como los arma el formulario, el origen de la ubicación y los datos de cada foto. Batería 46 nueva.

**Por qué así.** El expediente tiene que decir lo mismo que el acuse que recibió la persona; si la maqueta armara su propia lista de campos, las dos se separarían en el primer cambio del formulario. La batería 46 calcula aparte el plazo de cada estado, el fundamento de DEC-232, las denuncias cercanas y lo que cada perfil puede ver; se comprobó metiendo dos errores a propósito —no marcar los vencidos y mostrarle a consulta los datos de quien denuncia— y los atrapó.

**De paso, para un bloque siguiente.** El mapa del expediente llega con el mapa operativo (bloque D). Las acciones no se ejecutan; si la sesión con las áreas pide verlas funcionar, simularlas en memoria es un bloque aparte. El número del expediente administrativo y el oficio de remisión no tienen formato definido: los datos de prueba no los traen.

**Verificación de cierre.** Batería completa en verde: 1 750 comprobaciones en 46 baterías, 285 de ellas sobre la versión publicada. La batería 46 atrapó los dos errores metidos a propósito. Revisión a la vista en escritorio a 1280 px y en teléfono a 390 y 360 px.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque D, primera parte: Inicio (DEC-245)

**Qué cambió.** «Inicio» deja de ser un aviso: listas de trabajo por perfil, cada denuncia con su plazo y su liga al expediente. Las personas de atención de prueba pasan a la maqueta (`PERSONAL`) y el generador las lee de ahí; se comprobó que las cuarenta denuncias de prueba salen idénticas. Batería 47 nueva.

**Por qué así.** El bloque D son tres pantallas distintas; entregarlas por partes deja cada avance guardado y probado. Las listas se calculan con el mismo plazo que muestra el expediente, para que «vencido» diga lo mismo en las dos pantallas.

**De paso.** Dos corridas completas fallaron en ocho baterías que, solas, pasaban: se detenían sin comprobar nada y `pruebas.py` no decía por qué, y la única pista era una tipografía que no cargó por la red. `pruebas.py` ahora muestra el final del error cuando una batería se detiene sin dejar ninguna FALLA, para que un fallo así no quede mudo. La tercera corrida salió en verde.

**Verificación de cierre.** Batería completa en verde: 1 761 comprobaciones en 47 baterías, 285 de ellas sobre la versión publicada. La batería 47 atrapó los dos errores metidos a propósito —que atención viera toda su área y cambiar la regla de «por vencer»—. Revisión a la vista en escritorio y a 390 px.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque D, segunda parte: el tablero (DEC-246)

**Qué cambió.** «Tablero» deja de ser un aviso: cuatro cifras arriba y los cinco grupos de indicadores del documento 22, §5, con filtros por mes, área, canal, materia y alcaldía. El filtro de la bandeja se generalizó para servir a las dos pantallas, y los días hábiles entre dos fechas quedaron en una sola función. El generador inyecta las opciones de género y edad del paso 5 del formulario. Batería 48 nueva.

**Por qué así.** Con cuarenta denuncias, una gráfica de colores enseñaría poco y confundiría: cada indicador es una tabla de barras de un solo color con su número, que se lee igual sin color. La batería 48 recalcula cada indicador sobre el archivo de datos, aparte de la maqueta.

**De paso.** La causa de las fallas de red de la parte anterior quedó a la vista: cuando la tipografía de Google no carga, Chrome avisa «Failed to load resource» sin poner la dirección en el texto, y las baterías de la maqueta, que perdonaban sólo los avisos que la nombraban, lo contaban como error propio. Ahora leen la dirección de la ubicación del aviso y sólo perdonan las tipografías: cualquier otra petición a internet sigue siendo falla.

**Verificación de cierre.** Batería completa en verde: 1 784 comprobaciones en 48 baterías, 285 de ellas sobre la versión publicada. La batería 48 atrapó los dos errores metidos a propósito —mostrar una cifra de género o edad menor que 3 y dejar de contar los plazos vencidos—. Revisión a la vista en escritorio y a 360 px.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque D, tercera parte: el mapa (DEC-247)

**Qué cambió.** «Mapa operativo» deja de ser un aviso: las denuncias sobre las capas del SIA, con filtros, acercamiento por alcaldía y las cuentas de al lado. El expediente gana su mapa. El generador toma del prototipo las capas del mapa vectorial; de las zonas protegidas, sólo las cuatro que tocan las denuncias de prueba. La maqueta pasa de 336 a 422 KB. Batería 49 nueva. Con esta parte se cierra el bloque D.

**Por qué así.** Un mapa con mosaicos pediría internet y, en el SIA, una clave; la maqueta debe abrirse con doble clic. Las capas del formulario bastan para ubicar y son las que el servidor usará para el cruce. La batería 49 comprueba que cada punto cae exactamente en sus coordenadas con la proyección del formulario; se le metieron dos errores a propósito —un corrimiento de una milésima en la proyección y la denuncia actual tapada por otra del mismo punto— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 796 comprobaciones en 49 baterías, 285 de ellas sobre la versión publicada. Revisión a la vista en escritorio y a 360 px.

### 21 de octubre de 2026 · captura por personal: «modo captura» en el formulario y bloque E de la maqueta (DEC-248, Versión 37)

**Qué cambió.** El formulario gana el «modo captura por personal» de AD-03, con su interruptor en el panel de validación y la dirección «?modo=captura»: paso de recepción, soporte por canal, correo y domicilio que pueden no venir, sin prueba de humanidad ni límite, revisión y acuse que dicen cómo llegó. Escenario «Captura por personal» y rama nueva en el documento 10. La maqueta toma del formulario los canales, arma sus denuncias capturadas pasando por ese modo y gana la pantalla «Captura por personal». Baterías 50 y 51 nuevas; la 13, la 14 y la 27 se actualizan por el tercer interruptor, la ruta de captura y el escenario doce.

**Por qué así.** Liber eligió la recomendación de AD-03 —el mismo formulario, no una pantalla aparte—, aunque tocara el formulario validado: así el canal y los campos nuevos se validan con la DGIVA con el mismo método, y la captura hereda las reglas de captura sin copiarlas. Para que el documento 09 diga la verdad, lo que puede no venir se marca en cada campo del catálogo (`captura_opcional`) y no en una regla suelta. La batería 50 se probó metiendo dos errores en el artefacto —el correo obligatorio en la captura y la prueba de humanidad a la vista— y los atrapó.

**De paso, para el siguiente bloque o para las áreas.** Cómo consta el aviso de privacidad de quien denunció por escrito o por teléfono, porque la casilla la marcaría quien captura; si el teléfono puede no venir; y la relación de cambios de las versiones 31 a 37 para la DGIVA.

**Verificación de cierre.** Batería completa en verde: 1 829 comprobaciones en 51 baterías, 285 de ellas sobre la versión publicada. Revisión a la vista del paso de recepción, la revisión y el acuse en modo captura, y de la pantalla de la maqueta en escritorio y a 360 px.

### 21 de octubre de 2026 · maqueta del módulo de administración, bloque F: búsqueda, exportación y administración; la maqueta queda completa (DEC-249)

**Qué cambió.** «Búsqueda y exportación» abre expedientes por folio y descarga la bandeja y los indicadores en CSV; la descarga con datos personales es de coordinación y pide motivo. «Administración» muestra perfiles, catálogos, plazos y umbrales, lo que falta configurar y la bitácora de la sesión, que también tiene su lugar en el inicio de administración. Como ya no queda pantalla por construir, se retiraron el aviso genérico, la propiedad que lo alimentaba y su estilo. Batería 52 nueva; la 47 se actualiza por el nuevo inicio de administración.

**Por qué así.** Las descargas y la tabla de parámetros leen de las mismas funciones y variables que pintan la bandeja, el tablero y los plazos: no hay una segunda copia que pueda quedarse atrás. La batería 52 se probó metiendo dos errores a propósito —descargar con datos personales sin motivo y meter esos datos en la descarga sin ellos— y los atrapó.

**Lo que sigue.** La maqueta está completa: el paso 4 del documento 22, §9, es la sesión con la DGIVA y la DGCORENADR sobre estados, perfiles y vistas, con la maqueta a la vista.

**Verificación de cierre.** Batería completa en verde: 1 848 comprobaciones en 52 baterías, 285 de ellas sobre la versión publicada. Revisión a la vista de búsqueda, administración e inicio de administración en escritorio y a 360 px; las tres descargas se abrieron y revisaron.

### 21 de octubre de 2026 · la maqueta del módulo se publica en GitHub Pages (DEC-250)

**Qué cambió.** `publicar_pages.py` copia la maqueta a `docs/administracion/index.html`; queda en https://sedemaoficina.github.io/denuncia-ambiental/administracion/, junto al formulario. La batería 44 exige que la copia sea la maqueta, salvo la liga al modo captura, que en Pages lleva al formulario publicado.

**Por qué así.** Liber la quiere ver desde el teléfono y compartirla para la sesión con las áreas. La copia no se edita: se genera en la cadena, como la del formulario. Modifica DEC-242, que la dejaba sin publicar.

**Verificación de cierre.** Batería completa en verde: 1 849 comprobaciones en 52 baterías, 285 de ellas sobre la versión publicada. La batería 44 detecta una copia publicada que se separe de la maqueta.

### 21 de octubre de 2026 · el tablero se lleva por año; zonas por separado; sin celdas UGA reiteradas (DEC-251)

**Qué cambió.** El tablero y el mapa operativo se filtran por año, además del mes, y el grupo Operación lleva un cuadro de recibidas, en trámite y cerradas por año. «En suelo de conservación o Área Natural Protegida» se partió en tres cifras: suelo de conservación, Área Natural Protegida y Área de Valor Ambiental. Se quitó «Celdas UGA con denuncia reiterada». Cinco denuncias de prueba cerradas pasaron a 2025. Baterías 48 y 49 ajustadas; documento 22 a la versión 0.10.

**Por qué así.** Liber lo pidió para llevar la plataforma año con año y sin fecha de término. Los años se leen de las denuncias, no de una lista escrita en el código, así que el año que llegue aparece solo; la batería 48 lo prueba metiendo una denuncia de 2031. Las de 2025 se recorrieron 52 semanas para caer en el mismo día de la semana y que sus plazos en días hábiles no cambien. La batería 48 se probó metiendo dos errores a propósito —quitar el Área de Valor Ambiental y contar mal las cerradas por año— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 853 comprobaciones en 52 baterías, 285 de ellas sobre la versión publicada.

### 21 de octubre de 2026 · cada coordinación da de alta y de baja a su personal (DEC-252)

**Qué cambió.** Pantalla nueva «Personal» en la maqueta, sólo de coordinación: da de alta a su personal con nombre, área de la que depende, cargo, correo institucional y perfil —captura, atención o coordinación—, y lo da de baja sin borrarlo. Administración ve al personal de las dos direcciones generales. La lista de personal de prueba pasó a ser una sola, con esos datos, y el generador toma de ahí a las personas de atención y de coordinación. Documento 22 a la versión 0.11, con el apartado 3.9 nuevo; SIA-23 actualizado. Batería 53 nueva; la 47 lee la lista nueva.

**Por qué así.** Liber lo pidió para que cada dirección general dé acceso a su gente sin esperar al SIA; él decidió que la coordinación también puede nombrar coordinación, que se pida el correo institucional y que la baja no borre. Una dirección general no puede quedarse sin coordinación activa, porque nadie más podría dar altas en ella. La batería 53 se probó metiendo dos errores a propósito —dejar pasar el alta sin cargo y borrar a la persona al darla de baja— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 872 comprobaciones en 53 baterías, 285 de ellas sobre la versión publicada. La batería 52 buscaba la tabla de plazos por su posición en la pantalla de administración, y la tabla nueva de personal la recorrió; ahora la busca por su nombre.

### 21 de octubre de 2026 · la evidencia del expediente, fácil de revisar (DEC-253)

**Qué cambió.** La sección «Evidencia» del expediente dejó de ser una lista técnica. Ahora es una galería: una miniatura por archivo —«Foto 1», «Video 1», «Documento 1»— que se abre en un visor con el archivo en grande, cuándo se tomó la foto y dónde, contra el lugar de la denuncia, en metros. El peso, la huella y las coordenadas quedan en «Detalles técnicos», plegados. Dos denuncias de prueba suman un video y un documento, y una foto de prueba se tomó lejos del lugar. Documento 22 a la versión 0.12. Batería 54 nueva; la 46 revisa las miniaturas.

**Por qué así.** Liber pidió que el personal la vea como la vería cualquier persona: abrir con un clic, sin leer huellas ni coordenadas. Lo técnico no se quita, porque sostiene la integridad de la prueba (DEC-121); sólo se pliega. El visor es un diálogo nativo del navegador: atrapa el foco, se cierra con Escape y devuelve el foco a la miniatura. Una foto de prueba tomada a unos tres kilómetros del lugar muestra el aviso de revisar si es el mismo sitio. La batería 54 se probó metiendo dos errores a propósito —mostrar las coordenadas a consulta y no llevar el foco al título del visor— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 884 comprobaciones en 54 baterías, 285 de ellas sobre la versión publicada.

### 21 de octubre de 2026 · la evidencia sin datos del sistema; PDF, Word y Excel (DEC-254)

**Qué cambió.** El visor de la evidencia ya no tiene «Detalles técnicos»: de cada archivo muestra su nombre y su tipo, y de las fotos, cuándo y dónde se tomaron. Las clases son ahora foto, video, PDF, Word y Excel, cada una con su dibujo y su nombre en la miniatura. Las denuncias de prueba suman un Word y un Excel. Se retiraron el estilo de la huella y la función que daba el peso, que ya nada usaba. Documento 22 a la versión 0.13. Baterías 54 y 46 ajustadas.

**Por qué así.** Liber insistió en que peso, dimensiones, huella y coordenadas son datos del sistema, no de quien usa la plataforma. La huella se sigue guardando con el archivo (DEC-121): sirve si alguien impugna la prueba, no para revisarla. La batería 54 exige ahora que no aparezcan; se probó metiendo dos errores a propósito —volver a mostrar el peso y quitar la extensión del tipo— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 884 comprobaciones en 54 baterías, 285 de ellas sobre la versión publicada.

### 21 de octubre de 2026 · el pase de diseño de la maqueta va después de la sesión con las áreas (DEC-255)

**Qué cambió.** El documento 22, §9, suma el paso 5: el pase de diseño de la maqueta, pantalla por pantalla, con capturas de antes y después. La construcción pasa a ser el paso 6. Documento 22 a la versión 0.14. Sin cambios en la maqueta ni en el formulario.

**Por qué así.** Liber preguntó si la maqueta ya tenía el diseño final. La identidad gráfica sí, porque viene del formulario validado; el contenido es propuesta hasta la sesión con la DGIVA y la DGCORENADR, y pulir pantallas que pueden cambiar sería trabajo doble. Liber decidió hacer el pase después de la sesión.

**Verificación de cierre.** Batería completa en verde: 1 884 comprobaciones en 54 baterías, 285 de ellas sobre la versión publicada. En la corrida completa, la batería 40 se quedó sin tiempo al recargar la página; corrida sola, dos veces, pasó sus 17 comprobaciones.

### 22 de octubre de 2026 · capturista y directivos (DEC-256)

**Qué cambió.** «Captura · Oficialía de Partes» se volvió «Capturista», uno en la DGIVA y otro en la DGCORENADR, y cada capturista ve sólo lo que esa persona capturó. «Consulta · Oficina de la Secretaría» se llama «Directivos», ve los datos personales de quien denuncia y descarga con ellos, con motivo y bitácora. Se retiró de la maqueta lo que ocultaba los datos personales, porque ya ningún perfil que ve denuncias lo usaba. Documento 22 a la versión 0.15; SIA-23 actualizado. Baterías 44 a 47 y 51 a 54 ajustadas.

**Por qué así.** Lo pidió Liber. Antes de hacerlo se le advirtió que contradecía el documento 22, §7, condición 1, y la recomendación de MA-04; MA-04 es de la Oficina de la Secretaría y queda respondida, y las condiciones del §7 siguen pendientes de la Unidad de Transparencia. Para que se note que cada capturista ve sólo lo suyo, la DGIVA tiene dos capturistas de prueba y una denuncia capturada en la DGIVA se fue por su punto a la DGCORENADR. Se probó metiendo dos errores a propósito —capturista viendo todo lo capturado y directivos sin descarga con datos— y los atraparon las baterías 44 y 52.

**Verificación de cierre.** Batería completa en verde: 1 886 comprobaciones en 54 baterías, 285 de ellas sobre la versión publicada.

### 22 de octubre de 2026 · fuera las UGA, del formulario y del módulo (DEC-257)

**Qué cambió.** El formulario ya no trae la malla de 1 624 celdas UGA, no asigna la celda al punto ni guarda la celda y la versión de la malla. En la maqueta del módulo, el mapa operativo dejó la cuenta por celda UGA y el expediente, la celda. Los generadores de catálogos tratan sólo las colonias. La batería 18 se renombró a `18-colonia-y-cp.py` y comprueba que no quede nada de la malla; la 24 y la 44 también lo vigilan. Documentos 01, 04, 20, 22 (versión 0.16) y LEEME al día; el 09 se regeneró sin los dos campos.

**Por qué así.** Liber no va a usar las UGA. Un dato sin uso no se recaba, y la malla pesaba en el formulario sin servir a nadie. Para la persona que denuncia no cambia nada visible, así que el formulario sigue en la «Versión 37». Se probó metiendo un error a propósito —volver a guardar la celda— y lo atrapó la batería 18.

**Verificación de cierre.** Batería completa en verde: 1 878 comprobaciones en 54 baterías, 281 de ellas sobre la versión publicada.

### 22 de octubre de 2026 · «Limpiar filtros» en la bandeja, el tablero y el mapa (DEC-258)

**Qué cambió.** Las tres pantallas con filtros tienen al final un botón para limpiarlos, siempre visible. En la bandeja se llama «Limpiar filtros y búsqueda» y sustituye al que sólo aparecía con algún filtro puesto; en el mapa también quita el acercamiento a una alcaldía. Al limpiar, el foco vuelve al primer filtro. Baterías 45, 48 y 49 ajustadas; documento 22 a la versión 0.17.

**Por qué así.** Liber no encontraba cómo limpiar los filtros: el botón de la bandeja se escondía cuando no había nada que limpiar, y las otras dos pantallas no tenían. Una sola función sirve a las tres, para que se comporten igual. Se probó metiendo dos errores a propósito —que el mapa no quite el acercamiento y que el foco no vuelva al primer filtro— y los atraparon las baterías 49 y 48.

**Verificación de cierre.** Batería completa en verde: 1 880 comprobaciones en 54 baterías, 281 de ellas sobre la versión publicada.

### 22 de octubre de 2026 · el tablero desagrega las zonas protegidas (DEC-259)

**Qué cambió.** La cifra de zonas protegidas del tablero tiene ahora cinco renglones: suelo de conservación, ANP local, ANP federal, AVA bosque urbano y AVA barranca. Una denuncia de prueba de cascajo se movió a la barranca de Tarango para que haya de las cinco. Batería 48 ajustada; documento 22 a la versión 0.18.

**Por qué así.** Lo pidió Liber. Las cinco se leen de la clase y la categoría que da el cruce del formulario, en un solo catálogo, así que cada denuncia cuenta en una sola y no hay una lista de zonas que se pueda quedar atrás. El punto de la barranca no se escribió a mano: se busca dentro del polígono con el mismo cruce del formulario. Se probó metiendo dos errores a propósito —una categoría mal escrita y una regla que contaba de más— y los atrapó la batería 48.

**Verificación de cierre.** Batería completa en verde: 1 881 comprobaciones en 54 baterías, 281 de ellas sobre la versión publicada.

### 22 de octubre de 2026 · la cuenta, en la esquina de arriba a la derecha (DEC-260)

**Qué cambió.** El encabezado de la maqueta lleva en la esquina derecha la foto de la cuenta; al abrirla se ven nombre, correo, perfil, dirección general, área de la que depende y cargo. Las cuentas de prueba no tienen foto, así que van las iniciales. El personal de prueba suma una persona de directivos y una de administración, para que cada perfil tenga su cuenta. Batería 55 nueva; la 53 ajustada; documento 22 a la versión 0.19.

**Por qué así.** Lo pidió Liber. Los datos salen del personal registrado, el mismo que da de alta cada coordinación, y no de una segunda lista. Primero el botón llevaba también el nombre y no cabía junto al título: en escritorio caía debajo. Quedó sólo la foto en la esquina, con el nombre al abrirla y para el lector de pantalla; la batería 55 vigila que esté en la esquina y no se encime al título. Se probó metiendo dos errores a propósito —que Escape no la cierre y que el panel muestre otro perfil— y los atrapó.

**Verificación de cierre.** Batería completa en verde: 1 888 comprobaciones en 55 baterías, 281 de ellas sobre la versión publicada.

### 22 de octubre de 2026 · en modo captura, el formulario le habla a quien captura: «Versión 38» (DEC-261)

**Qué cambió.** En modo captura, todos los textos de los pasos 1 a 6, del acuse en pantalla y de lo que dice qué sigue hablan de la persona que denuncia en tercera persona, para quien captura. El aviso de privacidad se sustituye por una casilla que marca quien captura: que se le informó a la persona y aceptó, y su protesta de decir verdad. «¿Por qué canal llegó?» pasa a «¿Por qué medio llegó?»; la hora de recepción se escribe en horas y minutos y se lee en palabras en la revisión; el soporte se sube en una zona como la de la evidencia. En línea, el formulario no cambia, salvo una frase de los contactos de la PROFEPA que se volvió neutra. Batería 56 nueva; la 50 ajustada. El formulario dice «Versión 38».

**Por qué así.** Lo pidió Liber: quien captura escribe por otra persona, y el formulario le hablaba como si fuera quien denuncia. Un inventario de los textos encontró unos setenta que había que reescribir. Cada uno pasa por una sola función que elige la voz según el modo, así que el texto en línea queda tal cual en el código. La hora dejó el control del navegador, que agregaba «a. m.» o «p. m.» según la computadora. La batería 56 recorre los seis pasos con cuatro escenarios y busca cualquier «tú»; se probó metiendo dos errores a propósito —un botón con «mi denuncia» y el aviso de privacidad a la vista— y los atrapó.

**Lo que queda.** Informar a la DGIVA de la «Versión 38» con la relación de cambios (DEC-230), y confirmar con la Unidad de Transparencia la casilla de privacidad del modo captura (P-02).

**Verificación de cierre.** Batería completa en verde: 1 899 comprobaciones en 56 baterías, 281 de ellas sobre la versión publicada.

### 10 de diciembre de 2026 · pendiente rescatado del chat «Auditoria F1 Denuncia»

**Por decidir.** La maqueta del módulo de administración todavía dice «canal» (filtro de la bandeja y «Recibidas por canal» en el tablero); en el formulario ya se cambió a «medio» (DEC-261). Falta que Liber diga si se cambia igual en la maqueta.

### 20 de diciembre de 2026 · bloque «auditoría contra las skills actualizadas» (DEC-262)

Liber actualizó sus skills (`reglas-sedema`, `formulario-sia`, `proyecto-sia`, `auditoria-profesional`, `producto-sedema`) y pidió auditar el proyecto contra ellas e implementar lo que hiciera falta. Informe: `documentacion/AUDITORIA-2026-12-20.md`. Sin hallazgos críticos; uno alto (C8-01, corregir un dato después de enviado), cuatro medios, cinco bajos y dos informativos.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Documento 20, versión 1.2: SIA-19 nombra el Estándar de formularios 1.9.1 y la ruta B; nuevas SIA-30 a SIA-33 | Documento | Limpieza de texto y rango de fechas en el servidor (construir 4.9 y 4.10), modo captura por sesión (interfaz 8.10.2) y forma del paquete del SIA (`proyecto-sia`) |
| Documento 22, versión 0.21: MA-14 y MA-15 | Documento | Excepciones del trámite (auditoría C8) y menú lateral estándar (interfaz 8.10), para la sesión con las áreas |
| `documentacion/APRENDIZAJES.md` con cuatro entradas | Documento nuevo | `reglas-sedema` §5. En `documentacion/`, no en `docs/`, que se publica |
| CLAUDE.md: «Skills que aplican» | Documento | `reglas-sedema` §1 |
| `generar_doc10.py` sólo escribe si el contenido cambió | Construcción | Cada corrida de la cadena cambiaba la fecha del documento 10 sin cambiar nada más (A3-01) |

**Lo que queda.** Cuatro puntos «Para decidir» del informe (§8): entrevista de producto para la ficha de nivel A, menú lateral estándar en la maqueta, «solo» sin tilde en pantalla y logotipo. El pendiente del 10 de diciembre sobre «canal» en la maqueta sigue abierto.

**Verificación de cierre.** Sin cambio de pantalla ni de versión del formulario. Batería completa en verde; dos corridas seguidas de la cadena no dejan archivos modificados.

### 20 de diciembre de 2026 · bloque «menú lateral, "solo" y logotipo» (DEC-263, DEC-264)

Liber resolvió los cuatro puntos «Para decidir» de la auditoría del mismo día: «No quiero entrevista de producto ahorita. Sí, incorpora menú lateral. 3, adelante. El logotipo del SEA súbelo como activo sedema».

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Maqueta del módulo con la barra lateral estándar v1.4: grupos Trabajo, Consulta y Sistema; cuenta al pie con «Mi perfil» y «Cerrar sesión»; «Ayuda» en Sistema; sin encabezado ni menú de arriba | Pantalla de la maqueta | DEC-263, que modifica DEC-260 y adelanta en parte DEC-255 |
| `generar_admin.py` mete el logotipo oficial de `activos-sedema` (`insumos/logo-sedema-620.png`) en la barra, en lugar del logotipo del formulario | Construcción | DEC-263 |
| `Logotipo_SEDEMA_SIA_rgb.png` en `SedemaOficina/activos-sedema` (commit `a2bb748`) | Fuera del repositorio | Punto 4 de «Para decidir» |
| «solo» sin tilde en todos los textos del formulario y de la maqueta; «Versión 39 · Validación DGIVA» | Pantalla del formulario | DEC-264; se informa a la DGIVA (DEC-230) |
| Baterías 44 y 55 al día con la barra; la 55 prueba ahora cuenta, sesión, plegado por ancho, Escape y «Menú» en teléfono. La 50 acepta la «Versión 38» o posterior | Pruebas | DEC-263, DEC-264 |
| Documentos 20 (SIA-23), 22 (versión 0.22, MA-15 resuelta), informe de auditoría (§8 y §11), LEEME y APRENDIZAJES | Documento | DEC-263, DEC-264 |

**Advertencia registrada.** DEC-263 contradice DEC-260 (la cuenta en la esquina de arriba) y adelanta parte del pase de diseño que DEC-255 dejó para después de la sesión con las áreas. Liber lo pidió así; el contenido de las pantallas sigue sin pulirse hasta esa sesión.

**Lo que queda.** La entrevista de producto, en espera por decisión de Liber. Informar a la DGIVA de la «Versión 39». El pendiente del 10 de diciembre sobre «canal» en la maqueta sigue abierto.

**Verificación de cierre.** Batería completa en verde: 1 908 comprobaciones en 56 baterías, de ellas 281 sobre la versión publicada. Capturas de la barra a 1700, 1280 (plegada y abierta), 800 y 390 px, sin desborde horizontal.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 1: base común (DEC-265)

Liber pidió pulir la maqueta del módulo «porque no tiene diseño». Contradice DEC-255; se advirtió y quedó como DEC-265: se adelanta el pase de diseño, solo en forma.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Encabezado de cada pantalla fuera de su tarjeta: título grande en guinda y una bajada; función única `encabezado()` en lugar de once copias del título | Pantalla de la maqueta | Jerarquía: el título y lo que hace la pantalla se leen antes que el contenido |
| El título que recibe el foco al cambiar de pantalla ya no muestra anillo | Pantalla de la maqueta | No es un control; el anillo parecía un error |
| Franja de maqueta y «Ver como» en un solo renglón; la nota de «Ver como» entra a la franja. Se retiran `.barra-perfil` y `.nota-simulada` | Pantalla de la maqueta | Los dos son cosa de la maqueta y ocupaban el primer tercio de la pantalla |
| Tarjetas con sombra suave y separación entre ellas; subtítulos de tarjeta más grandes; encabezado de las tablas chicas como el de la bandeja | Pantalla de la maqueta | Base común para los bloques 2 a 6 |
| Documentos 05 (DEC-265), 22 (versión 0.23) y CLAUDE.md | Documento | DEC-265 |

**Verificación de cierre.** Capturas de antes y después de las once pantallas a 1366 y 390 px, sin error en consola. Batería completa en verde.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 2: Inicio (DEC-265)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Cada lista de trabajo es una tarjeta con filete arriba, cifra grande y renglones: folio sin subrayar, estado en píldora neutra, materia y plazo. Se quita la tarjeta que las envolvía | Pantalla de la maqueta | Que la pantalla se entienda a primera vista |
| «Por vencer» y «Vencidas», con algo dentro, llevan filete y cifra en ámbar, con su nombre a la vista; `urgente` en `LISTAS_INICIO` | Pantalla de la maqueta | Lo urgente en ámbar con su palabra (`reglas-sedema`, interfaz §8.3 y §8.10) |
| «· vencido» y «el correo rebotó» pasan del rojo de error a una marca ámbar, también en bandeja y expediente | Pantalla de la maqueta | Son urgencias del trámite, no errores de la persona |

**Verificación de cierre.** Capturas de antes y después a 1366 y 390 px, sin error en consola. Baterías de la maqueta y de código en verde.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 3: Bandeja (DEC-265)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Estado en píldora neutra; filas alternas y azul claro al pasar el puntero; renglones más holgados | Pantalla de la maqueta | Seguir un renglón a lo ancho de once columnas |
| El resumen «Filtros y búsqueda» dice cuántos filtros hay puestos | Pantalla de la maqueta | Con los filtros plegados, que se vea por qué faltan denuncias |
| Las once columnas del bosquejo no se agrupan | — | Son contenido del documento 22, §3.2; se acuerdan en la sesión con las áreas |

**Verificación de cierre.** La tabla no se desborda a 1280, 1366 y 1700 px; en teléfono, fichas en blanco. Baterías de la maqueta y de código en verde.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 4: Expediente (DEC-265)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Encabezado fijo como tarjeta propia, con migas «Bandeja › Expediente», el folio en grande, rótulos en versalitas y el estado en píldora | Pantalla de la maqueta | Folio, estado y plazo a la vista al bajar |
| Las seis secciones, cada una en su tarjeta; títulos e índice salen de `SECCIONES_EXP` y `abreSeccion()`, en lugar de seis títulos escritos a mano | Pantalla de la maqueta | Una sola fuente para títulos e índice |
| Columna derecha con el índice «En este expediente» —botones que llevan a la sección y le pasan el foco, porque la dirección la ocupa la pantalla— y las acciones del perfil; bajo 1024 px, arriba de las secciones | Pantalla de la maqueta | Las acciones ya no empujan la denuncia hacia abajo |

**Verificación de cierre.** Capturas a 1366 y 390 px, sin error en consola. Baterías de la maqueta y de código en verde.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 5: Tablero y mapa (DEC-265)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Tablero: los filtros quedan en su tarjeta; las cuatro cifras y cada indicador son tarjetas sobre el fondo, con filete guinda en las cifras; «Con el plazo vencido», si no es cero, en ámbar (tercer dato de `cifrasTablero`); títulos de grupo con su clase `titulo-grupo` | Pantalla de la maqueta | Que el tablero se lea como tablero y no como documento |
| Mapa: filtros en su tarjeta; el mapa con su leyenda en una tarjeta y las cuentas de al lado como tarjetas | Pantalla de la maqueta | Misma lectura que el tablero |

**Verificación de cierre.** Capturas a 1366 y 390 px, sin error en consola. Baterías de la maqueta y de código en verde.

### 20 de diciembre de 2026 · pase de diseño de la maqueta, bloque 6: el resto de las pantallas (DEC-265)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Captura, Búsqueda, Personal, Administración e Inicio de administración: cada apartado en su tarjeta, en lugar de una tarjeta larga con subtítulos | Pantalla de la maqueta | Jerarquía y lectura por partes |
| Botón principal en guinda lleno (`boton-principal`): «Abrir el formulario en modo captura», «Abrir el expediente», «Dar de alta». «Abrir el formulario» sale de la tarjeta, junto al encabezado | Pantalla de la maqueta | Color por consecuencia (`reglas-sedema`, interfaz §8.3) |
| Botones, vistas de la bandeja, campos y «Ver como» miden 44 px de alto | Pantalla de la maqueta | Objetivo táctil de 44 px (`reglas-sedema` §4) |

**Lo que queda.** El pase fue solo de forma: lo que cambie en la sesión con la DGIVA y la DGCORENADR se retoca después (DEC-265).

**Verificación de cierre.** Capturas de antes y después de las once pantallas a 1366 y 390 px, en `diseno-admin/` de la carpeta del proyecto. La bandeja no se desborda a 1280, 1366 y 1700 px. Batería completa en verde.

### 21 de diciembre de 2026 · pase de diseño de la maqueta: los datos dentro de las tarjetas (DEC-265)

Liber señaló que la ficha de la sección «Denuncia» del expediente seguía sin diseño: etiquetas y valores sueltos, con subtítulos en gris.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| En tarjetas y secciones, cada par etiqueta–valor es un renglón con separador de borde a borde; etiqueta en gris sin negritas, valor en negro | Pantalla de la maqueta | Que el ojo siga el renglón en fichas largas |
| Los grupos del expediente («Cómo llegó», «Qué se denuncia», «Dónde ocurre»…) abren con un rótulo en versalitas, dorado legible, y un filete dorado hasta el borde | Pantalla de la maqueta | Que se vea dónde empieza cada parte |
| En teléfono, la etiqueta arriba y el valor pegado debajo, con un solo separador por dato | Pantalla de la maqueta | Una columna |

**Verificación de cierre.** Capturas del expediente, Administración y Mi perfil a 1366 y 390 px, sin error en consola. Baterías de la maqueta y de código en verde.

### 21 de diciembre de 2026 · expediente ordenado por lo que revisa el personal (DEC-266)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| «Dónde ocurre» pasa de Denuncia a Ubicación: mapa y datos a dos columnas (una sola bajo 1200 px); debajo, «Lo que agregó el sistema» sin repetir coordenadas, alcaldía del punto, tipo de zona ni área | Pantalla de la maqueta | El lugar se revisaba en dos sitios |
| «Pruebas» pasa a Evidencia: «Fotos y videos» en miniaturas, «Documentos» en renglones con su ícono, el soporte de la captura clicable (`abreSoporte`) y «Otras pruebas que ofrece». El visor sale de la sección | Pantalla de la maqueta | Los archivos se nombraban en Denuncia sin poder abrirse |
| Hechos denunciados en recuadro; materia y alcaldía en el encabezado fijo | Pantalla de la maqueta | Lo primero que necesita quien atiende |
| Batería 46: cada bloque del acuse, en su sección | Pruebas | DEC-266 |

**Verificación de cierre.** Capturas a 1366 px de un expediente en línea y de uno capturado con soporte y documentos; visor del soporte abierto; sin error en consola. Batería completa en verde.

### 21 de diciembre de 2026 · claves de pendientes en la maqueta (DEC-267)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Interruptor «Mostrar pendientes» en la franja, apagado de inicio y recordado en el navegador | Pantalla de la maqueta | Que Liber resuelva los pendientes recorriendo la maqueta |
| Tabla `CLAVES` con 28 claves: por pantalla (en su encabezado), por sección del expediente y por lista de Inicio; cada una enlaza a `#p-CLAVE` del tablero | Pantalla de la maqueta | Una sola tabla, sin copiar textos del tablero |
| Tablero «Control del proyecto»: `abrePendiente()` y entrada directa con `#p-CLAVE` | Tablero | Que la clave lleve al pendiente, no a la portada |
| Claves resueltas tachadas (lista `RESUELTAS`, copiada de las marcas del tablero a pedido de Liber) | Pantalla de la maqueta | Liber: «cosas que vaya resolviendo deben marcarse como resueltas, quizás tachadas» |
| Batería 57: ocultas de inicio, interruptor, enlaces, claves documentadas entradas con pieza y resueltas tachadas | Pruebas | DEC-267 |

**Verificación de cierre.** Capturas de Inicio y del expediente con las claves encendidas a 1440 px, sin error en consola; el tablero abre y resalta `#p-MA-13` y `#p-CP-3`. Batería completa en verde.

### 24 de diciembre de 2026 · orden del proyecto (DEC-268)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `CLAUDE.md` y `README.md`: la fuente es `main`, el tablero vigente es «Control del proyecto», un solo hilo construye y otro revisa | Documentos | Los documentos del proyecto en claude.ai estaban atrasados y había dos tableros |
| Entra el documento 23, borrador del aviso de privacidad, con su estado | Documentos | Sólo existía fuera del repositorio |

**Verificación de cierre.** Batería completa en verde. Sin cambio en pantalla: el formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · alcance del módulo y espera de la Dirección Jurídica (DEC-269)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Documentos 05 y 22 (versión 0.24): MA-03 y MA-05 respondidas, como propuesta para la sesión con las áreas | Documentos | Respuesta de Liber Saltijeral |
| «Plásticos de un solo uso» conserva el hueco visible hasta que responda la Dirección Jurídica | Ninguno en pantalla | Decisión de Liber Saltijeral |
| Documento 02, RN-23: sale el pendiente de OBS-0016 | Documentos | Lo había resuelto DEC-222 |

**Verificación de cierre.** Batería completa en verde. Sin cambio en pantalla: el formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · turnado entre áreas y pasos permitidos en la maqueta (DEC-270)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Turnos por denuncia: por recibir, recibida, enviada o devuelta con motivo; vista para conocimiento; sólo consulta para quien envió; decisión de la Oficina de la Secretaría si las dos devuelven | Pantalla de la maqueta | La denuncia returnada desaparecía para quien la envió, y nadie confirmaba que la recibió |
| `ACCIONES` pasa a ser la tabla de pasos permitidos: se ofrecen según estado y perfil, validan sus datos y se ejecutan en la memoria de la página. Sale «Cambiar el estado» | Pantalla de la maqueta | Se podía saltar de cualquier estado a cualquier otro |
| «Por notificar» reúne todo cierre sin aviso y lo rebotado; cinco días para remitir; días de cada área, que suman el plazo total | Pantalla de la maqueta | Había cierres que nadie avisaba |
| Inicio en Pendientes y Seguimiento; vistas «Por recibir», «Por resolver» y «Compartidas entre las dos áreas» | Pantalla de la maqueta | Doce de las veinticuatro abiertas de la DGIVA no salían en ninguna lista |
| El alto del encabezado fijo se mide al momento (M1); Ubicación, por origen del dato (M3); relatos, referencias, pruebas y giros por materia (M8) | Pantalla y datos de prueba | Revisión independiente del 24 de diciembre |
| Batería 58, nueva: recorrido desde las dos direcciones generales. Las 44 a 48 y la 52 se ajustan a las reglas nuevas | Pruebas | DEC-270 |
| Documento 22, versión 0.25: tabla de pasos, reglas del turnado y MA-16 a MA-18 | Documentos | Propuesta para la sesión con las áreas |

**Verificación de cierre.** Capturas de Inicio y de expedientes por recibir, por resolver y en sólo consulta, a 1280 y 390 px. Batería completa en verde. El formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · revisión independiente de la maqueta (DEC-271)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| El soporte de la captura no se abre en sólo consulta | Pantalla de la maqueta | El escrito original puede traer los datos de quien denuncia |
| `deshaceUltimoPaso` quita el aviso al regresar; `campoPasada` valida cada fecha contra el paso del que depende; se guarda la fecha de la resolución | Pantalla de la maqueta | Se podía cerrar sin avisar del resultado nuevo y registrar fechas en desorden |
| «Retirar el envío»; acumular sólo a un expediente abierto de la misma área; sólo la Oficina de la Secretaría decide, con aviso al entrar | Pantalla de la maqueta | Revisión independiente; propuesta para las áreas |
| «Nuevas» pasa a Seguimiento para atención; folios de Inicio de 44 px | Pantalla de la maqueta | Atención no turna, y los folios medían 22 px |
| Dos denuncias de la DGIVA pasan a análisis vencido | Datos de prueba | Tres de las cuatro vencidas eran de la DGCORENADR |
| Batería 58: un apartado más, con los ocho casos | Pruebas | DEC-271 |

**Verificación de cierre.** Batería completa en verde. El formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · archivos en sólo consulta (DEC-272)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Evidencia, en sólo consulta, dice cuántos archivos hay y no los abre; `abreArchivo` lo revisa también | Pantalla de la maqueta | Pueden traer los datos de quien denuncia; segunda revisión independiente |
| Batería 58: el caso del soporte cubre todos los archivos | Pruebas | DEC-272 |

**Verificación de cierre.** Batería completa en verde. El formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · publicar sin preguntar (DEC-273)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `CLAUDE.md`, «Cómo se trabaja», punto 7: lo probado y revisado se une y se publica sin pedir visto bueno | Documentos | Instrucción permanente de Liber Saltijeral |

**Verificación de cierre.** Batería 36 en verde. Sin cambio en pantalla: el formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · las pantallas del SIGO en la maqueta (DEC-274)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Barra lateral v1.6, con «Avisos», «Pendientes» y «Seguimiento» y sus números; la maqueta abre en la coordinación de la DGIVA | Maqueta | Instrucción de Liber Saltijeral |
| Pantallas «Avisos», «Pendientes» y «Seguimiento» | Maqueta | Ídem |
| Expediente: acciones arriba, en «Te toca»; siete etapas y ruta del turno | Maqueta | Las acciones quedaban al lado y no se veían |
| «Personal»: estructura fija del SIGO, alta con invitación, baja con motivo | Maqueta | Ídem |
| «Te toca» y «Pendientes» coinciden en todos los perfiles; lista nueva «Por remitir, resolver o concluir» | Maqueta | Revisión independiente: seis denuncias decían «Te toca» y no estaban en ninguna lista |
| Tras una baja, la denuncia le toca a la coordinación, para reasignarla | Maqueta | Ídem: quedaban sin nadie que las siguiera |
| La asignación y los avisos van por correo institucional, no por nombre | Maqueta y generador | Ídem: el aviso llegaba a dos personas del mismo nombre |
| Los botones de un clic dicen debajo a quién avisan; al retirar un envío, la otra área ya no lee el motivo | Maqueta | Ídem |
| Documento 22, versión 0.28: tabla de avisos por paso y MA-19 a MA-22 | Documentos | DEC-274 |
| Batería 59 nueva; 53 rehecha; 44, 46, 55 y 58 al día con los botones y la barra | Pruebas | DEC-274 |

**Verificación de cierre.** Batería completa en verde y capturas revisadas en escritorio y teléfono. El formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · calendario, papeleta y mensajes en la maqueta (DEC-275)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Calendario de días inhábiles de 2026, con su fuente; se cambia en Administración y recalcula los plazos; fecha límite en Pendientes y en el expediente | Maqueta y generador | Instrucción de Liber Saltijeral; MA-11 |
| Papeleta de turno en media carta, sin datos de quien denuncia | Maqueta | Ídem |
| Mensajes entre las dos coordinaciones y lista «Mensajes por contestar» | Maqueta | Ídem |
| Quien cambia de unidad o de dirección general conserva su cuenta; «Devolver» recupera el rojo | Maqueta | Segunda revisión independiente |
| Al abrir una denuncia desde una lista larga, el expediente empieza por arriba | Maqueta | Se vio en una captura |
| Documento 22, versión 0.29; MA-11 al día y MA-23 | Documentos | DEC-275 |
| Batería 60 nueva; `inhabiles.py`, con los días copiados de la fuente, para que las pruebas cuenten aparte de la maqueta | Pruebas | DEC-275 |

**Verificación de cierre.** Batería completa en verde y capturas revisadas. El formulario sigue en «Versión 39».

### 24 de diciembre de 2026 · el formulario ciudadano sobre el Estándar de formularios (DEC-276)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Hojas, tipografías, iconos y diez módulos del Estándar de formularios 1.9.5, fijados en `construccion/terceros/` e incrustados con `traer_estandar.py` | Pantalla y construcción | Instrucción de Liber Saltijeral |
| Botones, opciones, listas con búsqueda, campos, avisos, ventanas, barra de pasos, archivos, revisión y acuse en pantalla con el marcado del estándar | Pantalla del formulario | Ídem |
| El avance guardado, sin datos personales; sin «(opcional)»; revisión abierta con un «Editar» por bloque | Comportamiento validado | Aprobado por Liber Saltijeral; se informa a la DGIVA (DEC-230) |
| Sin código ni estilos en línea; política de seguridad con huellas en la versión publicada (`sello_csp.py`); Leaflet y tipografías dentro del archivo | Seguridad | FRM-77 y reglas de seguridad del estándar |
| `generar_admin.py`: lee los bloques de la revisión con sus nombres nuevos; el soporte de una captura aparece en «Pruebas» | Maqueta | La revisión cambió de marcado |
| Batería 61 nueva; 08 y 16 rehechas para la revisión abierta; las demás, al día con los nombres de las piezas | Pruebas | DEC-276 |
| Documento 20, versión 1.3: SIA-19 avanza y SIA-34 nueva | Documentos | Lo que solo puede poner el servidor |

**Verificación de cierre.** Batería completa en verde. axe-core en todas las pantallas, a 320 y 1280 px, sin hallazgos; sin desplazamiento horizontal a 320, 390, 768 y 1280 px; capturas revisadas en teléfono y escritorio. Todo por emulación en Chromium: falta probar en iPhone y Android físicos, Safari, Firefox y con lector de pantalla. El formulario pasa a «Versión 40».

### 24 de diciembre de 2026 · citas de la ley de datos personales (DEC-277)

La ley de datos personales de la Ciudad que citaban los documentos quedó abrogada el 13 de julio de 2026 por otra del mismo nombre. Se corrigieron los documentos 03 (apartado 7), 05 (P-02), 08 (renglón 09) y 23 (hueco 2). Lo que decían antes está en DEC-277. Las entradas anteriores de esta bitácora no se reescriben: la del 20 de octubre que da por derogado el artículo 15 y remite al 64 se lee con esta corrección.

El formulario no cambia de versión. Su aviso nombra la ley sin fecha y cita el artículo 15 para las transferencias; lo confirma la Unidad de Transparencia, con P-02.

### 24 de diciembre de 2026 · qué no se guarda en el avance, dicho con exactitud (DEC-278)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Aviso de avance guardado, franja de la portada, pantalla de límite de envíos y pregunta frecuente: «sin tu nombre, contacto ni domicilio» en lugar de «sin datos personales» | Pantalla del formulario | El lugar y los hechos sí se guardan y pueden ser datos personales |
| Batería 61: ningún texto promete que el avance va sin datos personales | Pruebas | DEC-278 |

**Verificación de cierre.** Batería completa en verde. El formulario pasa a «Versión 41».

### 25 de diciembre de 2026 · el menú de pruebas del estándar en la maqueta (DEC-279)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| `menu-de-pruebas` 1.3 del estándar, fijado en `construccion/terceros/`, en lugar de la barra «Ver como» y «Mostrar pendientes» | Maqueta | Instrucción de Liber Saltijeral |
| 37 pantallas, 17 casos y dos recorridos, en el bloque «SOLO PRUEBAS» del final de la maqueta | Maqueta | El estándar pide que toda pantalla y toda etapa se puedan abrir sin preguntar cómo |
| La barra lateral y el encabezado del expediente dejan libre lo que mide la barra (`--sb-arriba`, como en la barra lateral v1.6) | Maqueta | Que nada quede tapado |
| `generar_admin.py` incrusta el menú y revisa su huella; `publicar_pages.py` exige el aviso `entorno-pruebas` | Construcción | La copia no se edita |
| Batería 62 nueva; 44, 45, 51, 52, 55 y 57 a 60, al día con el menú | Pruebas | DEC-279 |
| Documento 22, versión 0.30 | Documentos | DEC-279 |

**Verificación de cierre.** Batería completa en verde y capturas revisadas en escritorio y teléfono. El formulario no cambia.

### 25 de diciembre de 2026 · la barra de pasos con el estilo del SIGO (DEC-280)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Estándar de formularios 1.9.7 en `construccion/terceros/`, en lugar de la 1.9.5 | Pantalla y construcción | Instrucción de Liber Saltijeral; el estilo entró primero al estándar |
| `barra()`: estado escrito bajo cada título y en el nombre del botón; los pasos completos siguen «Hecho» al regresar (`pasoAlcanzado`) | Pantalla del formulario | Ídem |
| `faltantesDelPaso()` sale de `valida()`: «Continuar» y la barra usan la misma regla | Código | Una sola fuente para decir si un paso está completo |
| Ventanas al centro en teléfono | Pantalla del formulario y de la maqueta | Viene en la 1.9.6 del estándar |
| Aviso de privacidad: las palabras largas se parten y la ventana no se desplaza de lado desde 320 px | Pantalla del formulario | Hallazgo de la revisión independiente |
| Batería 63 nueva; la 12, rehecha: el verde en la barra dice «hecho», con palomita y palabra | Pruebas | DEC-280 modifica DEC-95 |

**Verificación de cierre.** Batería completa en verde. axe-core sin hallazgos en el paso 3 a 320, 390, 768 y 1280 px, y sin desplazamiento horizontal. Todo por emulación en Chromium: falta probar en iPhone y Android físicos, Safari, Firefox y con lector de pantalla. El formulario pasa a «Versión 42».

### 26 de diciembre de 2026 · lugar de los plásticos en la base histórica

Corrección de un dato en el documento 17: «Plásticos de un solo uso» ocupa el quinto lugar en volumen, no el cuarto, según la tabla del propio documento (impacto ambiental 620, emisiones 356, AVA 307, arbolado 300, plásticos 202). Lo encontró la segunda lectura de los oficios de cierre de la fase 1, que repetían el error. Ninguna decisión ni pantalla cambia. El 29 de diciembre de 2026 se hizo la misma corrección en el documento 02. El renglón de DEC-109 (documento 05) y la entrada de su fecha en esta bitácora se conservan como se escribieron.

**29 de diciembre de 2026, las citas por materia no se ven.** La lectura de la nota y los oficios encontró que varios documentos decían que el formulario muestra el fundamento de cada materia. Desde DEC-119 no lo hace: el dato `norma` vive en el catálogo `MATERIAS`, previsto para el expediente, y ni la pantalla ni el acuse lo leen. Se precisaron los documentos 02, 03, 05 (DEC-269 y DEC-285) y CLAUDE.md, y el criterio 1 de la fase 1 nombra también las cinco materias de DEC-285, porque pide las diecinueve verificadas. El formulario no cambia.

### 26 de diciembre de 2026 · el formulario en Firefox y Safari (DEC-281)

| Cambio | Naturaleza | Motivo |
|---|---|---|
| Opciones de colonia y de autoridad con `tabindex="-1"` | Pantalla del formulario | En WebKit con toque no se elegía nada: la acción se escucha en el documento y el motor no convertía el toque en clic |
| Las dos listas con `tabindex="-1"` | Pantalla del formulario | Hallazgo de la revisión independiente: con la lista abierta, Tab caía en ella y el foco se perdía. Con `data-presion`, su barra se arrastra sin cerrarla |
| Fecha vacía: se oculta con `-webkit-text-fill-color`, no con `color` | Pantalla del formulario | Firefox pinta el icono del calendario con el color del texto y lo desaparecía |
| El PDF del acuse sigue disponible 60 segundos, antes 4 | Código | Safari en iPhone pregunta antes de descargar. Preventivo |
| Batería 64 nueva: recorre el formulario en Firefox y WebKit; la 33 comprueba el relleno del texto de la fecha y no su color | Pruebas | DEC-281 |

**Verificación de cierre.** Además de la batería completa en Chromium, las baterías del formulario se corrieron una vez en Firefox y en WebKit. Lo que falló ahí fue de la prueba y no del formulario: la 04 mide 7.9999 px donde espera 8; la 28 mide como cortadas etiquetas que se ven completas; la 26 y la 61 buscan el texto de los mensajes de Chromium. Falta probar en iPhone y Android físicos y con lector de pantalla. El formulario pasa a «Versión 43».

### 26 de diciembre de 2026 · la maqueta suma resumen por correo, acceso, reportes y unidades (DEC-282)

**Propósito.** Completar en la maqueta del módulo lo que faltaba de la propuesta aprobada por Liber el 24 de diciembre.

| Cambio | Dónde | Por qué |
|---|---|---|
| «Resumen de la mañana»: vista previa del correo diario | Maqueta; documento 22, §3.10 | Que lo pendiente llegue sin un correo por cada paso |
| «Inicia sesión», «¿Olvidaste tu contraseña?» y «Crea tu contraseña» | Maqueta; documento 22, §3.11 | Las invitaciones ya hablaban de un código y no había dónde usarlo |
| «Reportar un problema», en Ayuda, y «Problemas reportados», de administración | Maqueta; documento 22, §3.12 | Que lo que falla en la operación llegue a quien lo corrige |
| «Por unidad» | Maqueta; documento 22, §3.13 | Que la coordinación vea dónde se atrasa |
| Las pantallas nuevas y cuatro casos entran al menú de pruebas; el aviso de un paso deshecho se quita | Maqueta | DEC-279; hallazgo de la revisión anterior |
| Batería 65 nueva; la 44, la 55 y la 62, ajustadas | Pruebas | «Iniciar sesión» ahora abre una pantalla |

**De paso, para otro bloque.** Falta la dirección de soporte del SIA que recibe los avisos de quien no puede seguir trabajando; en la maqueta, que es pública, no se pone.

Lo de Firefox y Safari se atendió en la entrada siguiente.

### 26 de diciembre de 2026 · la maqueta en Firefox y Safari (sin decisión nueva)

**Propósito.** Correr en Firefox y en WebKit, el motor de Safari, las baterías de la maqueta y saber si lo que fallaba ahí era la pantalla o la prueba.

| Cambio | Naturaleza | Motivo |
|---|---|---|
| El menú lateral no se abre solo si el ratón ya quedó fuera de él | Pantalla, solo en Safari (batería 58) | Safari avisa tarde que el ratón salió. Si entraba mientras el menú se contraía, a veces se abría encima del expediente y tapaba sus botones |
| La 53 lee el nombre de la cuenta aunque el menú esté contraído | Prueba | WebKit no da el texto visible de lo que está oculto; el nombre era el correcto |
| La 59 espera entre cambios de dirección en sus recorridos al azar | Prueba | Safari admite 200 cambios seguidos y luego los ignora unos segundos; nadie los hace a mano |
| La 60 cuenta las hojas de la papeleta solo en Chromium | Prueba | Solo ahí se puede armar el PDF desde la prueba. Falta ver la papeleta impresa desde Firefox y Safari |
| La 62 abre la página sin menú de pruebas desde un archivo propio | Prueba | Firefox no deja sustituir un archivo local al vuelo, y la prueba veía la página completa |
| La 55 imita la salida tardía del ratón y comprueba que, si siguió hacia adentro, el menú sí se abre | Prueba | Que el arreglo del menú lateral se compruebe siempre, también en Chromium |

**De paso, para otro bloque.** El arreglo del menú lateral conviene llevarlo al estándar `barra-lateral` del SIA, de donde se tomó la apertura con el ratón.

### 29 de diciembre de 2026 · «Versión 44»: lo escondido no se envía (DEC-283, DEC-285 a DEC-289)

**Propósito.** Corregir en el formulario lo que encontraron la auditoría y las pruebas en navegadores del 29 de diciembre, antes de cerrar la fase 1.

| Cambio | Dónde | Por qué |
|---|---|---|
| `aplica`, `dato` y `armaDenuncia`: una sola regla decide qué respuestas cuentan; la usan la revisión, el acuse, el avance y el envío | Formulario | Al pasar a anónima, el nombre y el domicilio seguían en los datos; otras preguntas borraban lo escrito |
| Desaparecen `limpiaResponsable`, `avisoFecha` y los borrados al cambiar de respuesta | Formulario; `generar_admin.py` | Los sustituye la regla anterior |
| Renglones del comprobante, a quién preguntar según el área y fecha en palabras | Formulario | Se nombraba una Jefatura que la DGCORENADR no tiene |
| Fechas futuras o imposibles, rechazadas con el día de la Ciudad | Formulario | Solo se avisaba, y con el reloj del equipo |
| Fotos reescritas, o sin sus datos ocultos si no abren, nombre neutro en la anónima, archivos vacíos y fotos dañadas | Formulario | Una foto chica entraba con su lugar y su equipo |
| Pregunta al cerrar sin acuse; letras de otras lenguas en el PDF | Formulario | El folio y la clave no se reponen |
| Estándar de formularios 1.10.2 en lugar de 1.9.7 | `construccion/terceros/` | Una opción larga ensanchaba la página en Safari |
| Autoridades sin medios confirmados, solo con su nombre | Formulario | DEC-289 |
| Documentos 15 y 20 | Documentos | DEC-287; tareas SIA-35 y SIA-36 nuevas |
| Batería 67 nueva; 14, 15, 19, 20, 31, 32, 56, 61 y 64, ajustadas | Pruebas | Las que esperaban que lo escondido se borrara comprueban ahora que no cuenta |

**De paso, para otro bloque.** En la captura, nada impide que la fecha de los hechos sea posterior a la de recepción.

### 29 de diciembre de 2026 · Maqueta 0.33: correcciones antes de la sesión (DEC-284)

**Propósito.** Corregir en la maqueta del módulo lo que se notaría en la sesión con las áreas y proteger género y edad en el tablero.

| Cambio | Dónde | Por qué |
|---|---|---|
| `protege` decide qué cifras de género y edad no se muestran; salen de `CORTE`, fijo, y solo sin filtros | Maqueta, tablero y su descarga | Se deducían restando, con filtros, o returnando una denuncia y retirando el envío |
| `abreFolio` lista las coincidencias y solo abre si hay una | Maqueta, búsqueda | Abría la primera sin avisar |
| `actuacionesVigentes`: los conteos del tablero dejan fuera los pasos regresados | Maqueta, tablero y unidades | Una remitida que se regresó seguía contando |
| `enLaCiudad` usa el cruce del formulario, que copia `generar_admin.py` | Maqueta, turnar | Aceptaba un punto en Naucalpan |
| Mismo mensaje para un folio ajeno y uno inexistente; expediente a 320 px | Maqueta, expediente | Confirmaba que la denuncia existe; se salía 9 px |
| `RESUELTAS`: MA-01, MA-02, MA-06, MA-14 y CP-5 salen tachadas; la pantalla de captura dice que lo de 2024 a 2026 se migra. P-08 no entra: ninguna pieza de la maqueta lleva esa clave | Maqueta, claves y captura | Resueltas en el tablero (DEC-288, DEC-289) |
| `generar_admin.py` da a los archivos y al soporte de una anónima el nombre neutro del formulario | Denuncias de prueba | El acuse y el expediente decían nombres distintos |
| Batería 66 nueva; 46, 48, 51, 52 y 59, ajustadas a los textos nuevos | Pruebas | Prueba todos los repartos posibles de hasta 20 personas |
| Documento 22, versión 0.33 | Documentos | DEC-284; MA-01, MA-02, MA-06 y MA-14, respondidas (DEC-288, DEC-289) |

**De paso, para otro bloque.** Registrar una visita que no se practicó espera a la sesión con las áreas. Siguen pendientes, del menú lateral estándar, el foco en enlaces ocultos y los nombres largos cortados.

### 29 de diciembre de 2026 · Modo revisión apagado y nombres fuera de los archivos (DEC-290)

**Propósito.** Retirar del formulario publicado el modo con que la DGIVA dejó sus observaciones y quitar nombres de personas de los archivos públicos, sin perder ninguna observación.

| Cambio | Dónde | Por qué |
|---|---|---|
| Se retira el panel «Observar», con sus estilos, acciones y el permiso para llamar a la hoja de Google | Formulario | La revisión terminó; adelanta parte de SIA-18 |
| Quien revisó aparece por su área | `construir-excel-validacion.py` y el Excel que genera | El repositorio es público |
| Propiedades del PDF con la Secretaría como autora | `insumos/`, ficha vigente | Traía el nombre de una persona; la página se ve y se lee igual |
| La batería 26 comprueba que el modo siga apagado; conserva la simulación del Apps Script | Pruebas | Un cambio posterior podría traerlo de vuelta |

**Verificación de cierre.** Batería completa en verde: 2 246 comprobaciones en 67 baterías, 281 de ellas sobre la versión publicada. Las siete pantallas se compararon con las de la versión anterior, en teléfono y en computadora: mismo texto y misma imagen. El PDF y el Excel se compararon con los anteriores: solo cambian los nombres y las propiedades.
