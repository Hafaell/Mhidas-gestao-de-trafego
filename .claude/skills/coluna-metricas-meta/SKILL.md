---
name: coluna-metricas-meta
description: Use quando o gestor pedir para criar a coluna de métricas (predefinição de colunas) de um cliente no Gerenciador de Anúncios da Meta, ou quando entrar um cliente novo ("cria a coluna do Dr. Fulano", "cliente novo, monta a coluna de métricas", "coloca minhas métricas na conta da Clínica Y").
---

# Coluna de métricas de cliente novo

Cria na conta de anúncio do cliente uma predefinição de colunas com as métricas padrão do gestor. A lista e a ordem estão em `metricas.md` (mesma pasta). Modelo: predefinição "Dr Rodrigo Domingues".

## Regras

- O pedido do gestor para criar a coluna de um cliente autoriza **só** criar e aplicar essa predefinição. Nunca mexer em campanha, conjunto, anúncio, orçamento, botão de ligar/desligar ou "Conferir e publicar".
- Usar o Chrome logado do gestor (extensão Claude in Chrome). Nunca digitar senha. Se o Facebook pedir login, parar e avisar.
- Se já existir predefinição com o nome do cliente, não sobrescrever nem apagar: avisar o gestor e perguntar.

## Passo 1: dados do cliente

- **Conta de anúncio (act):** tabela "Conta de anúncio e links" de `memoria/CLIENTES-ATIVOS.md`. Cliente novo que não está lá: pedir ao gestor o link do Gerenciador. Não adivinhar a conta.
- **Nome da coluna:** o nome da pessoa ou clínica do cliente, no padrão do exemplo: `Dr Nome Sobrenome`, `Dra Nome Sobrenome` ou o nome da clínica. Se o gestor ditar outro nome, usar o dele.

## Passo 2: criar

**Só cliques e digitação. Nunca usar script (`javascript_tool`) na página:** depois de marcar métricas por script, a janela de salvar trava em "Carregando...". Para cada métrica: clicar três vezes na busca, digitar o nome exato, esperar 2s e clicar no primeiro resultado (o exato). Conferir por print nos nomes genéricos (Ações, Leads, Resultados, Compras) e o contador do painel ao longo do caminho. A altura da janela do navegador pode mudar no meio e deslocar os cliques: se o contador não subir, tirar novo print.

1. Abrir `https://adsmanager.facebook.com/adsmanager/manage/campaigns?act=<conta>`.
2. Conferir no seletor do topo que a conta aberta é a do cliente.
3. Botão **Colunas** (acima da tabela, à direita), depois **Personalizar colunas**.
4. **Primeiro remover todas as colunas que já vierem selecionadas** (o X de cada uma, no painel da direita), mesmo as que estão em `metricas.md`. A janela costuma abrir com as colunas da predefinição em uso.
5. Só depois marcar as métricas de `metricas.md`, usando a busca da janela, na ordem da lista.
6. Conferir a ordem no painel da direita e arrastar o que estiver fora de lugar.
7. **Nunca clicar direto no botão "Salvar".** Clicar na **setinha ao lado de "Salvar"**, escolher **"Salvar como nova predefinição"**, escrever o nome do cliente e confirmar. Antes de confirmar, olhar a tela e ver que é a opção de predefinição nova.

## Passo 3: conferir

- Abrir o botão **Colunas**: o nome do cliente deve aparecer marcado em "Usados recentemente" (o botão em si pode mostrar só "Colunas").
- Ir na aba **Anúncios** (só nela aparecem as 3 classificações e "Veiculação do conjunto de anúncios"), ler os cabeçalhos com `get_page_text` e comparar um por um com `metricas.md`.
- Informar ao gestor: nome criado, conta, quantas das 36 entraram, e quais faltaram ou têm nome diferente. Nunca trocar uma métrica que não achou por outra parecida.

## Situação

Criada em 03/12/2026. No primeiro uso (conta da Dra Ana Carolina França):

- As 36 métricas foram achadas na busca da janela com o nome exato de `metricas.md`, e entram no fim da lista na ordem em que são marcadas. O contador mostra 1 a mais (coluna fixa).
- A janela "Salvar como predefinição de coluna" travou em "Carregando..." nas duas sessões com script (36 métricas e depois só 2) e abriu nas duas só com cliques (1 métrica e 36). Se travar: cancelar, recarregar a página e refazer sem script.
- **Testada com sucesso:** predefinição com as 36 salva e conferida, na ordem, na aba Anúncios.
- Com uma predefinição própria aberta, o botão "Salvar" sobrescreve essa predefinição: usar sempre a setinha.
