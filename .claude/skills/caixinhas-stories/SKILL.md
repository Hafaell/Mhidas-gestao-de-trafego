---
name: caixinhas-stories
description: Use quando o gestor pedir para ver, checar ou baixar as caixinhas de pergunta dos stories de um ou mais clientes ou de qualquer perfil do Instagram ("baixa as caixinhas do @fulano", "o Dr. X tem caixinha de pergunta hoje?", "puxa os stories da Clínica Y", "caixinhas do Gustavo Samico", "tem caixinha hoje?", "caixinhas de todos os clientes"). Recebe o nome do cliente ou o @ do Instagram. No Claude Code (computador do gestor) despacha um agente coletor-caixinhas por cliente, em paralelo; no Claude na nuvem (Claude Duet / claude.ai) usa o conector Meta Ads.
---

# Caixinhas de pergunta dos stories

## Qual procedimento usar (regra do gestor, 11/12/2026)

- **Claude Code no computador do gestor** (tem a extensão Claude in Chrome e o PowerShell): siga o procedimento abaixo, do Passo 1 ao Passo 3, como sempre. Ele já funciona; não mude.
- **Claude na nuvem** (app Claude Duet ou claude.ai, sem o Chrome do gestor): pule para **"Procedimento na nuvem"**, no fim deste arquivo.

## Procedimento do Claude Code

Esta skill é a **despachante**. Ela descobre o @ de cada cliente, chama um agente **`coletor-caixinhas` por cliente, todos ao mesmo tempo**, e junta as respostas numa tabela. Quem olha o Instagram e baixa é o agente (`.claude/agents/coletor-caixinhas.md`): ele vê os stories no Chrome logado do gestor, identifica a caixinha por print e **só se houver caixinha** baixa o story pelo Spector para `Downloads\<usuario>\`.

O gestor chamar a skill com um nome já autoriza baixar as caixinhas desse perfil. Story sem caixinha nunca é baixado.

**Aviso (diga na primeira vez da sessão):** para ver o story, o agente clica em "Ver story" e a conta do gestor aparece na lista de quem viu o story do cliente. Em vários clientes, isso se repete em todos.

## Passo 1: descobrir o @ de cada cliente

| O gestor passou | @ do Instagram |
|---|---|
| @, link ou usuário (`@gustavosamico.oftalmo`, `instagram.com/gustavosamico.oftalmo`) | Limpe: tire `@`, `https://`, `www.instagram.com/`, `/stories/`, barras e `?...` |
| Só o nome ("Gustavo Samico") | Coluna Instagram da linha de `memoria/CLIENTES-ATIVOS.md` cujo nome bate (sem diferenciar maiúscula nem acento) |
| Só o nome, e não está em `memoria/CLIENTES-ATIVOS.md` | **Pergunte o @ ao gestor.** Não adivinhe o perfil. |

Lista de clientes:
- Nomes ou @ citados: só esses.
- **Sem nome nenhum ("caixinhas de hoje", "tem caixinha hoje?", "roda a caixinha")** (regra do gestor, 24/11/2026): rode **sempre em todos os clientes ativos com a tag Cx** de `memoria/CLIENTES-ATIVOS.md` (seção "Quem tem caixinha de pergunta"; hoje são 13). **Não pergunte** qual lista usar nem peça confirmação: esse pedido já autoriza os lotes.
- "Todos os clientes ativos" (dito explicitamente): os 22 de `memoria/CLIENTES-ATIVOS.md`, incluindo os sem a tag Cx.
- Lista citada à mão com mais de 5 clientes: confirme a lista com o gestor antes (regra do CLAUDE.md sobre ações em massa).

**Pré-checagem (uma vez por sessão, antes de despachar):** `tabs_context_mcp` com `createIfEmpty: true` para ver se a extensão Claude in Chrome está conectada. Se falhar, pare e avise o gestor (extensão desconectada ou Chrome fechado). Não despache agentes assim.

## Passo 2: despachar os agentes em paralelo

Faça **todas** as chamadas `Agent` na **mesma mensagem**, uma por cliente, com `subagent_type: "coletor-caixinhas"`. Prompt (só isto):

```
Usuário: <@ sem o @>
Cliente: <nome>
```

**Lotes de até 5 clientes ao mesmo tempo.** Cada agente abre uma aba própria no Chrome e todos dividem a mesma conta do Instagram; muitas abas juntas podem travar o Chrome ou fazer o Instagram limitar a conta [Adivinhando: o limite de 5 é prudência, ainda não foi testado]. Com mais de 5 clientes, despache um lote, espere as respostas e despache o próximo. O gestor pode pedir outro tamanho de lote.

Os agentes se organizam sozinhos para não baixar um arquivo do outro (fila de download em `trava-download.ps1`); você não precisa fazer nada.

**Entre um lote e outro não mostre tabela nem resumo parcial** (regra do gestor, 24/11/2026): no máximo uma frase curta de andamento. O resumo vem uma vez, no fim de todos os lotes.

## Passo 3: juntar as respostas (uma vez, no fim)

Cada agente devolve: cliente, status, stories ativos, caixinhas (posição, foto/vídeo, aberta/resposta, texto), caminho dos arquivos, dúvidas, pendências e se deixou a aba aberta. Entregue ao gestor, nesta ordem:

1. **Primeira frase:** se há ou não caixinha hoje. Se houver, para cada caixinha: cliente, posição, foto/vídeo, aberta/resposta, texto da pergunta e caminho completo (`C:\Users\Rafael\Downloads\<usuario>\...`).
2. **Uma tabela só**, com **apenas os clientes que têm stories ativos**: cliente, stories ativos (com fotos/vídeos) e se tem caixinha (sim/não). Ordene do que tem mais stories para o que tem menos.
3. **Clientes sem story ativo não entram na tabela.** Diga só numa linha abaixo quantos são e quais (nomes).
4. **Conferências incompletas** (print único, trecho de vídeo não visto, "não conferido", "dúvida"): lista curta, uma linha por cliente.
5. **Abas abertas:** diga que ficaram abertas no Chrome, no perfil do Instagram, só as abas dos clientes que têm stories (nomes), para o gestor conferir à mão.
6. Se **algum agente falhou**, ofereça refazer só aquele cliente.

Não repita o relatório de cada agente na íntegra.

## Se o Instagram estiver deslogado

O agente para e devolve `FALHOU (Instagram deslogado)`. Avise o gestor para entrar no Instagram no Chrome (a skill nunca digita senha) e refaça só os clientes que falharam.

## Procedimento na nuvem (Claude Duet / claude.ai)

Testado em 11/12/2026 com @drraphaelkondo (8 stories, todos com caixinha). Não usa Chrome, login no Instagram, Spector nem os `.ps1`.

1. **Clientes:** a mesma lista do Passo 1 (sem nome = os da tag Cx em `memoria/CLIENTES-ATIVOS.md`). A conta de anúncio de cada um está na tabela "Conta de anúncio e links" do mesmo arquivo.
2. **Stories (só leitura):** no conector Meta Ads, `ads_get_ig_accounts(ad_account_id)` dá o `ig_account_id`; `ads_get_ig_media` com filtro `product_type` = `STORY` traz os stories das últimas 24 h, com `media_url`. Não precisa logar no Instagram e a conta do gestor não aparece em quem viu [Provável].
3. **Ver antes de guardar:** baixe cada `media_url` com `curl` para uma pasta temporária (precisa de `*.cdninstagram.com` e `*.fbcdn.net` liberados no Network access do ambiente). Olhe a imagem; em vídeo, tire 3 ou 4 quadros com `ffmpeg` e olhe. A identificação segue a tabela "O que é caixinha de pergunta" de `.claude/agents/coletor-caixinhas.md`. Story sem caixinha é apagado na hora; em dúvida, não guarde e liste como "dúvida".
4. **Pasta por doutor(a):** guarde só os com caixinha em `/mnt/project-files/caixinhas/<data>/<Nome do cliente>/` (ex.: `Dr Raphael Kondo`), como `NN_foto.jpg` ou `NN_video.mp4` (NN = ordem cronológica). Faça um `.zip` de cada pasta para o gestor baixar tudo de uma vez.
5. **Entrega no chat:** o `.zip` de cada cliente e os arquivos como anexos (no máximo 6 por mensagem). Resumo no formato do Passo 3 (sem a parte de abas do Chrome).
6. **Rotina:** roda todo dia por volta das 17h40 (horário de Brasília) no canal midas do Claude Duet.

## Arquivos desta skill

| Arquivo | Para quê |
|---|---|
| `.claude/agents/coletor-caixinhas.md` | O agente de um cliente: ver stories, identificar a caixinha, baixar pelo Spector |
| `mover-stories.ps1` | Move o que baixou de `Downloads` para `Downloads\<usuario>\` |
| `trava-download.ps1` | Fila de download entre agentes paralelos (`pegar` / `soltar`) |

## Histórico do método

O SnapInsta (usado antes) passou a responder "Esse vídeo é privado" mesmo para perfis públicos em 17/11/2026, por isso o método atual usa o Instagram logado do gestor para ver os stories e o Spector para baixar. O Fast Save deixou de ser usado (ele só abria o Spector).

Teste de 17/11/2026 com @drraphaelkondo (2 stories, nenhuma caixinha): o Instagram logado abriu os stories, o print identificou que não havia caixinha, e o link direto do Spector abriu com o campo preenchido e listou os 2 cartões (em ordem diferente da do Instagram). Download de foto pelo Spector funcionou no teste anterior (via Fast Save, mesma página).

Em 17/11/2026 a skill foi dividida em skill (despachante) + agente `coletor-caixinhas`, para rodar vários clientes ao mesmo tempo.

**Ainda não testado:**
- Vários agentes ao mesmo tempo (abas em paralelo no mesmo Chrome; abas em segundo plano podem dar print em branco: o agente trata isso como "não conferido", não como "sem caixinha").
- Clicar em Baixar depois de abrir o link direto do Spector, e baixar **vídeo** pelo Spector.
- A fila de download com dois agentes de verdade (o script foi testado sozinho: pegar, esperar e soltar funcionam).
- O agente novo só aparece depois de reiniciar a sessão do Claude Code (ou recarregar os agentes).
