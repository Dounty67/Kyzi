# Extensões no Kyzi para Windows

Abra **Extensões → Recomendações**, revise as permissões e clique em **Instalar extensão**. Recarregue as abas abertas. Para fixar o ícone, use o alfinete em **Instaladas**. Janelas privativas ficam sem extensões.

## Como usar o AdGuard

Abra **Configurações → Privacidade e segurança → AdGuard**. Na primeira vez, clique em **Revisar instalação**, confira as permissões e confirme a instalação da extensão oficial. Aguarde o carregamento das listas. Para pausar ou reativar a proteção, use **Usar o AdGuard para bloquear anúncios**. Recarregue as páginas que já estavam abertas.

## Compatibilidade

A coluna de resultados indica a versão conferida em cada caso. Na 0.3.0 Beta, os testes usaram o WebView2 do Windows 11 x64 com um perfil temporário. O teste do painel usou uma extensão local e conferiu a aba ativa após recarregar, a abertura de opções e os limites de acesso em páginas internas. O player recebeu duas falas de uma extensão de teste MV3 e atualizou a legenda após um salto.

| Extensão | Onde encontrar | Resultado e limites |
| --- | --- | --- |
| TWP 10.2.5.0 | **TWP · Tradutor**, incluído no Kyzi | No Kyzi 0.3.0, o painel passou nos cinco idiomas. As regras de tradução por site e idioma persistiram e puderam ser removidas. O envio ao tradutor foi interceptado, sem avaliar a qualidade da tradução. |
| uBlock Origin Lite | **Chrome Web Store → Adicionar ao Kyzi** | No Kyzi 0.2.4, o painel reconheceu o site e o nível de filtragem e reutilizou a aba de opções. |
| AdGuard | **Privacidade e segurança** ou **Extensões** | No Kyzi 0.4.14, a instalação, a pausa, a reativação e a abertura das opções foram verificadas com o AdGuard 5.6.4. |
| Legenda PT Instant | **Importar ZIP** da edição para Kyzi | O painel reconheceu a faixa PT-BR de um vídeo local e ativou um SRT. O teste simulou a seleção do arquivo e não avaliou buscas em sites. |
| SponsorBlock | O atalho pesquisa na Chrome Web Store | Instalação e salto de trechos no YouTube sem teste. |

No teste local do AdGuard, a primeira página carregou dois scripts com a proteção desligada. Após reativá-la, o script de controle carregou e o de publicidade foi bloqueado. O resultado pode variar em sites reais. O bloqueio do uBlock Origin Lite não foi medido.

Ao traduzir, o TWP envia o texto ao serviço escolhido, inclusive nas traduções automáticas. A tradução da página principal exclui os quadros incorporados.

## Outros pacotes

- Prefira **Manifest V3 para Chromium**. Use a Chrome Web Store, **Importar ZIP** ou **Escolher pasta**. No ZIP, o arquivo `manifest.json` deve estar na raiz ou em uma única subpasta. O [WebView2](https://learn.microsoft.com/en-us/microsoft-edge/webview2/reference/win32/icorewebview2profile7) pode limitar recursos e controles.
- **Manifest V2** aparece para revisão com um aviso. O funcionamento no WebView2 não foi confirmado.
- O Kyzi não instala **XPI do Firefox** nem **CRX avulso**. APIs exclusivas do Firefox podem falhar. Pacotes MV3 que dependem de scripts ou de uma página em segundo plano sem `service_worker` são recusados.

Se o painel não identificar o site, confira o acesso da extensão e deixe apenas uma aba com o mesmo endereço. A instalação de atualizações é manual. Em **Extensões → Atualizações**, é possível consultar novas versões do TWP e do AdGuard.
