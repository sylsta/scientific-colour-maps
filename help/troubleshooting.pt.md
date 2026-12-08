# Resolução de problemas

## Um mapa aparece a cinzento: «Nome já utilizado»

O seu gestor de estilos já tem uma rampa de cores com esse nome, que o plugin não instalou. O plugin
não lhe toca. Ver [Nome já utilizado](usage/window.md#nome-ja-utilizado).

## As minhas camadas não mudaram depois de «Atualizar»

É normal: uma camada guarda a sua própria cópia da rampa de cores com que foi simbolizada. Volte a
escolher o mapa na simbologia da camada para usar as cores da versão 9.

## Os mapas não aparecem noutro perfil do QGIS

Os mapas são instalados no gestor de estilos do perfil do QGIS atual. Abra a janela do plugin no outro
perfil e instale-os também aí.

## Um mapa não aparece na janela do plugin

A janela lista os mapas dos Scientific colour maps 9 incluídos no plugin. Os mapas instalados por uma
versão anterior e retirados depois (naviaW, naviaWS) aparecem em *Já não está na versão 9*. Se a lista
estiver vazia e a linha de estado indicar *Diretório não encontrado*, a instalação do plugin está
incompleta: reinstale-o.

## Mensagens e erros

Quando um mapa não pode ser instalado, atualizado ou removido, uma mensagem lista as falhas. Os
detalhes também são escritos no painel de registo do QGIS: *Ver → Painéis → Mensagens de registo*,
separador *Scientific Color Maps V9*. O *modo de depuração* das
[configurações](usage/window.md#configuracoes) acrescenta mais mensagens.

## Reportar um problema

Use o botão *Reportar um problema* da página de configurações: abre um novo relatório no
[GitHub](https://github.com/sylsta/scientific-colour-maps/issues) com o seu sistema e as versões do
QGIS e do plugin já preenchidos. Descreva o que fez, o que esperava e o que aconteceu, e cole as
mensagens do painel de registo.

As perguntas sobre os próprios mapas de cores (as suas cores, um novo mapa) são para o seu autor:
<https://www.fabiocrameri.ch/colourmaps/>.
