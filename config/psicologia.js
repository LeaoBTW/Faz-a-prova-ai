/*
 * Perfil TEMPORÁRIO: Psicologia (revisão geral a partir da "Apostila Geral de Revisão — Psicologia").
 * As questões estão em banco/psicologia.js, gerado por tools/psicologia/gerar.py.
 *
 * Exclusão agendada: qualquer pessoa pode agendar (botão de lixeira na tela inicial do perfil) ou cancelar.
 * O estado fica no servidor (config/servidor.js + supabase/exclusao-agendada.sql). Vencido o prazo, o app
 * esconde o perfil e apaga os perfis locais dele, e o workflow .github/workflows/exclusao-agendada.yml
 * apaga de verdade os arquivos listados em "arquivos" (tools/excluir_temporario.py).
 */
window.CONFIGS = window.CONFIGS || {};
window.CONFIGS["psicologia"] = {
  id: "psicologia",
  nome: "Psicologia",
  nome_curto: "Psicologia",
  instituicao: "Psicologia",
  cargo: "Psicologia",
  descricao: "Revisão geral da apostila: Psicologia Social, Trabalho, Pesquisa, Desenvolvimento, Inclusão, Processos Básicos e Ética",
  banca: null,
  edital: null,
  data_prova: null,
  tem_apostila: false,
  tempo_min: 120,               // simulado completo: 40 questões em 2 horas
  minutos_por_questao_mini: 3,
  nota_minima: 6.0,
  meta_nota: [7.0, 8.0],
  desconto_por_erro: false,
  alternativas: 5,

  // Um bloco só; cada disciplina da apostila é uma matéria (cotas por simulado completo de 40 questões).
  blocos: [
    {
      id: "psicologia", nome: "Psicologia", peso: 1, pontos_por_questao: 1,
      materias: [
        { nome: "Psicologia Social: Aspectos Históricos e Epistemológicos", questoes: 5, sigla: "HIS" },
        { nome: "Psicologia Social: Perspectivas de Intervenção", questoes: 5, sigla: "INT" },
        { nome: "Psicologia Social e do Trabalho", questoes: 5, sigla: "TRA" },
        { nome: "Prática de Pesquisa em Psicologia Social", questoes: 5, sigla: "PES" },
        { nome: "Conhecimentos Gerais", questoes: 3, sigla: "CG" },
        { nome: "Desenvolvimento Humano", questoes: 5, sigla: "DH" },
        { nome: "Psicologia e Educação Inclusiva", questoes: 4, sigla: "EI" },
        { nome: "Processos Psicológicos Básicos", questoes: 4, sigla: "PPB" },
        { nome: "Ética Profissional e Cidadania", questoes: 4, sigla: "ETI" }
      ]
    }
  ],
  formula_texto: "Nota = acertos ÷ questões × 10",
  pontos_total: 40,

  tags_obsidian: ["psicologia"],
  historico: null,
  provas_reais: [],
  caderno: { intervalos_dias: [1, 3, 7], acertos_para_sair: 2 },

  // Perfil temporário com exclusão agendada (ver app/exclusao.js)
  temporario: true,
  exclusao_dias: 7,
  // apagados pelo workflow quando a exclusão vence (caminhos a partir da raiz do repositório)
  arquivos: ["config/psicologia.js", "banco/psicologia.js", "tools/psicologia"]
};
