# Aprendizajes · Formulario de Denuncia Ambiental

Registro de lo que costó una vuelta y podría volverse regla de las skills (`reglas-sedema` §5). Se cosecha al decir «está listo para lanzar». Va en `documentacion/` y no en `docs/`, porque `docs/` es lo que publica GitHub Pages.

## 2026-12-20 · El generador del documento 10 cambiaba la fecha aunque nada hubiera cambiado
- **Qué pasó:** en la auditoría del 20 de diciembre, correr la cadena completa sin tocar nada dejó modificado el documento 10: sólo cambió el renglón «Versión: 2.0 · 20 de diciembre de 2026». Cada corrida producía un cambio sin contenido que había que descartar a mano o que se colaba en un commit.
- **Regla propuesta:** un generador de documentos no reescribe el archivo si su contenido no cambió; la fecha del documento sale del cambio (o de la decisión que lo motivó), no del reloj.
- **Skill destino:** reglas-sedema → references/construir.md, sección 5 (textos, comentarios y documentación).
- **Tipo:** regla nueva.
- **Estado:** pendiente. En el proyecto, corregido en `construccion/generar_doc10.py` (DEC-262).

## 2026-12-20 · La revisión automática de encimados contó lo que está dentro de un desplegable cerrado
- **Qué pasó:** el guion de la regla 22 de `auditoria-profesional` (desborde, encimados, texto aplastado) reportó en la bandeja de la maqueta, a 390 px, filtros encimados sobre los folios. La captura mostró que los filtros estaban dentro de «Filtros y búsqueda», un `<details>` cerrado: Chromium les calcula caja y `offsetParent` aunque no se vean.
- **Regla propuesta:** la revisión automática de pantallas sólo cuenta elementos que pasan `checkVisibility()` (que excluye el contenido de un `<details>` cerrado y lo oculto por `content-visibility`), y todo encimado se confirma con captura antes de reportarse.
- **Skill destino:** auditoria-profesional → SKILL.md, regla 22.
- **Tipo:** corrige una existente (la 22).
- **Estado:** pendiente.

## 2026-12-20 · Un modo interno se activa desde la dirección de la página pública
- **Qué pasó:** el modo captura por personal (DEC-248) se abre con `?modo=captura` en la dirección del formulario público. En la maqueta es correcto, porque no hay cuentas; pero no estaba anotado como tarea del servidor, y en el sistema cualquiera podría abrir la captura con sólo editar la dirección. La regla 8.10.2 de `reglas-sedema` lo dice para el perfil del menú, no para un modo de una pantalla.
- **Regla propuesta:** ningún perfil ni modo interno (captura, revisión, administración) se activa desde la dirección en el sistema; si el prototipo lo hace así, se anota desde ese día como tarea del servidor.
- **Skill destino:** reglas-sedema → references/interfaz.md, §8.10 punto 2 (ampliarlo de «perfil» a «perfil o modo»), o §8.5.
- **Tipo:** corrige una existente.
- **Estado:** pendiente. En el proyecto, anotado como SIA-32 (DEC-262).

## 2026-12-20 · Las skills mandan los documentos del proyecto a `docs/`, que aquí es la carpeta publicada
- **Qué pasó:** `proyecto-sia` (paso 7) y `reglas-sedema` (aprendizajes) piden `docs/APRENDIZAJES.md`, `docs/DECISIONES-SIA.md` y `docs/FICHA.md`. En este proyecto `docs/` es lo que GitHub Pages publica: seguir la regla al pie de la letra habría puesto en internet el registro interno.
- **Regla propuesta:** los documentos internos van en la carpeta de documentación del proyecto; si `docs/` se publica (GitHub Pages u otro), nunca ahí.
- **Skill destino:** proyecto-sia → SKILL.md, «Al empezar un proyecto», y reglas-sedema → references/aprendizajes.md, «El archivo».
- **Tipo:** corrige una existente.
- **Estado:** pendiente.

## 2026-12-20 · Al adoptar la barra lateral, una tabla que cabía dejó de caber
- **Qué pasó:** al poner la barra lateral estándar en la maqueta del módulo (DEC-263), la bandeja de once columnas dejó de caber a 1280 px: la barra plegada ocupa 72 px y el relleno lateral de `.contenido` del estándar (40 px por lado) se sumó al margen que ya daba el contenedor del proyecto. La batería 45 lo detectó (de 19 a 40 px de más). Se quitó el relleno lateral de `.contenido` y la franja de maqueta y «Ver como» pasaron al mismo contenedor que la pantalla.
- **Regla propuesta:** al adoptar la barra lateral en un sistema que ya existe, el contenido pierde el ancho de la barra plegada; se revisan a 1280 px las tablas y rejillas anchas, y el relleno de `.contenido` no se suma al del contenedor propio: lo da uno de los dos.
- **Skill destino:** estándar `barra-lateral` (ESTANDAR.md, «Adopción en un sistema existente») y reglas-sedema → references/interfaz.md §8.10.
- **Tipo:** regla nueva.
- **Estado:** pendiente. En el proyecto, corregido en la maqueta (DEC-263).
