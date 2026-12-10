# Faz a prova AI

App web de simulados e treino para concursos do Banestes (FCC): **Analista de TI – Desenvolvimento de Sistemas**
(edital 01/2027) e **Técnico Bancário** (edital 01/2026, nível médio). O concurso é escolhido ao criar o perfil. Monta provas na proporção do edital, corrige com a nota oficial, guarda o histórico,
mostra a evolução e mantém um caderno de erros com revisão espaçada.

- **Site final:** https://leaobtw.github.io/Faz-a-prova-ai/
- **Homologação:** https://leaobtw.github.io/Faz-a-prova-ai/homolog/ (versão em teste; mostra a faixa
  "HOMOLOGAÇÃO" e guarda o histórico separado do site final)

> **In English:** offline-first exam-prep web app for a Brazilian bank's public selection exam (FCC). It builds mock exams weighted by the official syllabus, scores them with the official formula, tracks progress and keeps a spaced-repetition error notebook. Plain HTML/CSS/JS with no dependencies, deployed to GitHub Pages with a staging environment; Python tooling imports and validates a bank of 900+ questions in CI. Built with AI pair programming; see [How I built it](#como-construí--how-i-built-it).

É HTML + CSS + JavaScript puro, sem dependências nem CDN: funciona no GitHub Pages, no celular e offline,
abrindo o `index.html` de um clone local.

## O que tem

| Modo | Como funciona |
|---|---|
| Simulado completo | 80 questões (30 Gerais + 50 Específicos por eixo), cronômetro de 4 h, folha de respostas, correção só ao entregar. |
| Mini-simulado | 20 ou 40 questões na mesma proporção, 3 min por questão. |
| Treino | Por matéria, eixo, tópico ou origem; mostra o gabarito, o comentário e o link da apostila logo após responder. Aceita itens Certo/Errado. |
| Caderno de erros | Cada erro volta em 1, 3 e 7 dias; sai depois de 2 acertos seguidos. |
| Refazer prova real | Banestes 2021 (FGV) e 2024 (Instituto ACCESS) completas, na ordem original. |

Correção: **Nota = (Gerais + 2 × Específicos) ÷ 3**, cada bloco de 0 a 10 (mínimo 6,00), também em pontos de 90
(Gerais 1, Específicos 1,2), posição aproximada no resultado de 2024, desempenho por matéria, eixo e tópico,
tempo por questão, respostas trocadas e marcações ("chutei", "revisar", "acho que o gabarito está errado").

Histórico: fica no navegador (`localStorage`), com perfis por nome. Em **Dados** dá para exportar/importar
JSON (backup ou levar para outro aparelho). No Chrome/Edge do computador, dá para escolher uma pasta do vault
do Obsidian: a cada simulado o app grava `historico.json`, `Painel.md` e `AAAA-MM-DD Simulado NN.md`.
Em qualquer navegador há o botão **Baixar nota .md** no resultado.

## Como usar

1. Abra o site (ou o `index.html` local).
2. Crie seu perfil escolhendo o concurso (na primeira visita o app pede isso). Cada perfil é **pessoa + concurso**: para estudar outro concurso, crie outro perfil pelo seletor do topo.
3. Comece por um mini-simulado ou treino; faça o simulado completo com 4 h livres.
4. Depois de cada simulado, baixe a nota `.md` (ou deixe gravar na pasta do vault) e revise as erradas
   pelo link da apostila.
5. Em **Desempenho** veja os pontos fortes e fracos: acerto por matéria/eixo (ordenado pelos pontos que cada um
   custa na prova), tópicos para reforçar, tópicos em que você vai bem e o que ainda não treinou, com botão
   **Treinar** em cada linha. Fraco = abaixo da nota mínima do edital; forte = a partir da meta de nota.
6. Exporte o histórico de vez em quando (Dados → Exportar).

Atalhos na prova e no treino: teclas **A–E** (ou 1–5) marcam a alternativa; **← →** navegam.

## Como construí / How I built it

Fiz o projeto com programação assistida por IA (Claude), trabalhando como dono do produto e revisor. O que foi meu:

- **Produto:** a ideia, os modos de estudo (simulado, mini, treino, caderno de erros, prova real) e o que cada tela mostra.
- **Regras do edital:** proporção de questões por bloco e eixo, fórmula da nota oficial, nota mínima e meta.
- **Dados:** o esquema do banco de questões (`docs/esquema.md`) e o fluxo de correções sem reimportar (`banco/correcoes.js`).
- **Qualidade:** dividi a criação e a conferência das questões em etapas separadas; todo código de "qual a saída" foi executado de verdade (Python, Java, C, C#, PHP, SQL no PostgreSQL) e comparado com o gabarito, e o validador roda no CI em todo PR (`.github/workflows/validar.yml`).
- **Publicação:** fluxo branch → homologação → produção no GitHub Pages, com histórico separado em cada ambiente.

*I built this with AI pair programming (Claude), acting as product owner and reviewer: I defined the features and scoring rules, designed the question data model, set up a verification pipeline where every code-output question is actually executed and checked in CI, and run the staging → production release flow on GitHub Pages.*

## Rodar localmente

Não precisa instalar nada:

```
git clone https://github.com/LeaoBTW/Faz-a-prova-ai.git
```

e abra `index.html` no navegador (duplo clique). Se preferir um servidor local:
`python3 -m http.server` na pasta e acesse http://localhost:8000.

## Branches e publicação

```
branch de trabalho ──PR──► homolog ──(teste no /homolog/)──PR──► main ──► site final
```

- Cada tarefa (ex.: `agente1-app-e-importacao`, `variacoes-gerais`) abre PR para **`homolog`**.
- Depois de testar em https://leaobtw.github.io/Faz-a-prova-ai/homolog/, abre-se PR de `homolog` para **`main`**.
- O workflow `.github/workflows/pages.yml` roda em push para `main` ou `homolog` (ou manualmente): faz checkout
  dos dois branches, monta `_site` com a `main` na raiz e a `homolog` em `_site/homolog/` (sem `.git`, `.github`,
  `tools` e `docs`) e publica no GitHub Pages. Em *Settings → Pages*, a fonte deve ser **GitHub Actions**.
- O workflow `.github/workflows/validar.yml` roda o validador do banco em todo push e pull request.

## Banco de questões

Hoje: **912 questões** importadas das fontes originais (apostila módulos 01–07, provas reais 2021 e 2024,
Simulado FCC 1). Detalhes, contagens e as cotas de variações em
[`docs/relatorio-importacao.md`](docs/relatorio-importacao.md).

### Adicionar ou corrigir questões

1. Edite o arquivo da matéria/eixo em `banco/` (ou o seu arquivo de variações) seguindo
   [`docs/esquema.md`](docs/esquema.md). O objeto em `BANCO.push(...)` deve ser JSON válido.
2. Use um id novo e único (variações: sufixo `V`, ex. `ESP-BD-V001`) e `status: "rascunho"` até a revisão.
3. Rode o validador:
   ```
   python3 tools/validar_banco.py
   ```
4. Abra o `index.html` e confira a questão no modo Treino.

### Reimportar das fontes

```
python3 tools/importar.py --fontes CAMINHO/DA/PASTA
```

A pasta deve ter `apostila/` (os `.md` dos módulos 01–07) e `provas/` (os três simulados e a imagem
`2024 - Q16 curva S.png`). O importador reescreve `banco/gerais-*.js`, `banco/esp-*.js`,
`banco/textos-base.js`, `img/` e `docs/relatorio-importacao.md`. Não toca nos arquivos `variacoes-*.js`.
Atenção: correções feitas à mão nos arquivos importados são perdidas ao reimportar.

## Estrutura

```
index.html                 o app (carrega os scripts abaixo, sem dependências externas)
app/                       util, markdown, dados, armazenamento, sorteio, correcao, grafico, telas, main + estilo.css
config/
  banestes-2027-analista-ti.js       estrutura da prova, eixos, pesos, tempo, mínimo e posições de 2024
  banestes-2026-tecnico-bancario.js  prova do Técnico Bancário (nível médio)
banco/
  gerais-lp.js, gerais-rle.js, gerais-atualidades.js, gerais-etica.js
  esp-<eixo>.js            um arquivo por eixo dos Específicos
  variacoes-gerais.js, variacoes-esp-a.js, variacoes-esp-b.js   variações (agentes 2–4)
  reforco.js                              inéditas de reforço para temas com poucas questões (tools/reforco/gerar.py)
  topicos.js               mapa de temas unificados, aplicado ao carregar (tools/topicos.py)
  textos-base.js           textos compartilhados por várias questões
  tecnico-bancario.js      quais questões valem para o Técnico Bancário e em qual matéria (tools/tecnico_bancario.py)
img/                       figuras das questões
tools/
  importar.py              importador das fontes (Markdown do vault)
  catalogo.py              matérias, eixos e classificação das provas e seções da apostila
  relatorio.py             gera docs/relatorio-importacao.md
  validar_banco.py         validador do banco (usado no CI)
docs/
  esquema.md               formato das questões
  relatorio-importacao.md  contagens, dúvidas e cotas de variação
.github/workflows/         validar.yml (CI do banco) e pages.yml (publicação main + homolog)
```

O histórico de respostas **não** vai para o repositório: fica no navegador e, se você quiser, no vault.

## Técnico Bancário (edital 01/2026)

Prova de 70 questões em 4 h: Gerais (peso 1) com Língua Portuguesa 10, Matemática/Raciocínio Lógico 10,
Atualidades do Mercado Financeiro 5 e Ética, Compliance e ESG 5; Específicos (peso 2) com Conhecimentos
Bancários e Securitários 15, Matemática Financeira 5, Probabilidade e Estatística 5, Informática e
Comportamentos Digitais 5 e Vendas, Negociação e Atendimento 10. Configuração em
`config/banestes-2026-tecnico-bancario.js`.

O perfil reaproveita as questões do banco do Analista que cabem no edital de nível médio, cada uma na matéria
do Técnico (ex.: juros e descontos em Matemática Financeira; CMN, produtos e PLD/Coaf em Conhecimentos
Bancários; LGPD e golpes digitais em Informática). Quem decide é `tools/tecnico_bancario.py`, que grava
`banco/tecnico-bancario.js` (`{id: sigla da matéria}`); o app aplica numa cópia da questão, então o perfil de
TI continua igual. Depois de mudar questões ou regras, rode `python3 tools/tecnico_bancario.py` (o CI roda com
`--conferir`). Questões criadas só para o Técnico usam `"concursos": ["banestes-2026-tecnico-bancario"]` e o nome
da matéria do Técnico: são geradas por `tools/tecnico/gerar.py` a partir de `tools/tecnico/dados_*.py`
(320 inéditas de Vendas, Bancários/Securitários, Informática e Estatística em `banco/tb-ineditas.js`, e a prova
real FGV 2023 do cargo em `banco/tb-prova-2023.js`, no modo "Refazer prova real"). Ao todo o perfil tem cerca de
1.100 questões. Questões da prova de 2023 que dependem de figura ficam só no modo prova real.

## Psicologia (perfil temporário)

Perfil de estudo (não é concurso) com **105 questões** criadas a partir da "Apostila Geral de Revisão — Psicologia",
uma matéria por disciplina da apostila (Psicologia Social histórica e de intervenção, Trabalho, Pesquisa,
Conhecimentos Gerais, Desenvolvimento Humano, Educação Inclusiva, Processos Psicológicos Básicos e Ética).
Simulado completo de 40 questões em 2 h; nota = acertos ÷ questões × 10. Configuração em `config/psicologia.js`;
questões em `banco/psicologia.js`, geradas por `python3 tools/psicologia/gerar.py` a partir de
`tools/psicologia/questoes.py` (a alternativa certa é escrita primeiro e o gerador distribui o gabarito entre A–E;
o CI roda com `--conferir`).

### Ocultar (preferível a excluir)

Qualquer concurso pode ser escondido sem perder nada: basta pôr `oculto: true` na config (por exemplo em
`config/psicologia.js`) e publicar. Ele some das listas de concursos e do seletor de perfil, mas as questões
continuam nos arquivos e os perfis dele continuam guardados no navegador de cada pessoa (o "Exportar todos os
perfis" inclui esses perfis, e a tela Dados mostra quantos estão ocultos). Para trazer de volta, é só tirar o
`oculto`. Se a pessoa só tinha perfis ocultos, o app abre a criação de um novo perfil, sem apagar os antigos.

### Exclusão (manual)

O perfil é temporário e será apagado à mão quando não for mais usado: remover `config/psicologia.js`,
`banco/psicologia.js` e `tools/psicologia/`, tirar as duas linhas `<script>` deles do `index.html`, validar e
publicar em `homolog` e `main`. Como a config tem `temporario: true`, os navegadores que tinham um perfil
Psicologia apagam esse perfil local na próxima abertura (em vez de migrá-lo para outro concurso).

## Adicionar outro concurso

1. Copie `config/banestes-2027-analista-ti.js` para `config/<id>.js` e ajuste: `id`, `nome`, `nome_curto`, `instituicao`, `cargo`, banca, data, tempo, nota mínima e `blocos` (quantos quiser, cada um com `peso`, `pontos_por_questao`, `materias` e, se a matéria for dividida, `eixos`). Opcionais: `historico` (resultado de um concurso anterior para a posição aproximada), `provas_reais`, `nota_edital`, `tags_obsidian`, `formula_texto` e `tem_apostila: false`. A nota é a média ponderada das notas dos blocos (0 a 10) pelos pesos.
2. Carregue o arquivo no `index.html` (junto dos outros `config/*.js`).
3. Marque as questões que valem para ele no campo `concursos` (questões sem esse campo valem para todos os concursos). Questões de um tópico em comum podem ser reaproveitadas listando os dois ids.
4. Ele aparece automaticamente na tela de criação de perfil, agrupado pela instituição.
5. Os scripts `tools/importar.py` e `tools/validar_banco.py` ainda conhecem só as matérias do Banestes; ao adicionar o primeiro outro concurso, inclua as matérias dele em `tools/catalogo.py`.

O teste `tools/verificacao/teste_multi_concurso.js` roda o app com um concurso fictício (3 blocos com pesos diferentes, eixos só em um bloco, sem histórico e sem provas reais) para garantir que nada depende do Banestes.
