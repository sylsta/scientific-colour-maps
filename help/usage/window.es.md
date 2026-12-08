# La ventana del complemento

Ábrala con *Complementos → Scientific Color Maps V9 → Explorar mapas de colores XML*, o con el botón
de la barra de herramientas del complemento.

## La lista de mapas de colores

Los mapas se ordenan por categorías:

- **General**: los mapas continuos (batlow, vik, romaO…);
- **Paletas categóricas**: las paletas de colores distintos (batlowS, hawaiiS…);
- **Ya no está en la versión 9**: solo aparece si mapas instalados por una versión anterior del
  complemento ya no forman parte de los Scientific colour maps.

| Columna | Contenido |
|---|---|
| Rampa de color | nombre del mapa, con su casilla: marcada = instalado |
| Vista previa | los colores del mapa |
| Paleta | la familia a la que pertenece (`batlow` para batlowS, por ejemplo) |
| Tamaño | tamaño de su archivo |
| Estado | *Actualización disponible*, *Ya no está en la versión 9* o *Nombre ya utilizado* (véase más abajo) |

Haga clic en el encabezado de una columna para ordenar la lista. La insignia de arriba a la derecha
indica el número de mapas instalados, y la línea bajo la lista el número de mapas disponibles.

## Instalar y quitar mapas de colores

1. Marque los mapas que desea instalar y desmarque los que desea quitar. Marcar una categoría marca
   todos sus mapas.
2. Haga clic en **Aplicar cambios**, revise la lista de cambios y confirme.

Los mapas instalados se añaden al gestor de estilos de QGIS, con la etiqueta `Sci.color.maps`, y se
agrupan en el grupo inteligente **Scientific Color Maps v9**. No se añaden a sus favoritos.

Los botones bajo la lista ayudan a marcar:

- **Seleccionar todo** / **Deseleccionar todo**: marca o desmarca todos los mapas;
- **Restaurar**: vuelve a los mapas realmente instalados, sin aplicar nada;
- **Gestor de estilos**: abre el gestor de estilos de QGIS;
- **Ayuda**: abre el sitio web de los Scientific colour maps.

## Actualización disponible

Cuando un mapa instalado por una versión anterior del complemento difiere del de los Scientific colour
maps 9 (vik, cork, roma… se refinaron en la versión 9), su estado es **Actualización disponible**, la
vista previa muestra los nuevos colores y aparece un botón **Actualizar N paleta(s)** junto a
*Aplicar cambios*.

Haga clic en él y confirme: los mapas instalados se reemplazan por los nuevos. Se conservan sus
etiquetas y su estado de favorito. Las capas ya simbolizadas con estos mapas conservan sus colores:
vuelva a elegir el mapa en su simbología para usar los nuevos.

El botón está desactivado mientras haya casillas modificadas: aplíquelas, o haga clic en *Restaurar*,
primero.

## Ya no está en la versión 9

Los mapas instalados por una versión anterior del complemento que ya no forman parte de los Scientific
colour maps (naviaW y naviaWS, retirados en la versión 9) aparecen en esta categoría, marcados, con una
vista previa obtenida de la rampa de color instalada. Para quitarlos, desmárquelos y haga clic en
*Aplicar cambios*. No se pueden volver a instalar.

## Nombre ya utilizado

Un mapa en gris tiene el nombre de una rampa de color de su gestor de estilos que el complemento no
instaló (una que usted importó o creó). El complemento nunca la reemplaza ni la elimina. Para instalar
el Scientific colour map en su lugar, cambie el nombre de su rampa de color o elimínela en el gestor de
estilos y vuelva a abrir la ventana del complemento.

## Usar los mapas de colores en QGIS

Una vez instalados, los mapas aparecen en las listas de rampas de color de QGIS, como los incluidos en
QGIS:

- **Ráster**: *Propiedades de la capa → Simbología*, tipo de renderizado *Pseudocolor monobanda*, y
  luego el mapa en *Rampa de color*;
- **Vectorial**: *Propiedades de la capa → Simbología*, *Graduado* (mapas continuos) o *Categorizado*
  (paletas categóricas), y luego *Rampa de color*;
- **Gestor de estilos**: el grupo inteligente *Scientific Color Maps v9* los muestra todos.

*Invertir rampa de color*, en el menú de la rampa, invierte un mapa.

## Configuración

*Complementos → Scientific Color Maps V9 → Configuración* (o *Configuración → Opciones… →
Scientific Color Maps V9*) abre la página de configuración:

- **Modo de depuración**: escribe más mensajes en el panel de registro de QGIS (pestaña
  *Scientific Color Maps V9*);
- **Informar de un problema**: abre una nueva incidencia en GitHub, con su sistema y sus versiones de
  QGIS y del complemento ya rellenados;
- **Restablecer la configuración predeterminada**.
