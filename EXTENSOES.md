# Extensões no Kyzi para Windows

Abra **Extensões → Recomendações**, revise as permissões e clique em **Instalar extensão**. Recarregue as abas abertas. Para fixar o ícone, use o alfinete em **Instaladas**. Janelas privativas ficam sem extensões.

## Como usar o AdGuard

Abra **Configurações → Privacidade e segurança → AdGuard**. Na primeira vez, clique em **Revisar instalação**, confira as permissões e confirme a instalação da extensão oficial. Aguarde o carregamento das listas. Para pausar ou reativar a proteção, use **Usar o AdGuard para bloquear anúncios**. Recarregue as páginas que já estavam abertas.

## Compatibilidade

A coluna de resultados indica a versão conferida em cada caso. Na 0.3.0 Beta, os testes usaram o WebView2 do Windows 11 x64 com um perfil temporário. O teste do painel usou uma extensão local e conferiu a aba ativa após recarregar, a abertura de opções e os limites de acesso em páginas internas. O player recebeu duas falas de uma extensão de teste MV3 e atualizou a legenda após um salto.

| Extensão | Onde encontrar | Resultado e limites |
| --- | --- | --- |
| TWP 10.2.5.0 | **TWP · Tradutor**, incluído no Kyzi | Conferimos o painel em 13 idiomas e a tradução no dispositivo do inglês para o português. |
| uBlock Origin Lite | **Chrome Web Store → Adicionar ao Kyzi** | No Kyzi 0.2.4, o painel reconheceu o site e o nível de filtragem e reutilizou a aba de opções. |
| AdGuard | **Privacidade e segurança** ou **Extensões** | No Kyzi 0.4.14, a instalação, a pausa, a reativação e a abertura das opções foram verificadas com o AdGuard 5.6.4. |
| Legenda PT Instant | Importe o ZIP da edição para Kyzi | O painel reconheceu a faixa PT-BR de um vídeo local e ativou um SRT. O teste simulou a seleção do arquivo e não avaliou buscas em sites. |
| SponsorBlock | O atalho pesquisa na Chrome Web Store | Instalação e salto de trechos no YouTube sem teste. |

No teste local do AdGuard, a primeira página carregou dois scripts com a proteção desligada. Após reativá-la, o script de controle carregou e o de publicidade foi bloqueado. O resultado pode variar em sites reais. O bloqueio do uBlock Origin Lite não foi medido.

## Tradução de páginas

1. Ative **TWP · Tradutor** em **Extensões → Recomendações**.
2. Em **Configurações → Idioma e tradução**, escolha **Traduzir para**. A busca aceita o nome traduzido, o nome no próprio idioma, o nome em português ou inglês e o código do idioma.
3. Para usar o Bergamot da Mozilla, marque **Traduzir no dispositivo**. Recarregue as páginas abertas e clique no botão do tradutor ao lado do endereço.

O modo local oferece 58 destinos. Na primeira tradução, o Kyzi precisa de internet para buscar os arquivos do idioma. Ele verifica esses arquivos e os guarda no perfil. Algumas combinações usam o inglês como etapa intermediária e precisam de dois modelos. Se o par não estiver disponível, o Kyzi avisa e mantém o texto no dispositivo. Sem os modelos salvos, será preciso baixá-los novamente.

No modo online, o TWP lista 270 destinos. O serviço escolhido recebe o texto, inclusive nas traduções automáticas. A disponibilidade varia conforme o provedor. A tradução da página principal exclui quadros incorporados. As regras por site e idioma ficam em **Idioma e tradução**.

## Outros pacotes

- Prefira **Manifest V3 para Chromium**. Use a Chrome Web Store ou importe um ZIP ou uma pasta com a extensão. O [WebView2](https://learn.microsoft.com/en-us/microsoft-edge/webview2/reference/win32/icorewebview2profile7) pode limitar recursos e controles.
- **Manifest V2** aparece para revisão com um aviso. O funcionamento no WebView2 não foi confirmado.
- O Kyzi não instala **XPI do Firefox**. APIs exclusivas do Firefox podem falhar. Pacotes MV3 que dependem de scripts ou de uma página em segundo plano sem `service_worker` são recusados.

### Importar extensões e abrir o painel lateral

Em **Extensões → Importar ZIP ou CRX**, você pode escolher um CRX3 assinado. O Kyzi confere a assinatura e o identificador antes de mostrar a revisão. Confira também a origem e as permissões. Um pacote pode ser assinado por alguém que você desconhece. Se o identificador já estiver no perfil, a instalação será interrompida para preservar a extensão existente.

O ZIP pode ter várias pastas externas, desde que haja uma única extensão identificável. Se houver mais de uma, extraia o ZIP e use **Escolher pasta** na pasta da extensão desejada.

Clique com o botão esquerdo no ícone fixado para abrir o menu da extensão. Com o botão direito, você pode escolher **Abrir painel lateral** e **Opções** quando a extensão oferecer esses recursos.

Se o painel não identificar o site, confira o acesso da extensão e deixe apenas uma aba com o mesmo endereço. A instalação de atualizações é manual. Em **Extensões → Atualizações**, é possível consultar novas versões do TWP e do AdGuard.
