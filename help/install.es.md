# Instalación

## Requisitos

QGIS **3.40** o posterior, incluido **QGIS 4**. El complemento no necesita nada más.

## Desde el repositorio de complementos de QGIS (recomendado)

1. En QGIS, abra *Complementos → Administrar e instalar complementos…*
2. En *Todos*, busque **Scientific Color Maps**.
3. Haga clic en *Instalar complemento*.

El complemento añade:

- el menú *Complementos → Scientific Color Maps V9*, con *Explorar mapas de colores XML* (la ventana
  del complemento), *Configuración* y *Ayuda*;
- una barra de herramientas con un botón que abre la ventana del complemento;
- una página *Scientific Color Maps V9* en *Configuración → Opciones…*.

## Desde un archivo zip

Cada versión tiene un zip adjunto en las
[versiones publicadas en GitHub](https://github.com/sylsta/scientific-colour-maps/releases). En QGIS,
abra *Complementos → Administrar e instalar complementos… → Instalar a partir de ZIP*, elija el zip y
haga clic en *Instalar complemento*.

## Actualizar desde la versión 2 (Scientific colour maps 8)

Los mapas de colores instalados con una versión anterior permanecen en su gestor de estilos, y las
capas que los usan no cambian. Al abrir la ventana del complemento tras la actualización:

- los mapas cuyos colores cambiaron en la versión 9 se marcan como **Actualización disponible**: el
  botón *Actualizar N paleta(s)* los reemplaza por los nuevos colores (véase
  [La ventana del complemento](usage/window.md#actualizacion-disponible));
- **naviaW** y **naviaWS**, retirados de los Scientific colour maps, aparecen en
  **Ya no está en la versión 9**: desmárquelos y aplique para quitarlos;
- el grupo inteligente *Scientific Color Maps v8* del gestor de estilos se sustituye por
  *Scientific Color Maps v9*.

## Desinstalar

Antes de desinstalar, puede abrir la ventana del complemento, hacer clic en *Deseleccionar todo* y
luego en *Aplicar cambios* para quitar los mapas instalados del gestor de estilos. Desinstalar el
complemento (*Complementos → Administrar e instalar complementos… → Instalados → Desinstalar
complemento*) no los quita: siguen disponibles como rampas de color corrientes.
