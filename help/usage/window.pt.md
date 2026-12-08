# A janela do plugin

Abra-a com *Plugins → Scientific Color Maps V9 → Explorar mapas de cores XML*, ou com o botão da barra
de ferramentas do plugin.

## A lista de mapas de cores

Os mapas estão organizados por categorias:

- **Geral**: os mapas contínuos (batlow, vik, romaO…);
- **Paletas categóricas**: as paletas de cores distintas (batlowS, hawaiiS…);
- **Já não está na versão 9**: só aparece se mapas instalados por uma versão anterior do plugin já não
  fizerem parte dos Scientific colour maps.

| Coluna | Conteúdo |
|---|---|
| Rampa de cores | nome do mapa, com a sua caixa: marcada = instalado |
| Pré-visualização | as cores do mapa |
| Paleta | a família a que pertence (`batlow` para batlowS, por exemplo) |
| Tamanho | tamanho do seu ficheiro |
| Estado | *Atualização disponível*, *Já não está na versão 9* ou *Nome já utilizado* (ver abaixo) |

Clique no cabeçalho de uma coluna para ordenar a lista. O distintivo no canto superior direito indica
o número de mapas instalados, e a linha por baixo da lista o número de mapas disponíveis.

## Instalar e remover mapas de cores

1. Marque os mapas a instalar e desmarque os que quer remover. Marcar uma categoria marca todos os
   seus mapas.
2. Clique em **Aplicar alterações**, verifique a lista de alterações e confirme.

Os mapas instalados são adicionados ao gestor de estilos do QGIS, com a etiqueta `Sci.color.maps`, e
reunidos no grupo inteligente **Scientific Color Maps v9**. Não são adicionados aos seus favoritos.

Os botões por baixo da lista ajudam a marcar:

- **Selecionar tudo** / **Desmarcar tudo**: marca ou desmarca todos os mapas;
- **Restaurar**: volta aos mapas realmente instalados, sem aplicar nada;
- **Gestor de estilos**: abre o gestor de estilos do QGIS;
- **Ajuda**: abre o sítio web dos Scientific colour maps.

## Atualização disponível

Quando um mapa instalado por uma versão anterior do plugin é diferente do dos Scientific colour maps 9
(vik, cork, roma… foram refinados na versão 9), o seu estado é **Atualização disponível**, a
pré-visualização mostra as novas cores e aparece um botão **Atualizar N paleta(s)** ao lado de
*Aplicar alterações*.

Clique nele e confirme: os mapas instalados são substituídos pelos novos. As suas etiquetas e o seu
estado de favorito são mantidos. As camadas já simbolizadas com estes mapas mantêm as suas cores:
volte a escolher o mapa na simbologia delas para usar as novas.

O botão fica desativado enquanto houver caixas alteradas: aplique-as, ou clique em *Restaurar*,
primeiro.

## Já não está na versão 9

Os mapas instalados por uma versão anterior do plugin que já não fazem parte dos Scientific colour maps
(naviaW e naviaWS, retirados na versão 9) aparecem nesta categoria, marcados, com uma pré-visualização
obtida da rampa de cores instalada. Para os remover, desmarque-os e clique em *Aplicar alterações*. Não
podem ser instalados de novo.

## Nome já utilizado

Um mapa a cinzento tem o nome de uma rampa de cores do seu gestor de estilos que o plugin não instalou
(uma que importou ou criou). O plugin nunca a substitui nem a remove. Para instalar o Scientific colour
map no seu lugar, mude o nome da sua rampa de cores ou apague-a no gestor de estilos e volte a abrir a
janela do plugin.

## Usar os mapas de cores no QGIS

Depois de instalados, os mapas aparecem nas listas de rampas de cores do QGIS, como os incluídos no
QGIS:

- **Raster**: *Propriedades da camada → Simbologia*, tipo de visualização *Banda simples falsa cor*,
  e depois o mapa em *Rampa de cores*;
- **Vetorial**: *Propriedades da camada → Simbologia*, *Graduado* (mapas contínuos) ou *Categorizado*
  (paletas categóricas), e depois *Rampa de cores*;
- **Gestor de estilos**: o grupo inteligente *Scientific Color Maps v9* lista-os todos.

*Inverter rampa de cores*, no menu da rampa, inverte um mapa.

## Configurações

*Plugins → Scientific Color Maps V9 → Configurações* (ou *Configurações → Opções… →
Scientific Color Maps V9*) abre a página de configurações:

- **Modo de depuração**: escreve mais mensagens no painel de registo do QGIS (separador
  *Scientific Color Maps V9*);
- **Reportar um problema**: abre um novo relatório no GitHub, com o seu sistema e as versões do QGIS e
  do plugin já preenchidos;
- **Restaurar as configurações padrão**.
