# Privacidade no Kyzi

O Kyzi usa o Microsoft Edge WebView2 para abrir sites. As páginas, extensões e serviços que você escolhe usar podem receber dados de navegação. Consulte também a [documentação de privacidade do WebView2](https://learn.microsoft.com/microsoft-edge/webview2/concepts/data-privacy).

## O que fica no computador

- **Perfis** guardam favoritos, histórico, abas para restauração, configurações e os dados do motor em `%LOCALAPPDATA%\Universe-Browser`. O instalador preserva essa pasta para você poder reinstalar o Kyzi. Em um PC compartilhado, use contas do Windows separadas.
- **Privacidade e segurança** permite limpar categorias por período e configurar a limpeza ao fechar a última janela normal do perfil. A limpeza ao sair exige um encerramento normal. Não conte com ela em caso de travamento ou desligamento forçado.
- **Histórico de páginas** é separado do histórico de vídeos, favoritos e abas salvas. Remover visitas não elimina arquivos baixados, cópias anteriores à sincronização nem revisões do backup remoto. Apagar cookies pode desconectar contas.
- **Recuperação de abas** mantém um registro local da janela principal quando a restauração está habilitada. Guarda endereços, grupos, fixação e aba selecionada. O texto em formulários e os rascunhos da barra de endereço ficam fora desse registro. Ele é removido ao concluir o salvamento normal.
- **Velocidade de vídeo** guarda a sua escolha por site no perfil com histórico ativado. A limpeza de todo o histórico de vídeos também apaga essas escolhas.
- **Janela privativa** abre uma sessão InPrivate do WebView2, sem extensões ou histórico de visitas do Kyzi. Feche todas as janelas privativas após o uso. Os sites, a rede e o provedor ainda podem observar as conexões. Downloads continuam no disco.

## Quando há conexões externas

| Recurso | Destino e controle |
| --- | --- |
| Pesquisa | A busca vai ao serviço escolhido. O padrão é Google. Você pode escolher Bing ou DuckDuckGo. |
| Ícones de favoritos | O Kyzi pode solicitar o ícone diretamente ao domínio HTTPS do site. |
| Tradução | No modo online, o TWP envia o texto ao provedor escolhido, inclusive com regras automáticas. Com **Traduzir no dispositivo**, o Bergamot processa as páginas no computador. O download de modelos informa ao servidor de distribuição da Mozilla os arquivos solicitados e seu endereço IP. Os modelos ficam no perfil. Confira as regras e recarregue as páginas abertas depois de mudar o modo. |
| Extensões | Cada extensão tem permissões próprias. Confira a origem e os sites permitidos antes de instalar. [Ver compatibilidade](EXTENSOES.md). |
| Atualizações | O Kyzi consulta o GitHub para saber se há uma nova versão. Em **Configurações → Atualizações**, você pode escolher a verificação manual. A Microsoft mantém o WebView2 atualizado separadamente. Quando o motor instalado muda, o Kyzi usa um aviso local para oferecer o reinício. |
| Sincronização opcional | A conexão com o GitHub usa o Git Credential Manager do Git para Windows. A criação do repositório privado exige confirmação. |

## Sincronização e recuperação

O Kyzi cifra o arquivo de favoritos e preferências antes de enviá-lo ao repositório privado `universe-browser-sync`. O histórico de páginas é opcional. Cookies, senhas, sessões de sites e extensões instaladas ficam fora do arquivo. O GitHub recebe as informações de conexão e da conta usadas para acessar o repositório.

Guarde a frase de recuperação em outro lugar seguro. Sem essa frase, o Kyzi não consegue recuperar os dados em outro PC. Mantenha o repositório privado. Desconectar o computador interrompe a sincronização, sem apagar o backup ou as revisões anteriores.

**Se você usa mais de um PC**, atualize todos antes de voltar a sincronizar. A partir da 0.3.0, a escolha de guardar histórico, a restauração de abas, as regras por site e as preferências de extensões ficam locais. Clientes antigos podem voltar aos valores padrão. Se houver diferenças, revise a mesclagem para evitar que itens apagados voltem.

## Ao relatar um problema

Use dados de exemplo. Não anexe a pasta de perfil, links de autenticação, cookies, senhas, códigos de acesso ou frases de recuperação. Confira se as imagens mostram contas, títulos de abas ou endereços particulares.
