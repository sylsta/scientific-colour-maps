# Solución de problemas

## Un mapa de colores aparece en gris: «Nombre ya utilizado»

Su gestor de estilos ya tiene una rampa de color con ese nombre, que el complemento no instaló. El
complemento no la toca. Véase [Nombre ya utilizado](usage/window.md#nombre-ya-utilizado).

## Mis capas no cambiaron tras «Actualizar»

Es normal: una capa guarda su propia copia de la rampa de color con la que se simbolizó. Vuelva a
elegir el mapa en la simbología de la capa para usar los colores de la versión 9.

## Los mapas no aparecen en otro perfil de QGIS

Los mapas se instalan en el gestor de estilos del perfil de QGIS actual. Abra la ventana del
complemento en el otro perfil e instálelos también allí.

## Un mapa no aparece en la ventana del complemento

La ventana muestra los mapas de los Scientific colour maps 9 incluidos en el complemento. Los mapas
instalados por una versión anterior y retirados después (naviaW, naviaWS) aparecen en
*Ya no está en la versión 9*. Si la lista está vacía y la línea de estado indica
*Directorio no encontrado*, la instalación del complemento está incompleta: reinstálelo.

## Mensajes y errores

Cuando un mapa no se puede instalar, actualizar o quitar, un mensaje enumera los fallos. Los detalles
también se escriben en el panel de registro de QGIS: *Ver → Paneles → Mensajes de registro*, pestaña
*Scientific Color Maps V9*. El *modo de depuración* de la
[configuración](usage/window.md#configuracion) añade más mensajes.

## Informar de un problema

Use el botón *Informar de un problema* de la página de configuración: abre una nueva incidencia en
[GitHub](https://github.com/sylsta/scientific-colour-maps/issues) con su sistema y sus versiones de
QGIS y del complemento ya rellenados. Describa lo que hizo, lo que esperaba y lo que ocurrió, y pegue
los mensajes del panel de registro.

Las preguntas sobre los propios mapas de colores (sus colores, un nuevo mapa) son para su autor:
<https://www.fabiocrameri.ch/colourmaps/>.
