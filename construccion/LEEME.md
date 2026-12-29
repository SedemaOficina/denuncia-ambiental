# Cadena de construcción del artefacto

El archivo del que todo depende es **uno solo**: `prototipo/prototipo-denuncia-ambiental-sedema.html`. Se abre con doble clic, no necesita servidor y es la única versión que se edita.

De ahí sale una **segunda versión, la que se publica en línea** para que la Dirección General pueda abrirla desde un enlace sin instalar nada. Esa versión no se edita a mano nunca: se genera. Lo que hay en esta carpeta es lo que la genera y lo que la comprueba.

## Por qué hacen falta dos versiones

El entorno donde se publica el artefacto **bloquea todo recurso externo**. El prototipo local usa Leaflet para el mapa, con un mapa base en línea, y un servicio de geocodificación para ubicar la dirección; ni el mapa base ni la búsqueda llegan ahí. La versión publicada sustituye el mapa por un dibujo vectorial hecho con las capas del propio Sistema de Información Ambiental —contorno de la Ciudad, límites de alcaldía, polígonos de zona— y retira el botón que necesita el servicio de geocodificación.

**Lo que no cambia entre las dos versiones son las preguntas, las reglas ni la validación.** Si cambiaran, el artefacto dejaría de servir para validar el formulario.

## Qué hay aquí

| Archivo | Qué hace |
|---|---|
| `construir.py` | Transforma el archivo local en la versión publicable |
| `mapa_svg.js` | El mapa vectorial que sustituye a Leaflet. Se inyecta al final, de modo que **sus definiciones sobrescriben a las del prototipo** |
| `traer_estandar.py` | Mete en el prototipo, entre marcas `data-tercero`, el Estándar de formularios del SIA y Leaflet desde sus copias de `terceros/`. Se corre solo al cambiar de versión alguno de los dos (DEC-276) |
| `sello_csp.py` | Sella la versión publicada: calcula la huella de cada guion y hoja de estilo, y escribe la política de seguridad que solo admite esos. Lo usan `publicar_pages.py` y `publicada_de_prueba.py` (DEC-276) |
| `generar_doc09.py` | Regenera `documentacion/09-mapeo-campos-obligatorios.md` desde `OBLIG` y `DERIVADOS`, y pone en el prototipo la versión del formulario (la última decisión del documento 05). Correrlo después de cada cambio (DEC-128) |
| `publicar_pages.py` | Copia el prototipo a `docs/index.html` para GitHub Pages: sin la configuración local ni su clave, con la franja de versión de prueba, sin indexar en buscadores (DEC-127, DEC-137) y sellada (DEC-276). Copia también la maqueta del módulo a `docs/administracion/index.html`, con su liga al modo captura hacia el formulario publicado (DEC-250). Va después de `generar_admin.py` |
| `generar_admin.py` | Arma lo que la maqueta del módulo de administración toma del formulario: colores, nombres de las materias, opciones de género y edad, canales de la captura, capas del mapa, el «hoy» fijo de los plazos y cuarenta denuncias ficticias —las capturadas, por el modo captura— hechas con la lógica del formulario —con lo capturado en el orden del acuse y el fundamento que citó (DEC-244)—, que guarda en `prototipo/administracion/denuncias-ficticias.json` y mete en la maqueta entre marcas. Va después de `construir.py` (DEC-242). El logotipo de la barra lateral lo toma de `insumos/logo-sedema-620.png`, el oficial de `activos-sedema` reducido (DEC-263) |
| `generar_doc10.py` | Regenera `documentacion/10-variantes-del-formulario.md` desde `BIFURCACIONES` y `ESCENARIOS` |
| `generar_catalogos.py` | Incrusta en el prototipo el catálogo de colonias (IECM 2022), a partir de `capas/originales/` (DEC-117). Desde DEC-257 ya no incrusta la malla UGA. Idempotente |
| `validar_catalogos.py` | Coteja los catálogos incrustados contra los polígonos completos. Requiere `shapely`; se corre al cambiar un origen |
| `pruebas.py` | Corre todas las pruebas y suma el resultado. Antes arma la copia de la versión publicada y, al final, repite sobre ella las baterías del paso 2 (DEC-240) |
| `publicada_de_prueba.py` | Arma `construccion/publicada-pruebas.html`: la versión publicada con mosaicos vacíos y búsqueda de direcciones con respuestas fijas, para probarla sin salir a internet. La vuelve a sellar, porque le agrega un guion. `pruebas.py` lo corre solo |
| `terceros/leaflet-1.9.4/` | Copia fijada de Leaflet, con sus huellas y su licencia. No se edita |
| `terceros/estandar-formularios-1.10.2/` | Copia fijada del Estándar de formularios del SIA: hojas, módulos, tipografías e iconos. No se edita |
| `terceros/menu-de-pruebas-1.3/` | Copia fijada del menú de pruebas del SIA, que `generar_admin.py` incrusta en la maqueta (DEC-279). No se edita |
| `pruebas/` | Una batería por cierre de trabajo. **No se borran cuando su asunto se cierra**: una prueba vieja en verde es lo que avisa cuando un cambio nuevo rompe algo viejo |

## Cómo se usa

```
python3 construccion/construir.py          # genera construccion/artefacto.html
python3 construccion/pruebas.py            # lo comprueba
python3 construccion/generar_catalogos.py  # sólo si cambió una capa de capas/originales/
python3 construccion/generar_doc09.py      # rehace el documento 09 desde OBLIG
python3 construccion/generar_doc10.py      # rehace el documento 10 desde las ramas y escenarios
python3 construccion/publicar_pages.py     # rehace docs/index.html para GitHub Pages
```

Las pruebas necesitan Playwright y su Chromium (`python -m playwright install chromium`); otro navegador se indica con la variable `CHROMIUM`. La batería 64 usa además Firefox y WebKit (`python -m playwright install firefox webkit`); el que falte se omite con una nota. La batería 25 valida y lee el acuse en PDF con `qpdf` y con `pdftotext` y `pdfinfo` de Poppler. En Windows se corren desde PowerShell: la terminal Bash de Git trae un `pdftotext` antiguo (Xpdf) sin la opción `-bbox`. La batería 26 comprueba que el modo revisión siga apagado (DEC-290) y simula el Apps Script de `revision/Codigo.gs` con Node.js; sin Node, esa parte se omite con una nota. La batería 20 genera sus imágenes de prueba con `Pillow` y `numpy`, en una carpeta temporal.

## Dos reglas que costaron caro aprender

**Primera: una sustitución que no encuentra su objetivo detiene el guion.** El 19 de septiembre una expresión regular dejó de coincidir porque el marcado había ganado un `flex-wrap:wrap`. La sustitución falló **en silencio** y el artefacto se publicó con un botón que allí no funciona. Desde entonces cada sustitución frágil comprueba que cambió algo y aborta si no. Un guion de construcción que sigue adelante sin haber hecho su trabajo es peor que uno que se rompe.

**Segunda: lo que `mapa_svg.js` sobrescribe hay que mantenerlo al día a mano.** Como se carga después, sus versiones de `iniciaMapa`, `ponMarcador`, `vaA` y `ubicaPorDireccion` ganan. El 19 de septiembre se descubrió que una de ellas se había quedado atrás: no limpiaba una clave nueva y sí limpiaba cinco que ya no existen. **Al tocar en el prototipo cualquiera de las funciones que este archivo redefine, hay que revisar si aquí también.**

## Lo que las pruebas cubren

Que el bloque plegable nace cerrado y sus campos no están en el árbol del documento; que abre, cierra y conserva lo capturado; que ningún campo obligatorio queda escondido —y que, forzando que uno lo estuviera, la validación lo despliega—; que la ubicación del dispositivo avisa cuando no hay permiso y coloca el punto cuando lo hay; que **el punto no escribe en la dirección**; y que las siete pantallas se dibujan sin error propio en consola.

No cubren la apariencia. Eso se revisa mirando.

## El documento 09 se genera, no se escribe

`OBLIG` es la única fuente de verdad: de él salen el asterisco de lo obligatorio, la validación y el documento 09. Mantener las tres cosas a mano es garantizarse que se separen, y cuando se separan **el documento que sustenta la minimización ante la Unidad de Transparencia empieza a decir algo distinto de lo que el formulario hace**. Por eso el documento se regenera.

El generador conserva la parte redactada a mano —del apartado 3 en adelante—, la busca por su encabezado y la vuelve a pegar. Si no la encuentra, **se detiene con error en vez de publicar un documento mutilado**. Ya ocurrió una vez que un generador anterior se llevó por delante esa cola.

Ese generador anterior, además, **no estaba en ninguna parte**: se escribió en una sesión de trabajo y se perdió con ella. Es la misma lección que el resto de esta carpeta: lo que produce un entregable vale tanto como el entregable, y va al repositorio.
