<div align="center">

<img src="midia/kyzi.png" width="132" alt="Gatinho do Kyzi na lua turquesa">

# Kyzi Browser — navegador para Windows

**Navegador para Windows x64 com interface em Rust e motor Chromium via Microsoft Edge WebView2.**

Kyzi is a Windows web browser with a Rust interface, adaptive tab management and video resume on supported sites. [English guide](#english-guide)

### Organize suas abas. Continue seus vídeos de onde parou.

[![Instalar o Kyzi](https://img.shields.io/badge/Instalar_Kyzi-21%2C5_MiB-39e6d0?style=for-the-badge&labelColor=26213d)](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.14/Kyzi-Setup-0.4.14.exe)
[![Downloads de versões do Kyzi](https://img.shields.io/github/downloads/Dounty67/Kyzi/total?style=for-the-badge&label=Downloads&color=69e3c0&labelColor=182631)](https://github.com/Dounty67/Kyzi/releases)

**Windows x64**　·　Interface em **Rust**　·　**5 idiomas**　·　Temas claro, escuro e AMOLED

[Kyzi, navegador para Windows](https://dounty67.github.io/Kyzi/) · [Versão mais recente](https://github.com/Dounty67/Kyzi/releases/latest) · [Dados do comparativo](benchmark/README.md)

[Baixar só o executável](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.14/Kyzi-0.4.14.exe)　·　[Extensões](EXTENSOES.md)　·　[Privacidade](PRIVACIDADE.md)　·　[Conferir SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.14/SHA256SUMS.txt)

</div>

## Novidades do Kyzi 0.4.14

- Ative ou pause a extensão oficial do AdGuard em **Configurações → Privacidade e segurança**. Na primeira vez, escolha **Revisar instalação**.
- As abas mudam de cor suavemente quando você alterna entre elas.
- Ao fechar várias abas, a confirmação aparece sobre uma prévia desfocada da página.

## Como o Kyzi gerencia a memória

Ao restaurar uma sessão, o Kyzi carrega primeiro a aba selecionada. As outras só carregam quando você as abre. Durante a navegação, o grupo ativo varia de duas a sete abas por janela conforme a RAM disponível. Atividades detectadas, como reprodução de mídia, podem manter outras abas ativas.

## Histórico de vídeos

**Encontre o que você assistiu e continue de onde parou.** O Kyzi guarda os vídeos reconhecidos em uma lista própria, com busca por título ou site e o ponto em que você parou.

Abra **Menu → Histórico de vídeos** e clique em um vídeo para retomar. A retomada depende do site.

[![Histórico de vídeos do Kyzi com busca, duração e o ponto salvo de um vídeo](midia/historico-videos.png)](midia/historico-videos.png)

*Captura do Kyzi com um vídeo de teste.*

## Comparativo de navegadores

[![Medições de RAM privada, CPU e carga local em sete navegadores no Windows 11](midia/comparativo-navegadores.png)](midia/comparativo-navegadores.png)

Em uma rodada com a mesma página local no Windows 11, **o Kyzi registrou 149,17 MiB de RAM privada e 1,104% da capacidade total de CPU durante a cena WebGL2, com 50,3 ms de carga da página**. A área útil e a escala variaram, e usamos os perfis que já estavam em uso. As médias de RAM e CPU usam dez amostras completas. O tempo de carga vem de uma navegação por navegador.

[Comparativo com gráfico e tabela](https://dounty67.github.io/Kyzi/comparativo/) · [Metodologia e 70 amostras](benchmark/README.md) · [Resultados em CSV](benchmark/resultados.csv)

## O que você pode fazer no Kyzi

| Abas inteligentes | Vídeos com histórico próprio | Backup no seu GitHub |
|:---|:---|:---|
| O Kyzi ajusta o grupo ativo de duas a sete abas por janela conforme a RAM disponível. Reprodução, downloads e impressões detectados podem manter outras abas ativas. | Encontre um vídeo pelo título ou pelo site e retome do ponto salvo. Em páginas compatíveis, abra legendas locais ou estique a imagem sem cortar as bordas. | Guarde seus favoritos em um repositório privado. Você escolhe quando conectar o GitHub e guarda a frase de recuperação. |

<img src="midia/inicio.png" width="100%" alt="Kyzi no tema AMOLED com pesquisa Google e atalhos para favoritos, histórico, extensões e importação">

## Volte no seu ritmo

Quando você abre o Kyzi de novo, ele pergunta se quer recuperar a sessão. Ao restaurar, a aba selecionada abre primeiro. As outras esperam você clicar. Prefere pular a pergunta? Escolha **Configurações → Geral → Sessão anterior**.

| Reabra suas abas | Veja o consumo de memória |
| --- | --- |
| [![Opções para recuperar a sessão anterior](midia/sessao.png)](midia/sessao.png) | [![Consumo estimado e processos compartilhados](midia/memoria.png)](midia/memoria.png) |
| O Kyzi lembra a ordem das abas e qual estava em uso. | Em **Mais ferramentas**, consulte o uso de memória e suspenda abas em segundo plano. |

## Um player para os sites que você usa

Em **Configurações → Vídeo e legendas**, ative o player. Nos vídeos compatíveis, o botão azul abre a tela cheia. Ajuste a velocidade, carregue uma legenda ou estique a imagem sem cortar as bordas. **Voltar ao site** devolve o vídeo à página.

<div align="center">
<img src="midia/player.gif" width="92%" alt="Demonstração do player com velocidade, faixa de legendas e salto de dez segundos">
</div>

Veja também o [Histórico de vídeos](#histórico-de-vídeos).

## Encontre o que precisa

Use **Ctrl + ,** e pesquise por “RAM”, “cookies” ou “idioma”. O Kyzi acompanha o idioma do Windows e permite escolher entre português do Brasil, inglês, espanhol, japonês e chinês simplificado.

| Quero… | Onde encontrar |
| --- | --- |
| Trazer favoritos e histórico | **Importar dados** → escolha o navegador, o perfil e as categorias. Alguns sites exigem novo login. |
| Fixar uma extensão | **Extensões → Instaladas** → clique no alfinete. [Confira a compatibilidade](EXTENSOES.md). |
| Traduzir páginas | Ative **TWP** nas recomendações de extensões. O serviço de tradução recebe o texto a traduzir. |
| Guardar os favoritos em outro PC | **Perfis e sincronização** → conecte o GitHub e guarde a frase de recuperação. O backup privado é opcional. |
| Escolher o que apagar ao sair | **Privacidade e segurança → Limpar ao fechar**. A opção começa desligada. |

<details>
<summary><strong>Instalação, atualização e remoção</strong></summary>

O Kyzi usa o [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) para exibir sites. Caso o componente esteja ausente, instale a versão Evergreen x64 da Microsoft.

1. Feche o Kyzi depois de salvar seu trabalho. Baixe o instalador na página de versões.
2. Confira a origem e o [SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.14/SHA256SUMS.txt) do arquivo. Os executáveis desta beta não têm certificado Authenticode. O Windows pode mostrar “Editor desconhecido”.
3. Escolha os atalhos e clique em **Instalar**. A instalação vale para o seu usuário do Windows. O executável avulso também grava o perfil no PC.
4. Para remover a versão instalada, use **Configurações do Windows → Aplicativos → Aplicativos instalados → Kyzi → Desinstalar**.

Quem usa uma versão de testes anterior deve instalar esta versão manualmente uma vez. O canal de atualização agora é próprio do Kyzi. A verificação da assinatura interna dos pacotes de atualização é independente do certificado do Windows.

</details>

## English guide

Kyzi uses Microsoft Edge WebView2 (Chromium) to display websites. This is the official distribution repository for the Windows x64 beta. Personal and internal use is free under the [proprietary license](LICENSE).

- **[Download Kyzi for Windows](https://github.com/Dounty67/Kyzi/releases)** and compare the installer’s SHA-256 checksum with the file in the same release. Beta executables do not have an Authenticode signature. If needed, install the [WebView2 Evergreen x64 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).
- **Memory management.** Lazy loading restores the selected tab first. Kyzi adjusts the active group to two through seven tabs per window based on available RAM. Playback, downloads and printing can keep additional tabs active. You can also suspend background tabs manually.
- **Video history.** Search by title or website and resume playback where you left off on supported sites. The optional player supports local subtitles and playback speed controls.
- **[Windows 11 browser benchmark](#comparativo-de-navegadores).** The chart shows private memory, CPU and local page load time. Profiles and viewport sizes varied. See the [measurement protocol and dataset](benchmark/README.md). [Official Kyzi website in English](https://dounty67.github.io/Kyzi/en/).

---

<div align="center">

[Versões](https://github.com/Dounty67/Kyzi/releases)　·　[Privacidade](PRIVACIDADE.md)　·　[Licença](LICENSE)　·　[Avisos de terceiros](AVISOS.txt)

**© 2026 Dounty67 · Todos os direitos reservados**

Uso pessoal ou interno gratuito sob [licença proprietária](LICENSE). Os componentes de terceiros mantêm suas próprias licenças.

</div>
