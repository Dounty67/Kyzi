<div align="center">

<img src="midia/kyzi.png" width="132" alt="Gatinho do Kyzi na lua turquesa">

# Kyzi

### Organize suas abas. Continue seus vídeos de onde parou.

[![Instalar o Kyzi](https://img.shields.io/badge/Instalar_Kyzi-0.4.9_Beta-39e6d0?style=for-the-badge&labelColor=26213d)](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.9/Kyzi-Setup-0.4.9.exe)
[![Downloads de versões do Kyzi](https://img.shields.io/github/downloads/Dounty67/Kyzi/total?style=for-the-badge&label=Downloads&color=69e3c0&labelColor=182631)](https://github.com/Dounty67/Kyzi/releases)

**Windows x64**　·　Interface em **Rust**　·　**5 idiomas**　·　Temas claro, escuro e AMOLED

[Baixar só o executável](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.9/Kyzi-0.4.9.exe)　·　[Extensões](EXTENSOES.md)　·　[Privacidade](PRIVACIDADE.md)　·　[Conferir SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.9/SHA256SUMS.txt)

<img src="midia/inicio.png" width="100%" alt="Kyzi no tema AMOLED com pesquisa Google e atalhos para favoritos, histórico, extensões e importação">

</div>

## Quanto de RAM o Kyzi usou com 10 abas?

<img src="midia/ram.svg" width="100%" alt="RAM privada em repouso com dez abas. Kyzi 0.4.9 usou 260,5 MiB e Firefox 162.0.2 usou 528,3 MiB.">

No nosso teste local, o Kyzi usou **50,7% menos RAM privada** que o Firefox, uma diferença de 267,8 MiB. Das dez abas, sete ficaram ativas e três foram suspensas. Todas voltaram sem recarregar.

<details>
<summary><strong>Como medimos a memória dos dois navegadores</strong></summary>

Testamos no mesmo PC com Windows 11 x64, perfis temporários sem extensões pessoais e dez páginas locais. Cada página tinha 1.200 itens e solicitava uma atualização a cada 250 ms. Medimos os processos de cada navegador entre os segundos 70 e 88, sem interação.

| Medida em repouso | Kyzi 0.4.9 Beta | Firefox 162.0.2 |
| --- | ---: | ---: |
| RAM privada | **260,5 MiB** | 528,3 MiB |
| Memória comprometida | **657,4 MiB** | 855,0 MiB |

A RAM privada conta a memória física de uso exclusivo dos processos. A memória comprometida inclui o que o Windows se compromete a fornecer, inclusive por meio do arquivo de paginação. Os valores não devem ser somados.

O Kyzi teve uma rodada e o Firefox, duas em uma medição anterior. Sites, extensões e tarefas em segundo plano mudam o resultado. A comparação representa este cenário específico.

</details>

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

O **Histórico de vídeos** guarda o ponto em que você parou. A retomada depende de o site permitir o controle da reprodução. Vídeos protegidos ou com controles próprios podem ter limitações.

## Ache o ajuste pelo nome

Abra as configurações com **Ctrl + ,** e procure por “RAM”, “cookies” ou “idioma”. A interface acompanha o idioma do Windows ou usa sua escolha entre **Português (Brasil), English, Español, 日本語 e 简体中文**.

<div align="center">
<img src="midia/preferencias.gif" width="92%" alt="Tela de histórico e busca por RAM nas configurações do Kyzi">
</div>

| Quero… | Onde encontrar |
| --- | --- |
| Trazer favoritos e histórico | **Importar dados** → escolha o navegador, o perfil e as categorias. Alguns sites exigem novo login. |
| Fixar uma extensão | **Extensões → Instaladas** → clique no alfinete. [Confira a compatibilidade](EXTENSOES.md). |
| Traduzir páginas | Ative **TWP** nas recomendações de extensões. O serviço de tradução recebe o texto a traduzir. |
| Guardar os favoritos em outro PC | **Perfis e sincronização** → conecte o GitHub e guarde a frase de recuperação. O backup privado é opcional. |
| Escolher o que apagar ao sair | **Privacidade e segurança → Limpar ao fechar**. A opção começa desligada. |

## O que mudou na beta 0.4.9

- **Histórico de vídeos mais discreto.** A verificação é periódica. Vídeos muito curtos podem passar sem registro.
- **Abas que se adaptam à memória disponível.** O modo Inteligente mantém de duas a sete abas recentes ativas por janela. As sete recentes ficam protegidas contra descarte automático.
- **Suas tarefas têm prioridade.** Reprodução, downloads e impressões detectados podem manter mais abas ativas. Para abrir uma exceção, clique com o botão direito na aba e escolha **Manter aba ativa**.

<details>
<summary><strong>Instalação, atualização e remoção</strong></summary>

O Kyzi usa o [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) para exibir sites. Caso o componente esteja ausente, instale a versão Evergreen x64 da Microsoft.

1. Feche o Kyzi depois de salvar seu trabalho. Baixe o instalador na página de versões.
2. Confira a origem e o [SHA-256](https://github.com/Dounty67/Kyzi/releases/download/kyzi-v0.4.9/SHA256SUMS.txt) do arquivo. Os executáveis desta beta não têm certificado Authenticode. O Windows pode mostrar “Editor desconhecido”.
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
