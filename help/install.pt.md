# Instalação

## Requisitos

QGIS **3.40** ou posterior, incluindo o **QGIS 4**. O plugin não precisa de mais nada.

## A partir do repositório de plugins do QGIS (recomendado)

1. No QGIS, abra *Plugins → Gerir e instalar plugins…*
2. Em *Todos*, procure **Scientific Color Maps**.
3. Clique em *Instalar plugin*.

O plugin adiciona:

- o menu *Plugins → Scientific Color Maps V9*, com *Explorar mapas de cores XML* (a janela do plugin),
  *Configurações* e *Ajuda*;
- uma barra de ferramentas com um botão que abre a janela do plugin;
- uma página *Scientific Color Maps V9* em *Configurações → Opções…*.

## A partir de um ficheiro zip

Cada versão tem um zip anexado nas
[versões publicadas no GitHub](https://github.com/sylsta/scientific-colour-maps/releases). No QGIS,
abra *Plugins → Gerir e instalar plugins… → Instalar a partir de ZIP*, escolha o zip e clique em
*Instalar plugin*.

## Atualizar a partir da versão 2 (Scientific colour maps 8)

Os mapas de cores instalados com uma versão anterior ficam no seu gestor de estilos, e as camadas que
os usam não mudam. Ao abrir a janela do plugin depois da atualização:

- os mapas cujas cores mudaram na versão 9 são assinalados como **Atualização disponível**: o botão
  *Atualizar N paleta(s)* substitui-os pelas novas cores (ver
  [A janela do plugin](usage/window.md#atualizacao-disponivel));
- **naviaW** e **naviaWS**, retirados dos Scientific colour maps, aparecem em
  **Já não está na versão 9**: desmarque-os e aplique para os remover;
- o grupo inteligente *Scientific Color Maps v8* do gestor de estilos é substituído por
  *Scientific Color Maps v9*.

## Desinstalar

Antes de desinstalar, pode abrir a janela do plugin, clicar em *Desmarcar tudo* e depois em
*Aplicar alterações* para remover os mapas instalados do gestor de estilos. Desinstalar o plugin
(*Plugins → Gerir e instalar plugins… → Instalados → Desinstalar plugin*) não os remove: continuam
disponíveis como rampas de cores comuns.
