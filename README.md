# OWAS Web

Herramienta libre y de código abierto para analizar posturas de trabajo con el método **OWAS** (*Ovako Working posture Analysing System*). Hasta la versión 3.4 se llamaba *WinOWAS Web*.

El WinOWAS original era un programa de Windows 3.x de 16 bits (Visual Basic 3) que deja de funcionar a partir de Windows de 64 bits. Este proyecto lo reemplaza con **un solo archivo HTML**:

- Funciona sin instalación ni conexión a internet: se abre con doble clic en cualquier navegador moderno.
- Abre y guarda archivos **`.OWS` compatibles con el WinOWAS original**, así que los estudios existentes siguen sirviendo.
- Funciona en Windows, macOS, Linux, tabletas y celulares.
- Desde la versión 3.0 detecta posturas en fotos y videos con MediaPipe, incluido dentro del mismo archivo (pesa unos 28 MB).

**▶ Usar en línea:** https://leolira0568.github.io/owas-web/

## Funciones

Desde la versión 4.0 la interfaz es **una sola página, sin pestañas**: 1 · Proyecto, 2 · Observación, 3 · Resultados y 4 · Observaciones, una tras otra, con la ayuda al final. En la sección de observación, el video va primero, debajo el código de postura y «Aceptar postura», y debajo los códigos y la tarea. Los resultados se actualizan solos al guardar cada postura.


- **1 · Proyecto**: empresa, departamento, trabajo estudiado, observador, fecha, hora, intervalo de observación (en segundos o, desde la 4.29, como número total de observaciones repartidas en la duración del video) y tareas.
- **2 · Observación**, en tres modos. En todos, la postura se elige con pictogramas o con el teclado (`2341` + Enter) y la categoría de acción se ve al instante.
  - **En vivo**: reloj con aviso sonoro en cada intervalo.
  - **Video** *(nuevo en 2.0)*: carga un video MP4 o WebM y lo revisa fotograma a fotograma, segundo a segundo o saltando a cada instante de muestreo según el intervalo. Al aceptar, el fotograma se guarda como imagen de la observación y queda marcado con su color de categoría en la barra de tiempo.
  - **Fotografías** *(nuevo en 2.0)*: carga varias fotos y registra una observación por foto, con su imagen.
- **Detección automática de posturas** *(nuevo en 3.0)*: en los modos Video y Fotografías, **Detectar postura** (tecla `D`) localiza a la persona con [MediaPipe Pose](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker), dibuja su esqueleto y propone los dígitos de espalda, brazos y piernas, con los ángulos medidos. La carga se elige siempre a mano. Puede detectar automáticamente al llegar a cada muestra o foto. La lista marca cada código como «auto» (aceptado) o «corregido», y los resultados muestran la concordancia por parte del cuerpo. Los umbrales se pueden ajustar.
- **Imágenes** *(nuevo en 2.0)*: miniaturas en la lista de observaciones, galería ordenada por riesgo en los resultados, visor ampliado con salto al momento del video, e impresión de las imágenes en el informe.
- **Categorías de acción**: distribución en las categorías 1–4 con sus recomendaciones, una guía gráfica que explica qué significa cada nivel y color y cómo interpretarlo *(nuevo en 4.22)*, desglose por tarea y posturas agrupadas por categoría.
- **Por parte del cuerpo**: porcentaje del tiempo en cada postura de espalda, brazos y piernas, comparado con los límites de cada categoría.
- **Tablas y figuras en formato APA (7.ª edición)** *(nuevo en 3.1)*: número en negrita, título en cursiva, tablas solo con líneas horizontales, «Nota.» con el tamaño de la muestra y referencia a Karhu et al. (1977). Numeración correlativa en todo el informe:
  - *Categorías de acción*: distribución por categoría (tabla y figura), distribución por tarea (tabla y figura, si hay varias tareas) y frecuencia de los códigos de postura.
  - *Por parte del cuerpo*: frecuencia de cada postura con su categoría (tabla y figura). Las tablas de concordancia y de mediciones de la detección automática se muestran solo si se activa «Mostrar tablas de la detección automática».
  - Se incluyen en el informe con la casilla «Tablas y figuras en formato APA» de «Ajustes de resultados».
- **Archivos**: abrir, guardar, guardar como y unir archivos `.OWS` (solo datos, compatibles con el original) y proyectos `.owsp` (datos más imágenes).
- **Imprimir o guardar en PDF**, y copiar los resultados al portapapeles (se pegan como tabla en Excel o Word).
- **Exportar resultados** *(nuevo en 3.14)*: a **Word** (`.doc`, con la información general, las tablas y figuras APA y las imágenes de las observaciones; desde Word puede guardarse como `.docx`) o a **PDF** (mediante «Guardar como PDF» en el diálogo de impresión).
- **Exportar a OpenSim** *(nuevo en 4.6)*: guarda las posturas detectadas como marcadores 3D en un archivo `.trc` y, desde la versión 4.7, calcula en la propia aplicación los ángulos articulares en un archivo `.mot`, sin instalar OpenSim ni Python. Ver [Análisis en OpenSim](#análisis-en-opensim).
- **Varias personas** *(nuevo en 4.26)*: si hay varias personas en la imagen, se analiza la más grande y **Detectar otro** (tecla `O`) pasa a la siguiente; la aplicación sigue a la persona elegida en los fotogramas siguientes y difumina la cara de todas en las imágenes guardadas.
- **Subtítulos con fecha, hora y ubicación** *(nuevo en 4.27)*: la primera fila muestra la fecha y la hora (en un video, la de inicio más el momento del video) y la ubicación GPS, si el video o la foto las tienen; debajo, una fila por cada parte del cuerpo. La fecha y la hora salen de los datos EXIF de las fotos JPG y, en los videos, de la fecha de Apple, del nombre del archivo (por ejemplo `20251202_111315.mp4`, porque muchos Android guardan en el MP4 la hora en que terminó la grabación) o de los datos del MP4. En «Ajustes de detección → Subtítulos» se ocultan la fecha y la hora, se activa la ubicación (un dato personal, desactivada por defecto) y se eligen la alineación (izquierda por defecto), el tamaño y los colores.
- **Varios videos** *(nuevo en 4.33)*: «Cargar videos» permite elegir varios (se ordenan por nombre de archivo) y «Añadir video» añade más al final. Se reproducen uno tras otro, sin unirlos; «Muestra siguiente» pasa al video siguiente y el intervalo por número de observaciones se calcula con la duración total, que se muestra con la división en «Intervalo». El botón «Video 1 de 3» indica el actual; al pasar el cursor por encima aparece la lista con el nombre y la duración de cada uno.
- **Exportar a 3DSSPP y C3D** *(nuevo en 4.21)*: lleva las posturas detectadas a 3DSSPP, el programa de análisis biomecánico de la Universidad de Míchigan, como archivo de ubicaciones `.sloc` (*Animation → Import LOC File*), como archivo de lote que analiza cada observación con la persona (sexo, estatura y peso, o percentil 50) y la fuerza en cada mano, y guarda los resultados en `…_export.txt` (*Task Input → Run Batch File*), o como `.c3d` con los 21 centros articulares que pide 3DSSPP (*Animation → Import C3D File*), que también abren OpenSim y otros programas. Se pueden exportar todas las observaciones, solo las marcadas en la lista de observaciones *(nuevo en 4.26)* o solo las de ciertas categorías de riesgo *(nuevo en 4.26)*, también para OpenSim. La fuerza puede ser la misma para todas las observaciones o salir de la carga OWAS de cada una (5, 15 o 25 kg repartidos entre las dos manos), y las observaciones con piernas «sentado» se analizan sentadas. Sigue el formato del manual de 3DSSPP 7.1. La cabeza, C7/T1, la articulación esternoclavicular, L5/S1 y el centro de agarre se estiman a partir de los puntos detectados. 3DSSPP es software de la University of Michigan. OWAS Web no está afiliada a ella ni incluye 3DSSPP: los archivos siguen el formato de importación descrito en el manual de 3DSSPP 7.1, y su uso requiere la licencia correspondiente de 3DSSPP. C3D es un formato abierto (c3d.org).
- **Autoguardado** en el navegador para no perder trabajo.
- **Tema claro u oscuro** *(nuevo en 3.9)*: botón en la barra superior; la elección se recuerda en el navegador. Por defecto se usa el tema claro.

## Privacidad y seguridad

Todo se procesa en el equipo: la aplicación no envía datos a ningún servidor y una política de seguridad de contenido bloquea las conexiones de red. Los rostros se difuminan en las imágenes guardadas, el autoguardado puede desactivarse y los datos locales pueden borrarse desde la ayuda. Ver la [declaración de privacidad y seguridad](PRIVACIDAD.md).

## Cómo usarlo sin internet

1. Descarga [`OWASWeb.html`](OWASWeb.html) (botón *Download raw file* en GitHub) o el archivo de la [última versión publicada](https://github.com/leolira0568/owas-web/releases/latest).
2. Ábrelo con doble clic. Con Edge o Chrome, *Guardar* sobrescribe directamente el archivo `.OWS` abierto. En otros navegadores, el archivo se descarga.

En la carpeta [`ejemplos/`](ejemplos/) hay un estudio de muestra para probar.

## Método OWAS

Cada observación se codifica con cuatro dígitos:

| Dígito | Parte | Códigos |
|---|---|---|
| 1 | Espalda | 1 recta · 2 inclinada · 3 girada · 4 inclinada y girada |
| 2 | Brazos | 1 ambos bajo el hombro · 2 uno sobre el hombro · 3 ambos sobre el hombro |
| 3 | Piernas | 1 sentado · 2 de pie, piernas rectas · 3 de pie, una pierna recta · 4 de pie, rodillas flexionadas · 5 de pie, una rodilla flexionada · 6 arrodillado · 7 caminando |
| 4 | Carga | 1 < 10 kg · 2 10–20 kg · 3 > 20 kg |

| Categoría | Significado |
|---|---|
| 1 | Postura normal. No se requieren acciones. |
| 2 | Se requieren acciones correctivas en un futuro cercano. |
| 3 | Se requieren acciones correctivas lo antes posible. |
| 4 | Se requieren acciones correctivas inmediatamente. |

## Cómo se calcula la propuesta automática

Se usan los 33 puntos 3D que estima MediaPipe Pose (en metros, con origen entre las caderas). Los umbrales por defecto se pueden cambiar en *Ajustes de detección*:

| Parte | Regla |
|---|---|
| Espalda | **Inclinada** si el tronco (de caderas a hombros) forma 20° o más con la vertical en el plano sagital. **Girada** si la línea de hombros y la de caderas difieren 20° o más en el plano horizontal, o si el tronco se inclina de lado 20° o más. |
| Brazos | Número de brazos con el codo o la muñeca por encima del hombro, más uno. |
| Piernas | **Arrodillado** si una rodilla está cerca del suelo. **Sentado** si ambos muslos están casi horizontales y la cadera está baja. **Una pierna** si un pie está levantado al menos un 10 % de la longitud de la pierna; con la rodilla de apoyo por debajo de 150°, flexionada. **Ambas piernas** con alguna rodilla por debajo de 150°: flexionadas. **Caminando** (solo video) si la cadera se desplaza al menos un 25 % del tronco en 0,5 s. |

En video, los puntos del cuerpo se promedian entre el fotograma elegido y sus vecinos a ±0,1 s (se puede desactivar). Las partes que el usuario elige a mano en un fotograma no se cambian con la detección. Un fotograma o una fotografía ya registrados muestran los códigos de su observación, bloqueados; para cambiarlos hay que eliminar esa observación.

El esqueleto muestra los ángulos de codos, hombros, caderas, rodillas y tobillos, medidos en 3D (180° es la articulación extendida, salvo en los tobillos), la inclinación del tronco respecto a la vertical (línea punteada) y la flexión del cuello. La flexión del cuello es el ángulo de la línea de los hombros a las orejas respecto de la prolongación del tronco, en el plano sagital (0° = cabeza en línea con el tronco; positivo hacia adelante, negativo hacia atrás); es una estimación, porque MediaPipe no detecta las vértebras. El ángulo del tobillo es el que forman la pierna y el pie (del talón a la punta): 90° ≈ neutro, menos de 90° es flexión dorsal (por ejemplo, en cuclillas) y más de 90°, flexión plantar (de puntillas). Un arco verde marca dónde se mide cada ángulo; como se dibuja sobre la imagen, su abertura puede diferir del valor medido en 3D. Con «Grabar el esqueleto, sus ángulos y los subtítulos en la imagen guardada», quedan en la imagen de la observación. La casilla «Mostrar los ángulos de las articulaciones en el esqueleto» los oculta. En el apartado «Aspecto del esqueleto y los ángulos» de los mismos ajustes se eligen el color y el grosor de las líneas, y el color y el tamaño del texto y del compás. La elección se recuerda en el navegador y «Restaurar el aspecto predeterminado» vuelve a los valores por defecto. En «Ajustes de detección», la tabla «Qué se dibuja de cada parte del cuerpo» permite ocultar, por separado, el esqueleto, el compás de los ángulos y el texto con los grados del cuello, el tronco, los brazos, las piernas y los tobillos y pies; por defecto se muestra todo. Si el sonido de un video tiene un error que el navegador no puede leer (por ejemplo, «Failed to send audio packet for decoding»), la aplicación crea en memoria una copia del video solo con la imagen, sin volver a codificarla, con los mismos tiempos de cada fotograma, y sigue con ella; el archivo original no cambia.

La detección es una ayuda y no reemplaza el criterio de quien observa. Funciona mejor con una sola persona de cuerpo entero, vista de lado o en diagonal. El giro de la espalda es la medida menos fiable desde una sola cámara.

## Análisis en OpenSim

*Exportar resultados → OpenSim (.trc)* guarda las posturas aceptadas que tienen detección automática: 19 marcadores en metros, con los ejes de OpenSim (X adelante, Y arriba, Z derecha) y los pies en el suelo. Cada fila es una postura independiente, no un movimiento continuo.

### Ángulos en la aplicación

*Exportar resultados → OpenSim (.mot)* calcula los ángulos articulares en el navegador, sin instalar nada, con la cinemática del modelo de OpenSim incluida en el archivo. Por defecto usa el modelo de cuerpo completo (520 músculos, ver más abajo); en la lista «Modelo» se puede elegir Rajagopal 2016 o FATLS. Antes de descargar, muestra qué posturas son poco fiables y por qué, y por defecto las excluye del archivo. También permite descargar la revisión de calidad (`.csv`) y el modelo con los 19 marcadores (`.osim`).

Para verlo en OpenSim: *File → Open Model* con `Rajagopal2016_OWAS.osim` (el modelo Rajagopal 2016 con los 19 marcadores de OWAS Web) o con `Rajagopal2016.osim` de la carpeta `Models/Rajagopal` de OpenSim, y *File → Load Motion* con el `.mot`. El archivo también carga en el modelo Rajagopal 2015 de OpenSense, que tiene las mismas coordenadas y la misma cinemática. El cálculo usa un modelo escalado a la persona, pero el `.osim` descargado tiene el tamaño estándar, por lo que el cuerpo no coincide exactamente con los marcadores. Para que ese modelo quede apoyado en el suelo, la aplicación ajusta en cada postura solo la altura de la pelvis (`pelvis_ty`), de modo que su punto más bajo (la planta del pie o, de rodillas, la rodilla) toque el suelo. Para obtener un modelo escalado, usa el script.

La aplicación no ejecuta OpenSim: resuelve el mismo problema con su propio código. Se comparó con Inverse Kinematics de OpenSim 4.6 en un video real y en una persona simulada: las dos vías señalaron las mismas posturas y, en las posturas fiables del video, los ángulos difirieron como máximo 0,1° en el tronco, 1,4° en la cadera y 1,1° en la rodilla. En los brazos llegaron a 3,7°, porque la aplicación mantiene cerca de la posición neutra los giros que los marcadores no pueden medir (`arm_rot` y `pro_sup`). Esos giros no tienen valor de medición en ninguna de las dos vías.

### Modelo de cuerpo completo

En el mismo panel se puede elegir el **modelo de cuerpo completo de Ross Wilkinson** ([GitHub](https://github.com/ross-wilkinson/opensim-model-fullBodyMuscleActuated), licencia MIT), con 520 músculos: 80 en las piernas, 326 en el tronco y 114 en los hombros y los brazos. Combina Rajagopal et al. (2016) con las mejoras de Lai et al. (2017), el tronco de Allaire et al. (2020) y los brazos de Saul et al. (2015) actualizados por McFarland et al. (2019). El modelo no va dentro de la aplicación: el botón «Descargar modelo», junto a la lista «Modelo», descarga una **versión visible** (`ModeloCuerpoCompleto_OWAS.zip`, adjunta a la [versión 4.13](https://github.com/leolira0568/owas-web/releases/tag/v4.13)). El modelo original oculta los huesos del tronco y la cabeza y los músculos del tronco y los brazos, y no incluye parte de su geometría; la versión visible tiene la misma cinemática, con todos los huesos y los 520 músculos a la vista y la geometría completa (de [ross-wilkinson/moco-cycling-standing](https://github.com/ross-wilkinson/moco-cycling-standing), licencia Apache 2.0). Se genera con [`herramientas/modelo_cuerpo_completo.py`](herramientas/modelo_cuerpo_completo.py). Para usarla, descomprima el ZIP, abra `cyclistFullBodyMuscle_OWAS.osim` (junto a su carpeta `Geometry`) y cargue el `.mot`.

El modelo tiene 17 niveles vertebrales con tres movimientos cada uno, el cuello, las costillas y el hombro con su propia cinemática. Con 19 puntos solo se conoce la orientación del tronco, por lo que la aplicación usa **proporciones supuestas, no medidas**:

| Movimiento | Reparto |
|---|---|
| Flexión | 40 % pelvis y 60 % columna; de la columna, 60 % en los 6 niveles lumbares (L5-S1 a T12-L1) y 40 % en los 11 torácicos |
| Inclinación lateral | 40 % lumbar y 60 % torácica |
| Rotación | 15 % lumbar y 85 % torácica |
| Abdomen | Sigue a las cinco vértebras lumbares |
| Costillas y esternón | Fijos en su posición neutra |
| Cuello | Se ajusta con la nariz y las orejas, colocadas en la cabeza con medidas aproximadas |

Con el mismo reparto impuesto en OpenSim, su Inverse Kinematics dio el mismo error de los marcadores que la aplicación y, en las posturas fiables del video real, los ángulos difirieron como máximo 0,2° en tronco, columna y cuello, 1,3° en la rodilla y 3,1° en los brazos. La forma de la columna y la postura del cuello son estimaciones: sirven para visualizar la postura, no para medir cada vértebra.

### Modelo FATLS para levantamientos

El tercer modelo de la lista es el **FATLS** de Akhavanfar, Mir-Orefice, Uchida y Graham ([artículo](https://doi.org/10.1007/s10439-023-03368-x), [SimTK](https://simtk.org/projects/handloadinterac), licencia MIT): columna articulada de T1 a L5, costillas, escápulas y 552 músculos en el tronco, el cuello y los hombros, con la rigidez pasiva de la columna. Sus autores lo validaron en nueve tareas dinámicas de levantar y bajar cargas, y es el indicado para estudiar la carga en la columna. Las piernas y los antebrazos no tienen músculos.

«Descargar modelo» descarga `ModeloFATLS_OWAS.zip` (adjunto a la [versión 4.54](https://github.com/leolira0568/owas-web/releases/tag/v4.54)), que se genera con [`herramientas/modelo_fatls.py`](herramientas/modelo_fatls.py):

- `FATLS_OWAS_movimiento.osim`: con las vértebras acopladas, para cargar el `.mot`.
- `FATLS_OWAS_fuerzas.osim`: sin esas restricciones, para *Static Optimization* y *Joint Reaction*.

**Qué es medido y qué es supuesto.** Entre las vértebras, el movimiento se reparte con las proporciones que fijan los autores en el propio modelo. El reparto de la flexión entre la pelvis (40 %) y la columna (60 %) es supuesto, igual que en el modelo de cuerpo completo. La cabeza va unida a la primera vértebra torácica y las muñecas quedan en posición neutra.

**El `.mot` solo describe la postura.** Para calcular cargas en la columna hay que escalar el modelo a la persona (viene escalado a un participante de 80,6 kg), medir las fuerzas del suelo y añadir el peso en las manos.

Se comprobó con el levantamiento en sentadilla que acompaña al modelo: a partir de los puntos de las articulaciones, los ángulos de rodilla difirieron como máximo 1° de los de los autores, los de cadera 8°, los del tobillo 4° y los de los brazos 12°; la inclinación de la pelvis llegó a diferir 8°, por el reparto supuesto. En OpenSim 4.6, la posición de todos los cuerpos coincide con la calculada por la aplicación. No se ha comparado con mediciones hechas a partir de un video real.

### Script para OpenSim

El script [`herramientas/trc_a_opensim.py`](herramientas/trc_a_opensim.py) usa OpenSim para vincular el `.trc` a un modelo y calcular los ángulos articulares:

```
pip install opensim
python herramientas/trc_a_opensim.py "estudio - posturas.trc" --modelo Rajagopal_2015.osim
```

El script gira cada fotograma para que las caderas miren hacia delante, escala el modelo, coloca los marcadores en sus articulaciones y ejecuta Inverse Kinematics. El modelo debe tener los cuerpos de Rajagopal 2015, incluido en las descargas de OpenSim (en Windows lo busca en la instalación de `opensim-core` 4.6). Genera estos archivos:

| Archivo | Contenido |
|---|---|
| `*_modelo.osim` | Modelo escalado con los 19 marcadores |
| `*_ik.mot` | Ángulos articulares de cada postura |
| `*_calidad.csv` | Inclinación del tronco, error de los marcadores y fotogramas poco fiables, con el motivo |
| `*_alineado.trc` | Marcadores girados, usados por Inverse Kinematics |
| `*_ik_errores.sto` | Error de los marcadores en cada fotograma |

La inclinación del tronco es `tronco_grados` en `*_calidad.csv` (positiva hacia delante) y equivale a `pelvis_tilt` con el signo cambiado. La extensión lumbar queda bloqueada porque, sin marcadores en la pelvis, no se puede distinguir de la inclinación de la pelvis.

### Límites

Las dos vías son **experimentales**. Se probaron con una persona simulada y con un solo video real de 22 segundos, sin compararla con un sistema de captura de movimiento:

- En ese video, la inclinación del tronco coincidió con los marcadores en la mayoría de los fotogramas, pero **los ángulos de rodilla no fueron fiables** y la revisión de calidad no los comprueba. Que la aplicación y OpenSim coincidan no significa que los ángulos sean correctos: ambas parten de los mismos puntos.
- Los puntos vienen de una sola cámara y la profundidad es la medida menos fiable. Las proporciones del cuerpo son aproximadas y no sirven como medidas antropométricas.
- Una detección errónea que parezca una postura creíble puede pasar la revisión de calidad. El script no elimina del archivo `.mot` los fotogramas señalados.
- Los límites de la revisión son valores de partida.

## Formato de archivo `.OWS`

Texto plano con codificación Windows-1252 y finales de línea CRLF:

```
!OWAS!
"Empresa"
"Departamento"
"Estación de trabajo"
"Observador"
"dd/mm/aaaa"
"hh:mm"
 N                ← número de tareas (con un espacio antes y otro después)
"Tarea 1"         ← N nombres de tarea
...
30                ← intervalo en segundos
M                 ← número de observaciones
23330             ← M códigos: espalda, brazos, piernas, carga e índice de tarea (desde 0)
...
```

## Formato de proyecto `.owsp`

Los estudios con imágenes se guardan como JSON (UTF-8):

```json
{ "format": "winowas-proyecto", "version": 2,
  "S": { "bg": [...], "phases": [...], "interval": 30,
         "obs": [ { "b": 2, "a": 1, "l": 3, "w": 1, "p": 0,
                    "img": "data:image/jpeg;base64,...", "t": 12.5, "src": "video.mp4",
                    "det": "213" } ] } }
```

`img` es el fotograma o la foto (JPEG de 800 px como máximo), `t` el segundo del video, `src` el nombre del archivo de origen y `det` la propuesta automática de espalda, brazos y piernas, si la hubo (`0` en piernas significa que no se pudo detectar), y `dm` los ángulos medidos en grados: `trunk` (tronco), `twist` (giro), `side` (lateral), `armsUp` (brazos sobre el hombro), `kneeL` y `kneeR` (rodillas) y `walk` (desplazamiento en %). `w3` guarda los 33 puntos 3D de la detección en metros, para exportarlos a OpenSim. El video no se incluye en el proyecto. El identificador `winowas-proyecto` se conserva del nombre anterior para que los proyectos sigan siendo compatibles entre versiones.

## Desarrollo

El código editable está en [`src/OWASWeb.html`](src/OWASWeb.html). El archivo publicado `OWASWeb.html` se genera con:

```
python build.py
```

El script incrusta en base64 los archivos de [`vendor/mediapipe/`](vendor/mediapipe/) (MediaPipe Tasks Vision 0.10.35, el modelo Pose Landmarker *full* y el detector de caras BlazeFace) y de [`vendor/opensim/`](vendor/opensim/) (modelos Rajagopal 2016, de cuerpo completo de Wilkinson y FATLS, generados con [`herramientas/generar_modelo_js.py`](herramientas/generar_modelo_js.py)), además de [`vendor/mp4box/`](vendor/mp4box/) (mp4box.js 0.5.4) y [`vendor/mp4-muxer/`](vendor/mp4-muxer/) (mp4-muxer 5.2.1), que crean la copia del video sin sonido. Para probar `src/OWASWeb.html` sin compilar, sírvelo con un servidor local (por ejemplo `python -m http.server`): en ese caso lee los archivos de `vendor/`.

## Versiones

- **4.54**: el `.mot` también puede calcularse para el modelo **FATLS** (Akhavanfar et al., 2023), con la columna articulada de T1 a L5 y 552 músculos, validado para estudiar la carga en la columna al levantar y bajar objetos; el modelo se descarga desde la lista «Modelo».
- **[4.53](https://github.com/leolira0568/owas-web/releases/tag/v4.53)**: la comparación de proyectos incluye todos los resultados del informe de un proyecto (información general, categorías de acción, guía de interpretación, frecuencia por tarea, códigos de postura, partes del cuerpo, detección automática e imágenes), y en «Ajustes de la comparación» se quitan los que no se quieren; cada proyecto aparece con el nombre de su estación de trabajo.
- **[4.52](https://github.com/leolira0568/owas-web/releases/tag/v4.52)**: exportación a **Word (.docx)** con las gráficas como gráficos de Word editables (clic derecho → «Editar datos»), además del formato anterior .doc; las figuras APA ya no recortan los nombres de las tareas ni las posturas (se reparten en varias líneas); nuevo botón **Comparar proyectos**, que compara el proyecto abierto con otros proyectos (.owsp u .OWS), por ejemplo, de distintos trabajadores de un equipo, con tablas y figuras APA de categorías de acción y de tiempo en cada postura, e informe para imprimir, PDF y Word.
- **[4.51](https://github.com/leolira0568/owas-web/releases/tag/v4.51)**: en Word, las imágenes de las observaciones también tienen dos tamaños: pequeñas, en una cuadrícula de dos por fila, y grandes, una por fila al ancho de la página (hasta unos 15 cm de alto), cada una con su pie.
- **[4.50](https://github.com/leolira0568/owas-web/releases/tag/v4.50)**: «Detectar otro» en una observación ya registrada guarda en ella la persona elegida (que se respeta al actualizar las imágenes), vuelve a guardar su imagen al momento y la desbloquea con los códigos que propone la detección para esa persona; «No detectar» en una observación registrada también guarda al momento su imagen limpia.
- **[4.49](https://github.com/leolira0568/owas-web/releases/tag/v4.49)**: al actualizar una imagen o todas, las observaciones marcadas con «No detectar» se guardan limpias, sin esqueleto y solo con los rostros difuminados (antes se volvían a detectar y la marca se perdía); «No detectar» en una observación registrada queda anotado en ella, y «Detectar postura» lo deshace.
- **[4.48](https://github.com/leolira0568/owas-web/releases/tag/v4.48)**: los fotogramas y fotos marcados con «No detectar» se guardan en el proyecto y ya no se vuelven a detectar al volver a ellos ni al abrir de nuevo el video o el proyecto («Detectar postura» quita la marca); al elegir la tarea N/A, los códigos pasan a 1111; en la interfaz, las imágenes, los informes y Word solo aparece el código guardado (sin la propuesta automática ni las etiquetas «auto» y «corregido»), con las mediciones de la detección, y los subtítulos de las imágenes usan el código guardado. Los esqueletos grises de las demás personas solo se ven en el reproductor, no en las imágenes.
- **[4.47](https://github.com/leolira0568/owas-web/releases/tag/v4.47)**: «Trabajo estudiado» pasa a llamarse «Estación de trabajo»; en «Material» se puede ver todo el material, una tarea o varias tareas a la vez; la categoría «Sin riesgo» se describe como postura neutral o cercana a la neutralidad, sin efectos dañinos en el sistema musculoesquelético.
- **[4.46](https://github.com/leolira0568/owas-web/releases/tag/v4.46)**: difuminado de las caras de todas las personas con un detector de caras (MediaPipe Face Detector, BlazeFace), además del de posturas, también de quienes están de espaldas, lejos o en el borde de la imagen (se busca en la imagen completa y en recortes, para las caras pequeñas); en «Qué se dibuja de cada parte del cuerpo» se elige si las casillas se aplican a todas las observaciones o solo a la observación actual, cuya imagen se vuelve a dibujar al momento.
- **[4.45](https://github.com/leolira0568/owas-web/releases/tag/v4.45)**: al exportar a PDF aparece un aviso que indica elegir «Guardar como PDF» en «Destino» del diálogo de impresión (y no «Microsoft Print to PDF»), con la opción de no volver a mostrarlo; el PDF propone como nombre «Reporte OWAS - » y el nombre del proyecto.
- **[4.44](https://github.com/leolira0568/owas-web/releases/tag/v4.44)**: en el informe con imágenes grandes, cada imagen con su pie cabe en una hoja Carta o A4 (las verticales, de un video girado, se reducen a 15 cm de alto): el pie ya no se separa de su imagen y no quedan hojas en blanco.
- **[4.43](https://github.com/leolira0568/owas-web/releases/tag/v4.43)**: la descripción del código antepone el número de cada parte («Espalda: 2 Inclinada»); «Exportar resultados» y la ayuda indican que el PDF se cree con el destino «Guardar como PDF» del navegador, no con la impresora «Microsoft Print to PDF», que convierte el texto en dibujos y hace que algunas letras, como la «l», se vean más gruesas.
- **[4.42](https://github.com/leolira0568/owas-web/releases/tag/v4.42)**: el tamaño de las imágenes del informe también se elige en «Exportar resultados»; en el PDF se usa una tipografía sin ejes variables (Segoe UI o Arial), porque la «Segoe UI Variable» engrosaba algunas letras, como la «l»; en las imágenes del PDF y de Word, pequeñas o grandes, aparece la descripción del código OWAS (espalda, brazos, piernas y carga) antes de los datos de la detección automática, sin las etiquetas «auto» y «corregido».
- **[4.41](https://github.com/leolira0568/owas-web/releases/tag/v4.41)**: vista previa de la observación (imagen, número, código, categoría, momento y tarea) al pasar el cursor por las marcas de debajo de la barra de tiempo, o al mantenerlas pulsadas en una pantalla táctil.
- **[4.40](https://github.com/leolira0568/owas-web/releases/tag/v4.40)**: al girar un fotograma ya registrado, la observación se desbloquea: la detección vuelve a proponer los códigos y «Guardar cambios» la guarda girada; nuevo botón junto a los controles de reproducción (y de las fotografías) para actualizar solo la imagen de la observación que se está revisando.
- **[4.39](https://github.com/leolira0568/owas-web/releases/tag/v4.39)**: botones para girar la imagen del video 90° a la izquierda o a la derecha, junto a los controles de reproducción, para cuando el celular o la cámara se giró durante la grabación. El giro se aplica desde el momento elegido hasta el siguiente cambio de giro; la postura se vuelve a detectar con la imagen girada, las observaciones se guardan giradas (con su giro) y el giro de cada video queda guardado en el proyecto .owsp, para que al volver a cargar el video aparezca igual.
- **[4.38](https://github.com/leolira0568/owas-web/releases/tag/v4.38)**: al copiar o guardar la imagen de una observación desde el visor, la imagen lleva debajo una franja con el número de la observación, su código, su categoría de riesgo (con su color), la postura y la tarea; el archivo se nombra con esos datos.
- **[4.37](https://github.com/leolira0568/owas-web/releases/tag/v4.37)**: **Actualizar imágenes**, en «Imágenes de las observaciones», vuelve a detectar y dibujar todas las imágenes con los ajustes actuales, analizando a la misma persona; cada observación guarda cómo se detectó (qué persona, de izquierda a derecha, o «No detectar»); se difumina la cara de todas las personas de la imagen, aunque no se haya detectado la postura; el visor de imágenes permite copiarlas y guardarlas; la tabla de frecuencia por tarea ya no se sale del margen al imprimir; esqueleto predeterminado azul celeste, de 3 px, con el texto de los ángulos de 10.
- **[4.36](https://github.com/leolira0568/owas-web/releases/tag/v4.36)**: al guardar por primera vez (o con «Guardar como») se pide el nombre del proyecto y después se abre el explorador de archivos con ese nombre; el nombre se ve al momento y «Guardar» ya no lo vuelve a pedir. El formato predeterminado es el proyecto .owsp, que lo guarda todo (sin avisos); .OWS se elige a mano para el WinOWAS original.
- **[4.35](https://github.com/leolira0568/owas-web/releases/tag/v4.35)**: el nombre elegido en el explorador al guardar se ve al momento y «Guardar» ya no lo vuelve a pedir, aunque OneDrive u otro programa tenga el archivo ocupado un instante (se reintenta y, si no se puede, se avisa sin descargar otra copia por sorpresa); el formato se elige según los datos: .OWS si el estudio solo tiene códigos (compatible con el WinOWAS original) y proyecto .owsp si tiene imágenes, video, detección automática u otros datos que .OWS no guarda, con un aviso si se elige .OWS.
- **[4.34](https://github.com/leolira0568/owas-web/releases/tag/v4.34)**: «Cargar videos» permite elegir varios videos; con más de uno, el botón «Video 1 de 3» indica el actual y, al pasar el cursor por encima, muestra la lista con el nombre y la duración de cada uno; se quitó «Unir videos», porque los videos ya se pueden revisar uno tras otro sin unirlos; «Guardar» y «Guardar como» ya no piden el nombre en un cuadro de texto antes del explorador; en «Intervalo» se muestra la duración total del video o de todos los videos y cómo se divide entre el número de observaciones.
- **[4.33](https://github.com/leolira0568/owas-web/releases/tag/v4.33)**: varios videos en un mismo estudio, sin unirlos: se cargan a la vez (en orden de nombre) o con «Añadir video», se reproducen uno tras otro y «Muestra siguiente» y el intervalo por número de observaciones usan el tiempo total; botón con lápiz (tecla `E`) para editar una observación ya registrada; la papelera de los controles (tecla `Supr`) elimina la observación del fotograma actual en vez de la última, y la barra de tiempo, la lista, las imágenes y los resultados se actualizan a la vez; aviso de tareas con el mismo nombre (y «Unir archivo» une las tareas por su nombre); los cambios de nombre de las tareas se ven al momento en sus botones; filtro de las imágenes de los resultados y el informe por categoría y una por una; «Guardar» abre el explorador la primera vez y después sobrescribe el mismo archivo con un aviso; esqueleto predeterminado rojo, de 1 px, con el texto de los ángulos y el compás de 8.
- **[4.32](https://github.com/leolira0568/owas-web/releases/tag/v4.32)**: la guía de las categorías de acción queda alineada a la izquierda.
- **[4.31](https://github.com/leolira0568/owas-web/releases/tag/v4.31)**: controles del video más compactos; botón rojo **No detectar** (tecla `X`) para quitar una postura falsa cuando no hay nadie en la imagen y proponer 1111 en la tarea «N/A»; los avisos «Seleccione la carga», «Seleccione la tarea» y los de la detección (por ejemplo, «Brazos poco visibles») aparecen como etiquetas pequeñas a la derecha del código; subtítulos más compactos, sin negritas y con tamaño 8 por defecto.
- **[4.30](https://github.com/leolira0568/owas-web/releases/tag/v4.30)**: «Ajustes de resultados», un desplegable en «Resultados» con una casilla por resultado (información general, categorías de acción, guía de interpretación, frecuencia por tarea, posturas por categoría, partes del cuerpo, tablas de la detección automática, imágenes y tablas y figuras APA): lo que se desmarca se oculta en pantalla y no se incluye en la impresión, el PDF ni Word. Por defecto se muestra todo, como antes, y la elección se recuerda en el navegador.
- **4.29** (publicada junto con la 4.30): el intervalo entre observaciones se puede indicar como número total de observaciones (se calcula con la duración del video); en «Resultados», la tabla de frecuencias por tarea (frecuencia, % del total y tiempo estimado, con el plan de muestreo), también en formato APA; si la detección no encuentra a nadie, propone 1111 en la tarea «N/A» (se crea sola y se puede renombrar) para revisarlo y aceptarlo.
- **[4.28](https://github.com/leolira0568/owas-web/releases/tag/v4.28)**: la ubicación GPS de los subtítulos queda desactivada por defecto (también para quien ya usó la versión 4.27); la guía de las categorías de acción muestra cada nivel de riesgo en una fila (color, efecto, qué hacer y plazo), sin los ejemplos, y ocupa menos espacio.
- **[4.27](https://github.com/leolira0568/owas-web/releases/tag/v4.27)**: los subtítulos muestran una fila por cada parte del cuerpo (espalda, cuello, brazos, piernas y tobillos) y, en la primera, la fecha, la hora y la ubicación GPS del video o la foto, si el archivo las tiene (EXIF en las fotos JPG; nombre del archivo y datos del MP4 o MOV en los videos, con la hora que avanza con el video); en «Ajustes de detección → Subtítulos» se pueden ocultar la fecha y la hora o la ubicación y elegir la alineación (izquierda por defecto), el tamaño (8 por defecto desde la 4.31) y los colores del texto.
- **[4.26](https://github.com/leolira0568/owas-web/releases/tag/v4.26)**: **Detectar otro** (tecla `O`), para analizar a otra persona cuando hay varias en la imagen: la aplicación detecta hasta 4 personas, sigue a la elegida en los fotogramas siguientes y difumina la cara de todas en las imágenes guardadas; **Unir videos**, para juntar varios videos cortos en uno (sin volver a codificarlos si tienen el mismo formato) y guardarlo; y casillas en la lista de observaciones para exportar a OpenSim y 3DSSPP solo las seleccionadas o solo las de ciertas categorías de riesgo.
- **[4.25](https://github.com/leolira0568/owas-web/releases/tag/v4.25)**: en «Qué se dibuja de cada parte del cuerpo», el texto con los grados se puede ocultar por separado del compás, en cada parte del cuerpo.
- **[4.24](https://github.com/leolira0568/owas-web/releases/tag/v4.24)**: si el sonido de un video tiene un error que el navegador no puede leer, se abre automáticamente una copia del video sin sonido, con los mismos tiempos de cada fotograma (el archivo original no cambia); en «Ajustes de detección» se puede ocultar el esqueleto o los ángulos de cada parte del cuerpo (cuello, tronco, brazos, piernas y tobillos y pies), y por defecto se muestra todo.
- **[4.23](https://github.com/leolira0568/owas-web/releases/tag/v4.23)**: ángulo de los tobillos y flexión del cuello en el esqueleto, los subtítulos, las imágenes guardadas y la tabla de mediciones de la detección automática.
- **[4.22](https://github.com/leolira0568/owas-web/releases/tag/v4.22)**: en «Resultados», una guía gráfica de las cuatro categorías de acción (color, efecto en el sistema musculoesquelético, qué hacer y plazo, y cómo se asigna la categoría a cada observación y a cada parte del cuerpo según el tiempo), que también se incluye al imprimir, en el PDF y en Word. Si el navegador deja de reproducir un video que ya funcionaba (por ejemplo, después de muchos saltos en la línea de tiempo), se vuelve a abrir solo en el mismo momento, en lugar de quitarlo; y la detección ya no se bloquea ni deja de funcionar después de ese error.
- **[4.21](https://github.com/leolira0568/owas-web/releases/tag/v4.21)**: exportación de las posturas detectadas a 3DSSPP (`.sloc` y archivo de lote) y a C3D, como en Análisis Postural OpenSim 1.2.
- **[4.20](https://github.com/leolira0568/owas-web/releases/tag/v4.20)**: con «Detectar al llegar a cada muestra o fotografía», la postura también se detecta en los fotogramas y las fotografías ya registrados (por ejemplo, al abrir o recuperar un proyecto y elegir una observación bajo la línea de tiempo), para ver el esqueleto y los ángulos sin pulsar «Detectar postura». Los códigos registrados no cambian.
- **[4.19](https://github.com/leolira0568/owas-web/releases/tag/v4.19)**: al exportar el `.mot`, el modelo de cuerpo completo (520 músculos) viene elegido por defecto; Rajagopal 2016 sigue disponible en la lista «Modelo».
- **[4.18](https://github.com/leolira0568/owas-web/releases/tag/v4.18)**: el margen de las impresiones y los PDF va dentro de la página, así que se respeta aunque en el diálogo de impresión se elija «Márgenes: Ninguno» o «Predeterminado»; la tabla de mediciones de la detección automática se ajusta al ancho de la hoja.
- **[4.17](https://github.com/leolira0568/owas-web/releases/tag/v4.17)**: en el `.mot`, la altura de la pelvis se ajusta para que el modelo estándar de OpenSim quede apoyado en el suelo (la planta del pie o, de rodillas, la rodilla); antes los pies quedaban de 5 a 10 cm por debajo, porque los ángulos se calculan con el modelo escalado a la persona. Los ángulos no cambian.
- **[4.16](https://github.com/leolira0568/owas-web/releases/tag/v4.16)**: las impresiones, los PDF y los documentos de Word usan margen normal (2,5 cm arriba y abajo y 3 cm a los lados), y las tablas, barras y columnas se ajustan al ancho de la hoja en lugar de cortarse.
- **[4.15](https://github.com/leolira0568/owas-web/releases/tag/v4.15)**: en «Resultados», «Tamaño de las imágenes» permite imprimir o exportar a Word las imágenes de las observaciones en grande, una por fila y del tamaño del visor, con la descripción de la postura.
- **[4.14](https://github.com/leolira0568/owas-web/releases/tag/v4.14)**: el botón «Descargar modelo» está siempre a la vista, junto a la lista «Modelo», y descarga el modelo elegido sin calcular antes los ángulos.
- **[4.13](https://github.com/leolira0568/owas-web/releases/tag/v4.13)**: el modelo de cuerpo completo se descarga en una versión visible, con el tronco, la cabeza y los 520 músculos a la vista y toda su geometría.
- **[4.12](https://github.com/leolira0568/owas-web/releases/tag/v4.12)**: el `.mot` también puede calcularse para el modelo de cuerpo completo de Wilkinson, con 520 músculos en piernas, tronco y brazos; la columna, el abdomen y el cuello se ajustan con un reparto supuesto.
- **[4.11](https://github.com/leolira0568/owas-web/releases/tag/v4.11)**: el `.mot` se calcula con el modelo Rajagopal 2016 de OpenSim (con sus límites de la pelvis) y se descarga ese modelo con los 19 marcadores; sigue siendo compatible con Rajagopal 2015.
- **[4.10](https://github.com/leolira0568/owas-web/releases/tag/v4.10)**: el difuminado del rostro cubre la misma área, pero con bloques más grandes que promedian el color, para proteger mejor la identidad; en «Ajustes de detección» se elige su intensidad: suave, media (por defecto) o fuerte.
- **[4.9](https://github.com/leolira0568/owas-web/releases/tag/v4.9)**: la tarea se muestra como quinta columna, al mismo nivel que espalda, brazos, piernas y carga.
- **[4.8](https://github.com/leolira0568/owas-web/releases/tag/v4.8)**: al volver a un fotograma o una fotografía ya registrados, se muestran sus códigos bloqueados con el aviso «ya está registrado», para no registrarlos dos veces; el esqueleto muestra los ángulos de codos, hombros, caderas y rodillas y la inclinación del tronco, con un compás verde que indica dónde se mide cada uno, también en las imágenes guardadas (se pueden ocultar en «Ajustes de detección»); el difuminado de privacidad cubre solo la cara, de la frente al mentón, para que se vean el cuello y la postura de la cabeza; en «Ajustes de detección» se pueden cambiar el color y el grosor del esqueleto, y el color y el tamaño del texto de los ángulos y del compás.
- **[4.7](https://github.com/leolira0568/owas-web/releases/tag/v4.7)**: cálculo de los ángulos articulares en la propia aplicación y descarga del `.mot`, sin instalar OpenSim ni Python, con revisión de calidad antes de exportar y descarga del modelo con los marcadores; los códigos de espalda, brazos, piernas y carga se muestran en columnas.
- **[4.6](https://github.com/leolira0568/owas-web/releases/tag/v4.6)**: exportación de las posturas detectadas a OpenSim (`.trc`) y script experimental para calcular ángulos articulares con revisión de calidad de cada fotograma.
- **[4.5](https://github.com/leolira0568/owas-web/releases/tag/v4.5)**: declaración de privacidad y seguridad (ayuda, pie de página y [PRIVACIDAD.md](PRIVACIDAD.md)); política de seguridad de contenido sin conexiones de red; rostros difuminados en las imágenes guardadas; autoguardado desactivable y borrado de datos locales; estilo plano sin bordes inspirado en Windows 11.
- **[4.4](https://github.com/leolira0568/owas-web/releases/tag/v4.4)**: el aviso de «Aceptar postura» indica que la detección debe ser revisada por un profesional en Ergonomía.
- **[4.3](https://github.com/leolira0568/owas-web/releases/tag/v4.3)**: los códigos de espalda, brazos, piernas, carga y tarea se muestran debajo de «Aceptar postura», en una sola columna (nunca al lado del video).
- **[4.2](https://github.com/leolira0568/owas-web/releases/tag/v4.2)**: el código de postura y «Aceptar postura» se muestran debajo del video; a la derecha quedan solo los códigos.
- **[4.1](https://github.com/leolira0568/owas-web/releases/tag/v4.1)**: botón flotante para subir al inicio de la página; área de códigos y tareas más compacta.
- **[4.0](https://github.com/leolira0568/owas-web/releases/tag/v4.0)**: interfaz en una sola página, sin pestañas; video y códigos lado a lado en pantallas anchas; resultados y lista de observaciones actualizados al momento.
- **[3.18](https://github.com/leolira0568/owas-web/releases/tag/v3.18)**: los avisos de la detección (espalda, brazos, piernas) desaparecen al elegir el código de esa parte; la carga nunca queda preseleccionada y se avisa «Seleccione la carga» hasta elegirla.
- **[3.17](https://github.com/leolira0568/owas-web/releases/tag/v3.17)**: se quita el texto «Propuesta» con los ángulos bajo «Aceptar postura»; solo se muestran los avisos de la detección.
- **[3.16](https://github.com/leolira0568/owas-web/releases/tag/v3.16)**: observaciones en una sola fila bajo la línea de tiempo (número y riesgo en vertical); el aviso sobre la detección automática aparece al pasar el puntero sobre «Aceptar postura»; «Aceptar postura» destella con un aro amarillo aunque Windows tenga las animaciones desactivadas; «Postura guardada» en azul; botones de archivo y de tema solo con icono.
- **[3.15](https://github.com/leolira0568/owas-web/releases/tag/v3.15)**: detección promediada de 3 fotogramas cercanos; la detección ya no cambia las partes elegidas a mano; códigos y tareas en filas; las observaciones aparecen en la línea de tiempo bajo su fotograma; aviso de fotograma repetido y de revisión profesional; «Aceptar postura» parpadea cuando todo está elegido; «Nuevo proyecto» y «Abrir proyecto».
- **[3.14](https://github.com/leolira0568/owas-web/releases/tag/v3.14)**: la detección se activa al pausar el video o al elegir un fotograma; botón «Exportar resultados» (Word y PDF); la lista de posturas aceptadas muestra el número y el riesgo y lleva a su fotograma; mensaje «Postura guardada» al aceptar.
- **[3.13](https://github.com/leolira0568/owas-web/releases/tag/v3.13)**: todas las imágenes aparecen al imprimir; «Cargar video» y «Cargar fotografías» en gris oscuro hasta cargar; las advertencias se muestran junto a «Aceptar postura»; ninguna tarea elegida al empezar, con el aviso «Seleccione la tarea».
- **[3.12](https://github.com/leolira0568/owas-web/releases/tag/v3.12)**: las casillas de detección (detectar al llegar, subtítulos y grabar en la imagen) quedan dentro de «Ajustes de detección», ocultas por defecto y activadas.
- **[3.11](https://github.com/leolira0568/owas-web/releases/tag/v3.11)**: las fases de trabajo pasan a llamarse tareas; botón «Detectar postura»; la detección y sus ajustes se muestran encima del video o la foto.
- **[3.10](https://github.com/leolira0568/owas-web/releases/tag/v3.10)**: tema claro por defecto; encabezado gris neutro con «Imprimir resultados» en azul; las tablas de la detección automática (concordancia y mediciones) quedan ocultas por defecto.
- **[3.9](https://github.com/leolira0568/owas-web/releases/tag/v3.9)**: tema oscuro y claro a elección; archivo `OWASWeb.html`; concordancia con la detección automática oculta por defecto; botones «Aceptar postura» e «Imprimir resultados»; advertencias en rojo.
- **[3.8](https://github.com/leolira0568/owas-web/releases/tag/v3.8)**: botón «Aceptar» en verde; pie de página con el enlace a GitHub y las licencias; autor Leonardo Lira.
- **[3.7](https://github.com/leolira0568/owas-web/releases/tag/v3.7)**: el modo Video es el que aparece seleccionado al abrir la aplicación.
- **[3.6](https://github.com/leolira0568/owas-web/releases/tag/v3.6)**: en Observar, los modos aparecen en el orden Video, Fotografías y En vivo.
- **[3.5](https://github.com/leolira0568/owas-web/releases/tag/v3.5)**: el proyecto pasa a llamarse **OWAS Web** (archivo `OWASWeb.html`, repositorio `owas-web`).
- **[3.4](https://github.com/leolira0568/owas-web/releases/tag/v3.4)**: la tecla de atajo de los botones azules ya no parece una casilla vacía; las casillas de detección no recuperan un estado anterior al recargar.
- **[3.3](https://github.com/leolira0568/owas-web/releases/tag/v3.3)**: subtítulos con los datos de la detección debajo del video o la foto, grabados también en la imagen guardada; los datos aparecen en la galería, el visor y una nueva tabla APA de mediciones.
- **[3.2](https://github.com/leolira0568/owas-web/releases/tag/v3.2)**: «Detectar al llegar a cada muestra o fotografía» activado por defecto; también detecta al cargar un video.
- **[3.1](https://github.com/leolira0568/owas-web/releases/tag/v3.1)**: tablas y figuras en formato APA 7 en pantalla y en la impresión; botón «Detección automática de postura» destacado en azul.
- **[3.0](https://github.com/leolira0568/owas-web/releases/tag/v3.0)**: detección automática de posturas con MediaPipe, incluida en el archivo para funcionar sin internet.
- **[2.0](https://github.com/leolira0568/owas-web/releases/tag/v2.0)**: análisis por video fotograma a fotograma y por fotografías, con una imagen por observación y el formato `.owsp`.
- **[1.0](https://github.com/leolira0568/owas-web/releases/tag/v1.0)**: observación en vivo, compatible con `.OWS`.

## Aviso

Este proyecto es una reimplementación independiente. No está afiliado a la Universidad Tecnológica de Tampere ni a los autores del WinOWAS original, y no incluye ninguna parte de su programa. Las tablas de clasificación corresponden al método OWAS publicado, tal como las usaba el WinOWAS original.

Los resultados son una ayuda para la evaluación ergonómica y no sustituyen el criterio de un profesional.

## Licencia

[MIT](LICENSE) © 2026 Leonardo Lira

Los iconos de la interfaz están basados en [Lucide](https://lucide.dev) (licencia ISC, © Lucide Contributors). Los pictogramas de postura son propios del proyecto.

`OWASWeb.html` incluye MediaPipe Tasks Vision y los modelos Pose Landmarker y Face Detector (BlazeFace), © Google LLC, bajo la [licencia Apache 2.0](vendor/mediapipe/LICENSE). Ver [`vendor/mediapipe/README.md`](vendor/mediapipe/README.md).

También incluye datos derivados del modelo Rajagopal 2016, © 2015 Stanford University, bajo [licencia MIT](vendor/opensim/LICENSE), y del modelo de cuerpo completo de Ross Wilkinson, © 2021 Ross Wilkinson, bajo [licencia MIT](vendor/opensim/LICENSE-wilkinson), y del modelo FATLS, © 2022-2023 Mohammadhossein Akhavanfar, Thomas Uchida, Allison Clouthier y Alexandre Mir-Orefice, bajo [licencia MIT](vendor/opensim/LICENSE-fatls). Ver [`vendor/opensim/README.md`](vendor/opensim/README.md).

Para la copia del video sin sonido incluye mp4box.js, © 2012 Telecom ParisTech/TSI/MM/GPAC Cyril Concolato, bajo [licencia BSD-3-Clause](vendor/mp4box/LICENSE), y mp4-muxer, © 2023 Vanilagy, bajo [licencia MIT](vendor/mp4-muxer/LICENSE).
