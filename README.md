<div align="center">

<img src="midia/kyzi.png" width="132" alt="Gatinho do Kyzi na lua turquesa">

# Kyzi Browser — navegador para Windows e Android

**No PC, abas sob demanda. No celular, pesquisa perto do teclado e player por gestos.**

Kyzi is a web browser for Windows and Android. The Windows app uses Rust and Microsoft Edge WebView2. Android uses the system WebView. [English guide](#english-guide)

### Organize suas abas. Continue seus vídeos de onde parou.

[![Instalar o Kyzi](https://img.shields.io/badge/Windows_x64-Instalador-39e6d0?style=for-the-badge&labelColor=26213d)](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.16/Kyzi-Setup-0.4.16.exe)
[![Baixar Kyzi para Android](https://img.shields.io/badge/Android-APK_ARM64-ac9bff?style=for-the-badge&labelColor=26213d)](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/Kyzi.apk)
[![Downloads de versões do Kyzi](https://img.shields.io/github/downloads/Dounty67/Kyzi/total?style=for-the-badge&label=Downloads&color=69e3c0&labelColor=182631)](https://github.com/Dounty67/Kyzi/releases)

**Windows x64**　·　**Android 9+**　·　**13 idiomas**　·　Temas claro, escuro e AMOLED

[Kyzi, navegador para Windows](https://dounty67.github.io/Kyzi/) · [Versão mais recente](https://github.com/Dounty67/Kyzi/releases/latest)

[Baixar só o executável](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.16/Kyzi-0.4.16.exe)　·　[Extensões](EXTENSOES.md)　·　[Privacidade](PRIVACIDADE.md)　·　[Conferir SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.16/SHA256SUMS.txt)

</div>

## Kyzi para Android

A **prévia 5** traz a página inicial animada e a barra de endereço perto do teclado. Digite **yt** para encontrar o YouTube. A seta completa o endereço e você decide quando abrir o site.

[**Baixar APK para Android ARM64**](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/Kyzi.apk)　·　[ARM de 32 bits](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/Kyzi-arm32.apk)　·　[Conferir SHA-256](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/SHA256SUMS.txt)

Requer **Android 9 ou superior**. Abra o APK no celular. Se você já usa uma prévia, toque em **Atualizar** para manter seus dados. A atualização do aplicativo é manual.

<p align="center">
  <img src="midia/android-inicio.png" width="29%" alt="Início do Kyzi no Android com a barra de abas inferior">
  <img src="midia/android-busca.png" width="29%" alt="Sugestões de pesquisa ao digitar yt">
  <img src="midia/android-video.png" width="29%" alt="Configurações do vídeo e das legendas">
</p>

- **Vídeo** · Um toque mostra ou oculta as barras. Dois toques nas laterais pulam dez segundos. Deslize na vertical para mudar o brilho à esquerda e o volume à direita.
- **Navegação e abas** · Escolha como restaurar a sessão e se deseja receber sugestões online do Google.
- **Conta e dados** · Escolha o que guardar e exporte uma cópia local antes de desinstalar. [Privacidade e cópias no Google Drive](https://dounty67.github.io/Kyzi/privacidade-android.html)

## Kyzi para Windows

<img src="midia/nova-aba.png" width="100%" alt="Nova aba do Kyzi com o fundo Crepúsculo, atalhos e o botão Personalizar">

## Como o Kyzi gerencia a memória

Ao restaurar uma sessão, o Kyzi carrega primeiro a aba selecionada. As outras só carregam quando você as abre. Durante a navegação, o grupo ativo varia de duas a sete abas por janela conforme a RAM disponível. Atividades detectadas, como reprodução de mídia, podem manter outras abas ativas.

## Histórico de vídeos

**Encontre o que você assistiu e continue de onde parou.** O Kyzi guarda os vídeos reconhecidos em uma lista própria, com busca por título ou site e o ponto em que você parou.

Abra **Menu → Histórico de vídeos** e clique em um vídeo para retomar. A retomada depende do site.

[![Histórico de vídeos do Kyzi com busca, duração e o ponto salvo de um vídeo](midia/historico-videos.png)](midia/historico-videos.png)

*Histórico de vídeos do Kyzi.*

## O que você pode fazer no Kyzi

| Abas inteligentes | Vídeos com histórico próprio | Backup no seu GitHub |
|:---|:---|:---|
| O Kyzi ajusta o grupo ativo de duas a sete abas por janela conforme a RAM disponível. Reprodução, downloads e impressões detectados podem manter outras abas ativas. | Encontre um vídeo pelo título ou pelo site e retome do ponto salvo. Em páginas compatíveis, abra legendas locais ou estique a imagem sem cortar as bordas. | Guarde seus favoritos em um repositório privado. Você escolhe quando conectar o GitHub e guarda a frase de recuperação. |

## Volte no seu ritmo

Quando você abre o Kyzi de novo, ele pergunta se quer recuperar a sessão. Ao restaurar, a aba selecionada abre primeiro. As outras esperam você clicar. Prefere pular a pergunta? Escolha **Configurações → Geral → Sessão anterior**.

| Reabra suas abas | Veja o consumo de memória |
| --- | --- |
| [![Opções para recuperar a sessão anterior](midia/sessao.png)](midia/sessao.png) | [![Consumo estimado e processos compartilhados](midia/memoria.png)](midia/memoria.png) |
| O Kyzi lembra a ordem das abas e qual estava em uso. | Em **Mais ferramentas**, consulte o uso de memória e suspenda abas em segundo plano. |

## Um player para os sites que você usa

Em **Configurações → Vídeo e legendas**, ative o player. Em vídeos compatíveis, pressione **Ctrl+Shift+U**. Com o player aberto, pressione **F** para alternar a tela cheia. Ajuste a velocidade, carregue uma legenda ou estique a imagem sem cortar as bordas. **Voltar ao site** devolve o vídeo à página.

<div align="center">
<img src="midia/player.gif" width="92%" alt="Demonstração do player com velocidade, faixa de legendas e salto de dez segundos">
</div>

Veja também o [Histórico de vídeos](#histórico-de-vídeos).

## Encontre o que precisa

Use **Ctrl + ,** e pesquise por “RAM”, “cookies” ou “idioma”. Em **Idioma e tradução**, escolha separadamente o idioma do Kyzi, a preferência que ele comunica aos sites e o destino das traduções.

A interface pode seguir o Windows ou usar português do Brasil, inglês, espanhol, francês, alemão, italiano, neerlandês, polonês, russo, turco, coreano, japonês ou chinês simplificado. A interface muda na hora. Para aplicar o idioma dos sites, feche todas as janelas do perfil e abra o Kyzi de novo. Cada site decide como usar essa preferência.

| Quero… | Onde encontrar |
| --- | --- |
| Trazer favoritos e histórico | **Importar dados** → escolha o navegador, o perfil e as categorias. Alguns sites exigem novo login. |
| Fixar uma extensão | **Extensões → Instaladas** → clique no alfinete. [Confira a compatibilidade](EXTENSOES.md). |
| Traduzir páginas | Ative **TWP · Tradutor** em **Extensões → Recomendações**. Para manter o texto no computador, ative **Traduzir no dispositivo** em **Idioma e tradução** e recarregue a página. [Como funciona](EXTENSOES.md#tradução-de-páginas). |
| Guardar os favoritos em outro PC | **Perfis e sincronização** → conecte o GitHub e guarde a frase de recuperação. O backup privado é opcional. |
| Escolher o que apagar ao sair | **Privacidade e segurança → Limpar ao fechar**. A opção começa desligada. |

<details>
<summary><strong>Instalação, atualização e remoção</strong></summary>

O Kyzi usa o [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) para exibir sites. Caso o componente esteja ausente, instale a versão Evergreen x64 da Microsoft.

1. Feche o Kyzi depois de salvar seu trabalho. Baixe o instalador na página de versões.
2. Confira a origem e o [SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.16/SHA256SUMS.txt) do arquivo. Os executáveis desta beta não têm certificado Authenticode. O Windows pode mostrar “Editor desconhecido”.
3. Escolha os atalhos e clique em **Instalar**. A instalação vale para o seu usuário do Windows. O executável avulso também grava o perfil no PC.
4. Para remover a versão instalada, use **Configurações do Windows → Aplicativos → Aplicativos instalados → Kyzi → Desinstalar**.

**Atualizar o Kyzi.** Abra **Configurações → Atualizações** e escolha **Verificar agora**. Com a verificação automática ligada, o Kyzi também avisa quando encontra uma nova versão. Antes de instalar, o navegador confere a assinatura interna da atualização.

**Atualizar o motor.** A Microsoft distribui as atualizações do WebView2. Quando uma versão nova está pronta, escolha **Reiniciar agora** ou **Mais tarde**. Se adiar, o aviso fica disponível em **Configurações → Atualizações**. Salve o que estiver editando antes de reiniciar, pois as páginas serão recarregadas.

</details>

## English guide

**Android 9 or later** · [Download the ARM64 APK](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/Kyzi.apk) or [the 32-bit ARM version](https://github.com/Dounty67/Kyzi/releases/download/android-v0.4.16-preview.5/Kyzi-arm32.apk). Install over your previous preview to keep your data.

Kyzi uses Microsoft Edge WebView2 (Chromium) to display websites. This is the official distribution repository for the Windows x64 beta. Personal and internal use is free under the [proprietary license](LICENSE).

- **[Download Kyzi for Windows](https://github.com/Dounty67/Kyzi/releases)** and compare the installer’s SHA-256 checksum with the file in the same release. Beta executables do not have an Authenticode signature. If needed, install the [WebView2 Evergreen x64 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).
- **Memory management.** Lazy loading restores the selected tab first. Kyzi adjusts the active group to two through seven tabs per window based on available RAM. Playback, downloads and printing can keep additional tabs active. You can also suspend background tabs manually.
- **Video history.** Search by title or website and resume playback where you left off on supported sites. The optional player supports local subtitles and playback speed controls.
- **Languages.** The interface supports 13 languages. With TWP enabled, you can translate pages on your device after downloading the language files.
- [Official website in English](https://dounty67.github.io/Kyzi/en/).

---

<div align="center">

[Versões](https://github.com/Dounty67/Kyzi/releases)　·　[Privacidade](PRIVACIDADE.md)　·　[Licença](LICENSE)　·　[Avisos de terceiros](AVISOS.txt)

**© 2026 Dounty67 · Todos os direitos reservados**

Uso pessoal ou interno gratuito sob [licença proprietária](LICENSE). Os componentes de terceiros mantêm suas próprias licenças.

</div>
