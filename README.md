<div align="center">

<img src="midia/kyzi.png" width="132" alt="Gatinho do Kyzi na lua turquesa">

# Kyzi

### Organize suas abas. Continue seus vídeos de onde parou.

[![Instalar o Kyzi](https://img.shields.io/badge/Instalar_Kyzi-21%2C5_MiB-39e6d0?style=for-the-badge&labelColor=26213d)](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.13/Kyzi-Setup-0.4.13.exe)
[![Downloads de versões do Kyzi](https://img.shields.io/github/downloads/Dounty67/Kyzi/total?style=for-the-badge&label=Downloads&color=69e3c0&labelColor=182631)](https://github.com/Dounty67/Kyzi/releases)

**Windows x64**　·　Interface em **Rust**　·　**5 idiomas**　·　Temas claro, escuro e AMOLED

[Baixar só o executável](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.13/Kyzi-0.4.13.exe)　·　[Extensões](EXTENSOES.md)　·　[Privacidade](PRIVACIDADE.md)　·　[Conferir SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.13/SHA256SUMS.txt)

</div>

## Histórico de vídeos

**Encontre o que você assistiu e continue de onde parou.** O Kyzi guarda os vídeos reconhecidos em uma lista própria, com busca por título ou site e o ponto em que você parou.

Abra **Menu → Histórico de vídeos** e clique em um vídeo para retomar. A retomada depende do site.

[![Histórico de vídeos do Kyzi com busca, duração e o ponto salvo de um vídeo](midia/historico-videos.png)](midia/historico-videos.png)

*Captura do Kyzi com um vídeo de teste.*

## Kyzi vs Firefox

<img src="midia/comparativo.svg" width="100%" alt="Kyzi e Firefox no Windows x64. Instaladores de 22,6 e 93,1 MiB. RAM privada com dez abas de 260,5 e 528,3 MiB. Memória comprometida de 657,4 e 855,0 MiB.">

**O que entra no download?** O Firefox inclui seu motor no instalador completo. O Kyzi usa o [WebView2 compartilhado do Windows](https://developer.microsoft.com/microsoft-edge/webview2/). Se ele estiver ausente, será necessário baixá-lo separadamente.

<details>
<summary><strong>Ver os números, as fontes e as condições do teste</strong></summary>

| Medida | Kyzi 0.4.9 | Firefox 162.0.2 | Diferença |
|:---|---:|---:|---:|
| Instalador para Windows x64 | **22,6 MiB** | 93,1 MiB | 75,8% menor |
| RAM privada em repouso | **260,5 MiB** | 528,3 MiB | 50,7% menor |
| Memória comprometida em repouso | **657,4 MiB** | 855,0 MiB | 23,1% menor |

**Download.** Comparamos o [instalador publicado do Kyzi](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.9/Kyzi-Setup-0.4.9.exe) (23.654.400 bytes) com o [instalador completo do Firefox em português do Brasil](https://archive.mozilla.org/pub/firefox/releases/162.0.2/win64/pt-BR/) (97.647.328 bytes), conferido com o [SHA-512 da Mozilla](https://archive.mozilla.org/pub/firefox/releases/162.0.2/SHA512SUMS). A comparação mede o arquivo baixado. O espaço necessário após instalar é diferente.

**Memória.** Usamos o mesmo PC com Windows 11 x64 e perfis temporários sem extensões pessoais. Cada uma das dez páginas locais tinha 1.200 itens e solicitava uma atualização a cada 250 ms. Medimos os processos de cada navegador entre os segundos 70 e 88, sem interação. No Kyzi, sete abas ficaram ativas e três suspensas. Todas voltaram sem recarregar.

A RAM privada mede a memória física de uso exclusivo dos processos. A memória comprometida inclui também o que o Windows pode fornecer pelo arquivo de paginação. Não some as duas medidas.

O Kyzi teve uma rodada e o Firefox teve duas em uma medição anterior. Sites, extensões e tarefas em segundo plano podem mudar os resultados. Os percentuais foram calculados antes do arredondamento.

</details>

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
2. Confira a origem e o [SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.13/SHA256SUMS.txt) do arquivo. Os executáveis desta beta não têm certificado Authenticode. O Windows pode mostrar “Editor desconhecido”.
3. Escolha os atalhos e clique em **Instalar**. A instalação vale para o seu usuário do Windows. O executável avulso também grava o perfil no PC.
4. Para remover a versão instalada, use **Configurações do Windows → Aplicativos → Aplicativos instalados → Kyzi → Desinstalar**.

Quem usa uma versão de testes anterior deve instalar esta versão manualmente uma vez. O canal de atualização agora é próprio do Kyzi. A verificação da assinatura interna dos pacotes de atualização é independente do certificado do Windows.

</details>

---

<div align="center">

[Versões](https://github.com/Dounty67/Kyzi/releases)　·　[Privacidade](PRIVACIDADE.md)　·　[Licença](LICENSE)　·　[Avisos de terceiros](AVISOS.txt)

**© 2026 Dounty67 · Todos os direitos reservados**

Uso pessoal ou interno gratuito sob [licença proprietária](LICENSE). Os componentes de terceiros mantêm suas próprias licenças.

</div>
