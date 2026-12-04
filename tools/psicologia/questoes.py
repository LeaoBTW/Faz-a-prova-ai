# -*- coding: utf-8 -*-
"""Questões do perfil temporário "Psicologia", criadas a partir da "Apostila Geral de Revisão — Psicologia".

Cada questão: Q(sigla, seção, dificuldade, enunciado, certa, [4 erradas], explicação).
A alternativa correta é escrita primeiro; gerar.py distribui a posição do gabarito entre A–E.
A explicação não cita letras (a ordem das alternativas é definida pelo gerador).
Só acrescente questões no FIM de cada disciplina, para não renumerar os ids.
"""

# sigla -> nome da disciplina (= matéria no app), na ordem da apostila
DISCIPLINAS = [
    ("HIS", "Psicologia Social: Aspectos Históricos e Epistemológicos"),
    ("INT", "Psicologia Social: Perspectivas de Intervenção"),
    ("TRA", "Psicologia Social e do Trabalho"),
    ("PES", "Prática de Pesquisa em Psicologia Social"),
    ("CG", "Conhecimentos Gerais"),
    ("DH", "Desenvolvimento Humano"),
    ("EI", "Psicologia e Educação Inclusiva"),
    ("PPB", "Processos Psicológicos Básicos"),
    ("ETI", "Ética Profissional e Cidadania"),
]

# seção da apostila -> título (vira o tópico da questão)
SECOES = {
    "1.1": "O que é Psicologia Social?",
    "1.3": "Origens históricas da Psicologia Social",
    "1.4": "As principais matrizes da Psicologia Social",
    "1.5": "Principais abordagens da Psicologia Social",
    "1.6": "A crise da Psicologia Social nos anos 1960 e 1970",
    "1.7": "Psicologia Social crítica",
    "1.8": "Materialismo Histórico-Dialético",
    "1.9": "Conceitos fundamentais da Psicologia Social",
    "1.10": "Epistemologia",
    "2.2": "Intervenção individual e intervenção psicossocial",
    "2.3": "Psicologia Comunitária",
    "2.4": "Psicologia da Libertação",
    "2.5": "Políticas públicas: SUS, Reforma Psiquiátrica e RAPS",
    "2.6": "SUAS — Sistema Único de Assistência Social",
    "2.7": "Psicologia Institucional",
    "2.8": "Grupos e processos grupais",
    "2.9": "Etapas de uma intervenção psicossocial",
    "2.10": "Papel do psicólogo na intervenção psicossocial",
    "3.1": "O que é Psicologia do Trabalho?",
    "3.2": "Trabalho na perspectiva histórica e social",
    "3.3": "Trabalho e capitalismo",
    "3.4": "Psicodinâmica do Trabalho — Christophe Dejours",
    "3.5": "Psicologia Organizacional e Psicologia do Trabalho",
    "3.6": "Uberização do trabalho",
    "3.7": "Saúde mental e trabalho",
    "3.9": "Atuação do psicólogo no mundo do trabalho",
    "4.2": "Conhecimento científico e senso comum",
    "4.3": "Tipos de pesquisa",
    "4.4": "Abordagens metodológicas",
    "4.5": "Pesquisa bibliográfica, documental e de campo",
    "4.6": "Elementos de um projeto de pesquisa",
    "4.7": "Métodos de coleta de dados",
    "4.8": "Análise de dados",
    "4.9": "Ética em pesquisa com seres humanos",
    "4.10": "Referências e normas ABNT",
    "4.11": "Pesquisa-ação e pesquisa participante",
    "5.1": "Sociedade brasileira",
    "5.2": "Direitos humanos",
    "5.3": "Constituição Federal de 1988",
    "5.4": "Estado, governo e democracia",
    "5.6": "Tecnologia e sociedade",
    "5.7": "Meio ambiente e sustentabilidade",
    "5.8": "Cultura e diversidade",
    "5.9": "Pensamento crítico e cidadania",
    "6.2": "Fatores que influenciam o desenvolvimento",
    "6.3": "Teorias do desenvolvimento: Piaget, Vygotsky, Wallon e Freud",
    "6.5": "Teoria do Apego — Bowlby e Ainsworth",
    "6.6": "Erik Erikson — Desenvolvimento Psicossocial",
    "6.7": "Desenvolvimento moral — Lawrence Kohlberg",
    "7.2": "Exclusão, segregação, integração e inclusão",
    "7.3": "Educação Especial e AEE",
    "7.4": "Legislação brasileira sobre inclusão",
    "7.5": "Deficiência e modelo social",
    "7.6": "Barreiras à inclusão",
    "7.8": "Medicalização e patologização da educação",
    "7.9": "Psicologia Escolar e Educacional",
    "7.10": "Bullying",
    "7.11": "Fracasso escolar — Maria Helena Souza Patto",
    "8.3": "Sensação e percepção",
    "8.4": "Atenção",
    "8.5": "Memória",
    "8.6": "Aprendizagem",
    "8.7": "Pensamento",
    "8.10": "Emoção",
    "8.11": "Motivação",
    "9.2": "Ética e moral",
    "9.3": "Principais teorias éticas",
    "9.5": "Código de Ética Profissional do Psicólogo",
    "9.6": "O Sistema Conselhos de Psicologia",
    "9.7": "Direitos humanos e Psicologia",
    "9.8": "Ética e religião na Psicologia",
    "9.9": "Cidadania",
}


def Q(sigla, sec, dif, enun, certa, erradas, exp):
    assert len(erradas) == 4, enun
    return {"sigla": sigla, "sec": sec, "dif": dif, "enun": enun, "certa": certa, "erradas": erradas, "exp": exp}


QUESTOES = [
    # ------------------------------------------------------------------ 1. Histórico e epistemológico
    Q("HIS", "1.1", 1,
      "Segundo a perspectiva apresentada para a Psicologia Social, a relação entre indivíduo e sociedade é **dialética** porque",
      "o indivíduo transforma a sociedade e, ao mesmo tempo, é transformado por ela.",
      ["o indivíduo é apenas um produto passivo das condições sociais em que nasce.",
       "a sociedade influencia o indivíduo somente durante a infância, quando a personalidade se forma.",
       "indivíduo e sociedade são realidades independentes, estudadas por ciências que não dialogam.",
       "a sociedade é a simples soma de indivíduos isolados, sem influência própria sobre eles."],
      "A Psicologia Social entende que o indivíduo não é apenas produto da sociedade: participa ativamente da "
      "sua construção e transformação. Por isso a relação é dialética — transforma e é transformado. As demais "
      "alternativas ou reduzem o indivíduo a produto passivo, ou separam indivíduo e sociedade."),
    Q("HIS", "1.3", 1,
      "A criação do primeiro laboratório de Psicologia experimental, em 1879, na Universidade de Leipzig, e a chamada "
      "Psicologia dos Povos (*Völkerpsychologie*) estão associadas a",
      "Wilhelm Wundt.",
      ["Émile Durkheim.", "Gustave Le Bon.", "Kurt Lewin.", "Sigmund Freud."],
      "Wundt criou o laboratório de Leipzig (1879) e defendia que linguagem, costumes, mitos e cultura deviam ser "
      "estudados considerando a vida coletiva (Psicologia dos Povos). Durkheim = fato social; Le Bon = multidões; "
      "Lewin = Teoria de Campo; Freud = inconsciente e grupos."),
    Q("HIS", "1.3", 1,
      "Para Émile Durkheim, o **fato social** apresenta três características:",
      "exterioridade, coercitividade e generalidade.",
      ["historicidade, totalidade e contradição.",
       "ancoragem, objetivação e comparação social.",
       "proximidade, semelhança e fechamento.",
       "sugestionabilidade, contágio emocional e anonimato."],
      "O fato social existe independentemente da vontade individual (exterioridade), exerce pressão sobre os "
      "indivíduos (coercitividade) e está presente no grupo (generalidade). As outras listas pertencem, "
      "respectivamente, ao materialismo histórico-dialético, às representações sociais/identidade social, à Gestalt "
      "e a Le Bon."),
    Q("HIS", "1.3", 2,
      "Na fórmula clássica de Kurt Lewin, **B = f(P, E)**, o comportamento",
      "depende da interação entre as características da pessoa e as condições do ambiente.",
      ["é determinado exclusivamente pelas características internas da pessoa.",
       "é determinado exclusivamente pelas condições do ambiente.",
       "é função da cultura e da linguagem dos povos, e não do indivíduo.",
       "resulta dos fatos sociais, que são exteriores e coercitivos."],
      "B = comportamento, P = pessoa, E = ambiente: o comportamento resulta da relação entre pessoa e ambiente. "
      "Nem só a pessoa, nem só o ambiente. A ideia de cultura dos povos é de Wundt, e a de fato social, de Durkheim."),
    Q("HIS", "1.3", 1,
      "Sugestionabilidade, contágio emocional e anonimato são ideias associadas ao estudo do comportamento das "
      "multidões realizado por",
      "Gustave Le Bon.",
      ["Kurt Lewin.", "Serge Moscovici.", "Silvia Lane.", "Wilhelm Wundt."],
      "Le Bon estudou as multidões e defendia que, nelas, os indivíduos podem agir de modo diferente de como agiriam "
      "sozinhos. A apostila ressalta que suas interpretações são historicamente importantes, mas algumas carregam "
      "pressupostos conservadores e devem ser lidas criticamente."),
    Q("HIS", "1.4", 2,
      "Uma pesquisa que investiga como o racismo estrutural influencia a construção da identidade e as oportunidades "
      "de determinados grupos está mais próxima da",
      "matriz sociológica, que enfatiza a constituição social e histórica dos processos psicológicos.",
      ["matriz psicológica ou individualista, que prioriza a cognição e as atitudes individuais.",
       "abordagem behaviorista, que se limita ao comportamento observável em laboratório.",
       "Gestalt, que estuda como organizamos os estímulos em totalidades perceptivas.",
       "Teoria de Campo, que reduz o fenômeno à equação entre pessoa e ambiente físico."],
      "A apostila usa justamente esse exemplo para a matriz sociológica, que investiga cultura, instituições, "
      "ideologia, classes, relações de poder e a construção histórica da subjetividade. A matriz psicológica enfatiza "
      "os processos do indivíduo (por exemplo, como alguém forma preconceitos)."),
    Q("HIS", "1.5", 2,
      "Na Teoria das Representações Sociais, de Serge Moscovici, o mecanismo de relacionar algo novo a conhecimentos "
      "e categorias que já existem chama-se",
      "ancoragem.",
      ["objetivação.", "internalização.", "comparação social.", "desideologização."],
      "Os dois mecanismos das representações sociais são a ancoragem (ligar o novo ao que já é conhecido) e a "
      "objetivação (transformar uma ideia abstrata em imagem concreta). Internalização é conceito de Vygotsky; "
      "comparação social, da Teoria da Identidade Social; desideologização, de Martín-Baró."),
    Q("HIS", "1.5", 1,
      "Na Teoria da Identidade Social, associada a Henri Tajfel e John Turner, o **endogrupo** é",
      "o grupo ao qual a pessoa pertence.",
      ["o grupo percebido como externo à pessoa.",
       "o conjunto de representações sociais compartilhadas por uma sociedade.",
       "o grupo organizado em torno de uma tarefa, como no grupo operativo.",
       "a multidão em que o indivíduo perde a individualidade."],
      "Endogrupo é o grupo de pertença; exogrupo é o percebido como externo. A teoria inclui ainda identidade social, "
      "pertencimento, comparação social e favoritismo intragrupal. Atenção: não confunda Tajfel (identidade social) "
      "com Moscovici (representações sociais)."),
    Q("HIS", "1.6", 2,
      "Na crise da Psicologia Social das décadas de 1960 e 1970, sobretudo na América Latina, a Psicologia Social "
      "tradicional foi criticada por",
      "valorizar excessivamente experimentos de laboratório e buscar leis universais, desconsiderando diferenças "
      "históricas e culturais.",
      ["dar ênfase excessiva às condições históricas e políticas dos países latino-americanos.",
       "assumir posição política explícita diante dos conflitos sociais da época.",
       "priorizar a pesquisa-ação participativa em vez de métodos quantitativos.",
       "rejeitar os modelos teóricos produzidos nos Estados Unidos e na Europa."],
      "A crítica era que os modelos importados dos EUA e da Europa não explicavam a realidade latino-americana "
      "(desigualdade, ditaduras, racismo, repressão). A Psicologia tradicional valorizava o laboratório, o indivíduo "
      "isolado e leis universais, e se apresentava como neutra — e não o contrário."),
    Q("HIS", "1.7", 2,
      "No pensamento de Ignacio Martín-Baró, **desideologização** é o processo de",
      "questionar ideias que apresentam desigualdades e relações de dominação como naturais ou inevitáveis.",
      ["transformar concretamente as condições de opressão que limitam a vida das pessoas.",
       "adaptar o indivíduo às normas da sociedade para reduzir o sofrimento.",
       "eliminar toda influência teórica estrangeira da Psicologia latino-americana.",
       "transformar uma ideia abstrata em uma imagem concreta compartilhada."],
      "Desideologização = questionar ideias que naturalizam desigualdades. A transformação das condições de opressão "
      "é a libertação; transformar ideia abstrata em imagem concreta é a objetivação (Moscovici). Adaptar o indivíduo "
      "à realidade é justamente o que a Psicologia da Libertação critica."),
    Q("HIS", "1.7", 1,
      "Silvia Lane, uma das principais referências da Psicologia Social crítica brasileira, defendia que o ser humano é",
      "simultaneamente produto e produtor da sociedade.",
      ["determinado biologicamente, cabendo à sociedade apenas moldar detalhes do comportamento.",
       "um ser isolado, cuja subjetividade pode ser compreendida fora do contexto social.",
       "resultado de leis universais do comportamento, válidas em qualquer cultura.",
       "um receptor passivo da ideologia dominante, sem possibilidade de transformação."],
      "Para Lane, somos constituídos pelas relações sociais, aprendemos normas historicamente e participamos da "
      "manutenção ou transformação dessas relações. Sua perspectiva dialoga com o materialismo histórico-dialético, "
      "Marx e Vygotsky."),
    Q("HIS", "1.7", 2,
      "Assinale a associação correta entre autor e contribuição.",
      "Orlando Fals Borda — Pesquisa-Ação Participativa.",
      ["Maritza Montero — Teoria de Campo e dinâmica de grupos.",
       "Serge Moscovici — Teoria da Identidade Social.",
       "Henri Tajfel — Teoria das Representações Sociais.",
       "Gustave Le Bon — Psicologia da Libertação."],
      "Fals Borda, sociólogo colombiano, é associado à Pesquisa-Ação Participativa. Montero = Psicologia Comunitária; "
      "Lewin = Teoria de Campo; Moscovici = Representações Sociais; Tajfel = Identidade Social; Martín-Baró = "
      "Psicologia da Libertação; Le Bon = multidões."),
    Q("HIS", "1.8", 1,
      "No materialismo histórico-dialético, o princípio que se refere à articulação entre reflexão e ação "
      "transformadora é a",
      "práxis.",
      ["historicidade.", "totalidade.", "contradição.", "alienação."],
      "Os princípios citados são: historicidade (fenômenos construídos historicamente), totalidade (compreender no "
      "conjunto de relações), contradição (conflitos e interesses diferentes) e práxis (reflexão + ação "
      "transformadora). Alienação é outro conceito marxista, não esse princípio."),
    Q("HIS", "1.9", 1,
      "Acreditar que pessoas idosas não conseguem aprender a usar tecnologia é exemplo de",
      "estereótipo, isto é, uma crença generalizada sobre um grupo.",
      ["discriminação, isto é, uma prática de tratamento desigual.",
       "alteridade, isto é, o reconhecimento do outro como diferente de mim.",
       "alienação, isto é, a perda de controle sobre a própria atividade.",
       "identidade, isto é, o processo de se reconhecer e ser reconhecido."],
      "A apostila diferencia: estereótipo = crença; preconceito = atitude ou julgamento; discriminação = ação ou "
      "tratamento desigual. O exemplo dos idosos e da tecnologia é dado justamente para estereótipo."),
    Q("HIS", "1.10", 2,
      "Sobre a epistemologia na Psicologia Social, é correto afirmar que",
      "ela questiona como o conhecimento é produzido, por quem e com quais interesses, entendendo que a ciência se "
      "faz em um contexto histórico, social e político.",
      ["ela se ocupa apenas da descrição do comportamento observável, sem discutir métodos.",
       "ela parte do pressuposto de que o conhecimento científico é neutro e independente do contexto.",
       "ela trata exclusivamente das normas éticas de pesquisa com seres humanos.",
       "ela foi abandonada pela Psicologia Social crítica por ser um tema filosófico."],
      "Epistemologia estuda a produção do conhecimento científico: o que é conhecimento, como conhecemos, quais "
      "métodos, se o conhecimento é neutro, quem o produz e quais interesses influenciam a pesquisa. A epistemologia "
      "crítica reconhece o contexto histórico, social e político da ciência."),

    # ------------------------------------------------------------------ 2. Intervenção
    Q("INT", "2.2", 2,
      "A intervenção psicossocial diferencia-se da intervenção individual porque",
      "considera também os contextos e as relações que participam da produção da demanda, sem necessariamente "
      "excluir o atendimento individual.",
      ["exclui qualquer forma de atendimento individual, por considerá-lo inadequado.",
       "dispensa o diagnóstico, já que a demanda é sempre definida pelo profissional.",
       "atua apenas com instituições e nunca com indivíduos ou famílias.",
       "concentra-se nos aspectos cognitivos e emocionais de cada pessoa."],
      "A intervenção psicossocial pode atuar com indivíduos, famílias, grupos, comunidades e instituições, e evita "
      "reduzir problemas sociais a dificuldades pessoais. A apostila destaca que ela não exclui atendimentos "
      "individuais."),
    Q("INT", "2.3", 1,
      "Na Psicologia Comunitária, a postura esperada do psicólogo diante de uma comunidade é",
      "construir as possibilidades de intervenção junto aos moradores, valorizando seus conhecimentos e sua "
      "participação nas decisões.",
      ["chegar com um plano pronto, já que o profissional conhece melhor as necessidades da população.",
       "evitar qualquer articulação com serviços públicos, para preservar a autonomia da comunidade.",
       "limitar-se a atendimentos individuais dos moradores com maior sofrimento.",
       "conduzir as decisões em nome da comunidade, que ainda não tem consciência crítica."],
      "Os princípios da Psicologia Comunitária incluem participação, autonomia, fortalecimento (empoderamento), "
      "conscientização e transformação social. \"O profissional não chega com todas as respostas\": constrói a "
      "intervenção junto à população, inclusive articulando-a com serviços públicos."),
    Q("INT", "2.4", 1,
      "Para a Psicologia da Libertação, desenvolvida por Ignacio Martín-Baró, a Psicologia deve",
      "contribuir para questionar e transformar uma realidade injusta, e não apenas adaptar as pessoas a ela.",
      ["manter neutralidade diante das desigualdades, para preservar o rigor científico.",
       "importar modelos teóricos consolidados sem adaptá-los ao contexto local.",
       "priorizar experimentos de laboratório com leis universais do comportamento.",
       "focar exclusivamente nas características individuais de quem sofre."],
      "A Psicologia da Libertação é comprometida com as populações historicamente oprimidas: questionar "
      "desigualdades, combater a opressão, fortalecer a consciência crítica, valorizar saberes populares e "
      "transformar condições de vida."),
    Q("INT", "2.5", 1,
      "O princípio do SUS que busca reduzir desigualdades oferecendo atenção conforme as diferentes necessidades da "
      "população é a",
      "equidade.",
      ["igualdade.", "universalidade.", "integralidade.", "institucionalização."],
      "Universalidade = todos têm direito ao acesso; integralidade = considerar as diferentes dimensões da saúde; "
      "equidade = atenção conforme as necessidades. Igualdade (mesmo tratamento a todos) não é o mesmo que equidade, "
      "e institucionalização é o que a Reforma Psiquiátrica critica."),
    Q("INT", "2.5", 1,
      "O marco legal que protege os direitos das pessoas com transtornos mentais e redireciona o modelo assistencial "
      "em saúde mental, no contexto da Reforma Psiquiátrica brasileira, é a",
      "Lei nº 10.216/2001.",
      ["Lei nº 8.069/1990.", "Lei nº 9.394/1996.", "Lei nº 12.764/2012.", "Lei nº 13.146/2015."],
      "A Lei 10.216/2001 é o marco da Reforma Psiquiátrica. As outras: 8.069/1990 = ECA; 9.394/1996 = LDB; "
      "12.764/2012 = Política Nacional da pessoa com TEA; 13.146/2015 = Lei Brasileira de Inclusão."),
    Q("INT", "2.5", 2,
      "Na Rede de Atenção Psicossocial (RAPS), as moradias destinadas a pessoas que passaram por longos períodos de "
      "institucionalização e precisam de suporte para viver em comunidade são os",
      "serviços residenciais terapêuticos.",
      ["Centros de Atenção Psicossocial (CAPS).",
       "Centros de Referência de Assistência Social (CRAS).",
       "Centros de Referência Especializados de Assistência Social (CREAS).",
       "serviços da Atenção Básica."],
      "Na RAPS: CAPS = serviços comunitários especializados em saúde mental; Atenção Básica = porta de entrada; "
      "residenciais terapêuticos = moradias para egressos de longa institucionalização; unidades de acolhimento = "
      "acolhimento temporário. CRAS e CREAS pertencem ao SUAS, não à RAPS."),
    Q("INT", "2.6", 1,
      "Uma família em que já ocorreu violência doméstica contra uma criança deve ser acompanhada, no SUAS, "
      "preferencialmente pelo",
      "CREAS, que atende situações em que já existe violação de direitos.",
      ["CRAS, que atende situações em que já existe violação de direitos.",
       "CAPS, que é o equipamento principal da proteção social básica.",
       "CREAS, que se dedica apenas à prevenção e ao fortalecimento de vínculos.",
       "CRAS, que oferece afastamento do núcleo familiar em serviços de acolhimento."],
      "CRAS = proteção social básica (prevenção e fortalecimento de vínculos). CREAS = proteção social especial, "
      "para situações de violação de direitos como violência doméstica, abuso, exploração e negligência. O CAPS é da "
      "saúde (RAPS)."),
    Q("INT", "2.6", 2,
      "Sobre o Sistema Único de Assistência Social (SUAS), é correto afirmar:",
      "A assistência social é um direito de cidadania e não deve ser confundida com caridade.",
      ["A proteção social básica atende apenas situações em que os vínculos familiares já foram rompidos.",
       "A proteção de alta complexidade tem como foco a prevenção, sem afastamento do núcleo familiar.",
       "O SUAS organiza os serviços de saúde mental, como os CAPS.",
       "A assistência social é destinada somente a pessoas inseridas no mercado formal de trabalho."],
      "O SUAS garante proteção social a pessoas e famílias em vulnerabilidade e risco, como direito de cidadania. A "
      "proteção básica é preventiva (CRAS); a alta complexidade envolve afastamento temporário com serviços de "
      "acolhimento; os CAPS são do SUS."),
    Q("INT", "2.7", 2,
      "Em uma escola com regras tradicionais que impedem a participação dos estudantes nas decisões, surge um "
      "movimento estudantil que questiona essas regras e propõe novas formas de organização. Na Análise Institucional, "
      "esse movimento representa o",
      "instituinte.",
      ["instituído.", "endogrupo.", "fato social.", "grupo operativo."],
      "Para a Análise Institucional (Lourau, Lapassade), instituído = normas, estruturas e práticas já "
      "estabelecidas; instituinte = forças e movimentos que questionam ou transformam o que está estabelecido. O "
      "exemplo da apostila é exatamente esse."),
    Q("INT", "2.8", 2,
      "Um grupo de estudantes se reúne para produzir um trabalho, mas surgem insegurança, disputa por liderança e "
      "medo de críticas. Para Pichon-Rivière, esses processos emocionais e relacionais correspondem à",
      "tarefa implícita.",
      ["tarefa explícita.", "norma grupal.", "coesão grupal.", "estratégia defensiva."],
      "No grupo operativo, a tarefa explícita é o que o grupo se propõe a fazer (concluir o trabalho); a tarefa "
      "implícita são os processos emocionais e relacionais que precisam ser elaborados para que o grupo consiga "
      "realizá-la. O coordenador observa ambas."),
    Q("INT", "2.8", 1,
      "Nos processos grupais, o grau de união e de pertencimento entre os integrantes de um grupo é denominado",
      "coesão grupal.",
      ["papel social.", "liderança.", "norma grupal.", "conflito."],
      "Coesão grupal = grau de união e pertencimento; papéis sociais = funções e expectativas de cada posição; "
      "liderança = processo de influência; normas grupais = regras explícitas ou implícitas; conflito = divergência "
      "de interesses, opiniões ou necessidades."),
    Q("INT", "2.9", 2,
      "Na sequência típica de uma intervenção psicossocial bem planejada, logo após a identificação da demanda vem",
      "o diagnóstico institucional ou comunitário.",
      ["o planejamento de objetivos e estratégias.",
       "a execução das atividades.",
       "a avaliação dos resultados.",
       "a verificação da continuidade das ações."],
      "Etapas: 1) identificação da demanda; 2) diagnóstico institucional ou comunitário; 3) planejamento; "
      "4) execução; 5) avaliação; 6) continuidade. O diagnóstico não deve ser feito só a partir da visão do "
      "profissional: a participação dos envolvidos revela as necessidades reais."),
    Q("INT", "2.10", 1,
      "Sobre o papel do psicólogo na intervenção psicossocial, é correto afirmar que ele deve",
      "construir, junto aos sujeitos, possibilidades de transformação, sem ocupar a posição de salvador da "
      "comunidade.",
      ["assumir a liderança da comunidade, já que detém o conhecimento técnico necessário.",
       "evitar o trabalho interdisciplinar, para preservar a especificidade da Psicologia.",
       "dispensar a avaliação dos efeitos da intervenção, que depende apenas da comunidade.",
       "manter neutralidade diante das desigualdades encontradas no território."],
      "O psicólogo deve escutar, compreender o contexto, reconhecer desigualdades, valorizar os saberes da "
      "comunidade, promover autonomia, trabalhar de forma interdisciplinar, defender direitos humanos e avaliar suas "
      "intervenções — sem se colocar como salvador."),

    # ------------------------------------------------------------------ 3. Trabalho
    Q("TRA", "3.1", 1,
      "Na perspectiva da Psicologia do Trabalho, o trabalho",
      "participa da construção da identidade e da posição social, podendo gerar tanto realização quanto sofrimento.",
      ["é apenas uma atividade destinada à obtenção de renda.",
       "produz sempre realização pessoal, desde que bem remunerado.",
       "não tem relação com a saúde mental, que depende da vida privada.",
       "interessa à Psicologia apenas quando há diagnóstico de transtorno."],
      "O trabalho não é só fonte de renda: participa da identidade, das relações e do reconhecimento. Mas também pode "
      "produzir sofrimento, exploração, adoecimento e exclusão."),
    Q("TRA", "3.2", 1,
      "Divisão e especialização do trabalho, padronização, controle do tempo, supervisão e separação entre "
      "planejamento e execução são características do",
      "taylorismo.",
      ["toyotismo.", "feudalismo.", "trabalho uberizado.", "modelo de produção flexível."],
      "Frederick Taylor desenvolveu a Administração Científica para aumentar a produtividade pela organização "
      "racional das tarefas; o trabalhador passa a executar tarefas previamente determinadas. O fordismo consolidou a "
      "produção em massa com linhas de montagem; o toyotismo é o modelo flexível."),
    Q("TRA", "3.2", 1,
      "Produção flexível, *just in time*, redução de estoques e polivalência do trabalhador caracterizam o",
      "toyotismo.",
      ["taylorismo.", "fordismo.", "trabalho na Antiguidade.", "trabalho servil do feudalismo."],
      "O toyotismo, desenvolvido no contexto industrial japonês, trouxe produção flexível, *just in time*, redução de "
      "estoques, polivalência e busca por qualidade. A apostila lembra que ele também pode intensificar o trabalho e a "
      "pressão por produtividade."),
    Q("TRA", "3.3", 2,
      "Na teoria de Marx, a **mais-valia** corresponde ao",
      "valor produzido pelo trabalhador que excede o valor equivalente à sua força de trabalho e é apropriado pelo "
      "capitalista.",
      ["salário pago ao trabalhador em troca de sua força de trabalho.",
       "lucro obtido pelo trabalhador ao vender o produto que fabricou.",
       "conjunto de direitos trabalhistas conquistados pelos sindicatos.",
       "valor dos bens e serviços finais produzidos em um país em um período."],
      "Força de trabalho é a capacidade de realizar atividades produtivas, vendida em troca de salário; a mais-valia "
      "é o excedente produzido além desse valor, apropriado pelo capitalista. O valor dos bens e serviços finais de um "
      "território é o PIB."),
    Q("TRA", "3.3", 2,
      "Um trabalhador realiza diariamente uma tarefa repetitiva, sem compreender o processo completo de produção e "
      "sem participar das decisões sobre sua atividade. Na perspectiva marxista, essa situação ilustra a",
      "alienação do trabalho.",
      ["mais-valia relativa ao conhecimento.", "práxis transformadora.", "estratégia defensiva coletiva.",
       "polivalência do toyotismo."],
      "Na alienação, o trabalhador perde o controle sobre o produto, o processo, sua atividade criativa e as relações "
      "com outros trabalhadores; o trabalho passa a ser organizado segundo interesses externos. É o exemplo dado na "
      "apostila."),
    Q("TRA", "3.4", 2,
      "Para Christophe Dejours, o sofrimento no trabalho",
      "não significa necessariamente adoecimento, que pode ocorrer quando as estratégias para lidar com as "
      "dificuldades deixam de funcionar ou são insuficientes.",
      ["é sempre sinônimo de adoecimento e exige afastamento imediato.",
       "depende apenas da personalidade do trabalhador, e não da organização do trabalho.",
       "desaparece quando há remuneração adequada, independentemente do reconhecimento.",
       "é um fenômeno raro, restrito a profissões de alto risco."],
      "A Psicodinâmica do Trabalho relaciona organização do trabalho, prazer, sofrimento e saúde mental. O sofrimento "
      "surge da distância entre o que o trabalhador deseja ou precisa realizar e as condições oferecidas; o "
      "adoecimento ocorre quando as estratégias para enfrentá-lo falham."),
    Q("TRA", "3.4", 2,
      "Funcionários que trabalham em condições muito difíceis passam a tratar a sobrecarga como algo normal para "
      "conseguir continuar trabalhando. Para Dejours, trata-se de",
      "uma estratégia defensiva, que pode ajudar temporariamente, mas também naturalizar situações prejudiciais.",
      ["um julgamento de beleza, que reconhece a qualidade do trabalho pelos pares.",
       "um caso de burnout, que é classificado como doença médica.",
       "uma forma de prazer no trabalho ligada à autonomia.",
       "um exemplo de controle algorítmico sem supervisor físico."],
      "Estratégias defensivas são mecanismos individuais ou coletivos para suportar o sofrimento. O exemplo é da "
      "apostila, que alerta que elas podem naturalizar situações prejudiciais."),
    Q("TRA", "3.4", 3,
      "Em Dejours, o reconhecimento da qualidade do trabalho feito pelos pares, considerando as regras e os critérios "
      "do ofício, é chamado de",
      "julgamento de beleza.",
      ["julgamento de utilidade.", "estratégia defensiva.", "mais-valia simbólica.", "tarefa explícita."],
      "Dejours destaca dois julgamentos no reconhecimento: o de utilidade (a contribuição do trabalho por sua "
      "importância e finalidade) e o de beleza (a qualidade do trabalho reconhecida pelos pares, segundo as regras do "
      "ofício)."),
    Q("TRA", "3.5", 2,
      "Investigar precarização, desemprego, exploração, saúde do trabalhador e relações de poder, ampliando a análise "
      "para as relações entre trabalho, sociedade e subjetividade, é ênfase da",
      "Psicologia do Trabalho.",
      ["Psicologia Organizacional em sua vertente tradicional.",
       "Administração Científica de Taylor.",
       "Psicologia dos Povos de Wundt.",
       "Psicologia Escolar."],
      "A Psicologia Organizacional tradicionalmente investiga processos internos às organizações (recrutamento, "
      "seleção, treinamento, avaliação de desempenho, clima). A Psicologia do Trabalho amplia a análise para "
      "precarização, desemprego, exploração e relações de poder. As duas podem se complementar."),
    Q("TRA", "3.6", 2,
      "Sobre a uberização do trabalho, é correto afirmar que",
      "as plataformas podem controlar a distribuição de tarefas, a remuneração e o acesso a oportunidades por meio de "
      "algoritmos, mesmo sem supervisor físico.",
      ["os trabalhadores têm total autonomia, já que são formalmente empreendedores independentes.",
       "ela garante vínculos empregatícios estáveis e remuneração fixa.",
       "os custos do trabalho são integralmente assumidos pelas plataformas.",
       "o discurso do empreendedor de si torna visíveis as condições estruturais da renda."],
      "A uberização envolve redução de vínculos, remuneração variável, transferência de custos ao trabalhador, "
      "dependência das plataformas e controle algorítmico. O discurso do \"empreendedor de si\" tende a ocultar — e "
      "não revelar — as condições estruturais."),
    Q("TRA", "3.7", 2,
      "Sobre a síndrome de burnout, é correto afirmar que",
      "na CID-11 é classificada como fenômeno ocupacional, com dimensões de exaustão, distanciamento mental do "
      "trabalho e redução da eficácia profissional.",
      ["na CID-11 é classificada como doença médica de origem genética.",
       "corresponde a qualquer cansaço cotidiano relatado pelo trabalhador.",
       "decorre de um episódio isolado de estresse agudo, fora do contexto de trabalho.",
       "tem como dimensão principal o aumento da eficácia profissional por excesso de dedicação."],
      "O burnout está ligado ao estresse crônico no trabalho que não foi administrado adequadamente. Na CID-11 é "
      "fenômeno ocupacional, não doença médica. Não deve ser confundido com qualquer cansaço cotidiano."),
    Q("TRA", "3.9", 1,
      "Uma atuação crítica do psicólogo no mundo do trabalho deve",
      "contribuir para questionar e modificar as condições que produzem sofrimento, e não só ensinar o trabalhador a "
      "suportá-las.",
      ["concentrar-se em ensinar o trabalhador a tolerar metas e jornadas excessivas.",
       "tratar o desemprego exclusivamente como falha individual de qualificação.",
       "restringir-se ao recrutamento e à seleção de pessoal.",
       "evitar espaços de escuta, para não estimular conflitos com a gestão."],
      "O psicólogo pode atuar na promoção de saúde mental, prevenção de adoecimento e de assédio, mediação de "
      "conflitos, análise das condições de trabalho e construção de espaços de escuta. A apostila reforça que não se "
      "trata de adaptar o trabalhador a condições inadequadas."),

    # ------------------------------------------------------------------ 4. Pesquisa
    Q("PES", "4.2", 1,
      "É característica do conhecimento científico, em contraste com o senso comum:",
      "ser produzido por investigação sistemática e poder ser revisado diante de novas evidências.",
      ["ser uma verdade absoluta e definitiva, que não admite questionamentos.",
       "ser transmitido culturalmente pelas experiências cotidianas, sem necessidade de método.",
       "dispensar transparência, pois se apoia na autoridade de quem pesquisa.",
       "basear-se em crenças compartilhadas, como a de que primogênitos são mais responsáveis."],
      "O conhecimento científico busca fundamentação, usa métodos, exige transparência, permite análise crítica e "
      "pode ser revisado. A apostila alerta que ele não é verdade absoluta. Crenças transmitidas culturalmente são "
      "senso comum."),
    Q("PES", "4.3", 1,
      "Uma pesquisa utilizada quando o tema ainda não está suficientemente delimitado e que busca proporcionar maior "
      "familiaridade com o problema é a pesquisa",
      "exploratória.",
      ["descritiva.", "explicativa.", "documental.", "quantitativa."],
      "Exploratória = familiaridade com um problema ainda pouco delimitado; descritiva = descrever características de "
      "um fenômeno ou população; explicativa = compreender os fatores que contribuem para um fenômeno."),
    Q("PES", "4.4", 2,
      "Entrevistar irmãos e pais para compreender como eles percebem a influência da ordem de nascimento nas relações "
      "familiares é exemplo de pesquisa",
      "qualitativa, que busca compreender significados e experiências, sem necessariamente generalizar os resultados.",
      ["quantitativa, que busca generalizar resultados por meio de procedimentos estatísticos.",
       "bibliográfica, que utiliza materiais já publicados sobre o tema.",
       "documental, que utiliza registros administrativos da família.",
       "explicativa, que dispensa o contato direto com os participantes."],
      "A pesquisa qualitativa investiga como as pessoas vivenciam e interpretam um fenômeno, com entrevistas, grupos "
      "focais, observação etc. É o exemplo dado na apostila. A quantitativa trabalha com dados numéricos (por exemplo, "
      "questionários aplicados a 300 participantes)."),
    Q("PES", "4.5", 2,
      "Uma pesquisa que analisa relatórios institucionais, prontuários autorizados e legislações — documentos que não "
      "foram produzidos originalmente para fins científicos — é classificada como",
      "pesquisa documental.",
      ["pesquisa bibliográfica.", "pesquisa de campo.", "pesquisa-ação.", "grupo focal."],
      "Bibliográfica = materiais já publicados (livros, artigos, teses). Documental = documentos não produzidos para "
      "fins científicos. De campo = dados obtidos diretamente no contexto investigado."),
    Q("PES", "4.6", 2,
      "Sobre a hipótese em um projeto de pesquisa, é correto afirmar que",
      "é uma resposta provisória a ser investigada, e nem toda pesquisa precisa apresentar uma hipótese formal.",
      ["é a pergunta que orienta toda a investigação.",
       "é obrigatória em qualquer pesquisa, inclusive nas qualitativas exploratórias.",
       "corresponde ao assunto geral que será investigado.",
       "explica por que a pesquisa é socialmente relevante."],
      "Hipótese = resposta provisória. Em pesquisas qualitativas exploratórias é comum trabalhar com perguntas "
      "norteadoras. A pergunta que orienta a investigação é o problema; o assunto geral é o tema; a relevância está na "
      "justificativa."),
    Q("PES", "4.6", 2,
      "Em um projeto sobre família, a formulação \"Como a posição de nascimento participa da construção das "
      "responsabilidades atribuídas aos filhos dentro das relações familiares?\" corresponde ao",
      "problema de pesquisa.",
      ["tema.", "objetivo geral.", "referencial teórico.", "critério de inclusão."],
      "O problema de pesquisa é a pergunta que orienta a investigação. O tema seria \"relações familiares e ordem de "
      "nascimento\"; o objetivo geral expressa o que se pretende alcançar (\"compreender como...\"); o referencial "
      "teórico discute autores e conceitos."),
    Q("PES", "4.7", 1,
      "A entrevista que utiliza um roteiro de perguntas, mas permite aprofundar respostas e explorar assuntos "
      "relevantes que surgem durante a conversa, é a entrevista",
      "semiestruturada.",
      ["estruturada.", "não estruturada.", "fechada por questionário.", "de grupo focal."],
      "Estruturada = perguntas definidas, pouca flexibilidade; semiestruturada = roteiro com possibilidade de "
      "aprofundamento; não estruturada = maior liberdade, orientada por um tema. A semiestruturada é muito usada em "
      "pesquisas qualitativas."),
    Q("PES", "4.8", 2,
      "Na análise de conteúdo associada a Laurence Bardin, os três grandes momentos são",
      "pré-análise; exploração do material; tratamento dos resultados e interpretação.",
      ["tema; problema; hipótese.",
       "identificação da demanda; diagnóstico; avaliação.",
       "coleta; tabulação estatística; generalização.",
       "ancoragem; objetivação; categorização."],
      "Pré-análise = organização e leitura inicial; exploração do material = codificação e categorização; tratamento "
      "dos resultados e interpretação = análise dos significados. As categorias podem ser definidas antes, pela "
      "teoria, ou construídas durante a análise."),
    Q("PES", "4.9", 2,
      "Em uma pesquisa com crianças e adolescentes, em geral são necessários",
      "o consentimento do responsável legal e o assentimento da criança ou do adolescente, conforme as normas "
      "aplicáveis.",
      ["apenas o consentimento da escola em que a criança estuda.",
       "apenas a autorização verbal da criança, dispensado o responsável.",
       "o consentimento do responsável, dispensada qualquer manifestação da criança.",
       "nenhum termo, por se tratar de população em desenvolvimento."],
      "A pesquisa com crianças e adolescentes exige cuidados específicos, considerando sua capacidade de compreensão "
      "e condição de desenvolvimento: consentimento do responsável legal e assentimento do participante."),
    Q("PES", "4.9", 3,
      "A resolução do Conselho Nacional de Saúde que trata especificamente das normas aplicáveis às pesquisas em "
      "Ciências Humanas e Sociais com participantes e dados identificáveis é a",
      "Resolução CNS nº 510/2016.",
      ["Resolução CNS nº 466/2012.", "Resolução CFP nº 010/2005.", "Resolução CFP nº 006/2019.",
       "Resolução CFP nº 001/1999."],
      "As Resoluções CNS 466/2012 e 510/2016 integram o sistema CEP/CONEP; a 510/2016 trata das Ciências Humanas e "
      "Sociais. As resoluções CFP citadas tratam do Código de Ética (010/2005), de documentos psicológicos "
      "(006/2019) e de orientação sexual (001/1999)."),
    Q("PES", "4.10", 1,
      "Sobre citações e referências em trabalhos acadêmicos, é correto afirmar que",
      "a citação indireta, que apresenta a ideia de um autor com palavras próprias, não dispensa a indicação do autor "
      "e do ano.",
      ["a citação indireta dispensa a indicação do autor, pois o texto foi reescrito.",
       "a citação direta é a identificação completa da obra consultada.",
       "a referência é a reprodução literal de um trecho da obra.",
       "o plágio só ocorre quando um texto é copiado literalmente."],
      "Citação direta = reprodução literal; citação indireta = ideia do autor com palavras próprias (indicando autor "
      "e ano); referência = identificação completa da obra. Plágio é apropriar-se de ideias ou textos sem o devido "
      "reconhecimento — não só cópia literal."),
    Q("PES", "4.11", 1,
      "A modalidade de pesquisa que busca investigar uma realidade e, simultaneamente, promover ações para "
      "transformá-la, envolvendo investigação, planejamento, ação e avaliação, é a",
      "pesquisa-ação.",
      ["pesquisa bibliográfica.", "pesquisa descritiva.", "pesquisa documental.", "pesquisa quantitativa."],
      "Na pesquisa-ação, o pesquisador participa de um processo que une investigação e transformação. A pesquisa "
      "participante valoriza os sujeitos como participantes da produção do conhecimento; ambas aproximam pesquisa e "
      "transformação social."),

    # ------------------------------------------------------------------ 5. Conhecimentos gerais
    Q("CG", "5.1", 2,
      "Sobre o racismo estrutural, é correto afirmar que",
      "se refere à reprodução de desigualdades raciais pelas estruturas sociais, econômicas, políticas e "
      "institucionais, não dependendo exclusivamente de atitudes individuais.",
      ["só existe quando há uma atitude racista individual e intencional.",
       "limita-se à violência física praticada contra grupos raciais.",
       "não se manifesta no tratamento institucional nem na representação política.",
       "é um fenômeno exclusivamente econômico, sem relação com raça."],
      "O racismo estrutural aparece nas oportunidades de emprego, no acesso à educação, na distribuição de renda, na "
      "violência, na representação política e no tratamento institucional — e não depende só de atitudes "
      "individuais."),
    Q("CG", "5.1", 1,
      "A direção da atração afetiva e/ou sexual de uma pessoa corresponde ao conceito de",
      "orientação sexual.",
      ["sexo.", "gênero.", "identidade social.", "papel social."],
      "A apostila distingue: sexo = características biológicas e corporais; gênero = dimensões sociais, culturais e "
      "identitárias; orientação sexual = direção da atração afetiva e/ou sexual. Os conceitos não são sinônimos."),
    Q("CG", "5.2", 1,
      "A Declaração Universal dos Direitos Humanos foi adotada pela",
      "ONU, em 1948.",
      ["ONU, em 1988.", "Assembleia Constituinte brasileira, em 1988.", "Liga das Nações, em 1919.",
       "ONU, em 2006."],
      "A DUDH foi adotada pela ONU em 1948. Em 1988 foi promulgada a Constituição Federal brasileira; em 2006, a ONU "
      "aprovou a Convenção sobre os Direitos das Pessoas com Deficiência."),
    Q("CG", "5.3", 2,
      "Na Constituição Federal de 1988, os direitos sociais, como educação, saúde, alimentação, trabalho, moradia, "
      "transporte e lazer, estão apresentados no",
      "artigo 6º.",
      ["artigo 1º.", "artigo 5º.", "artigo 14.", "artigo 205."],
      "O artigo 5º trata dos direitos e garantias individuais e coletivos; o artigo 6º apresenta os direitos sociais. "
      "A CF/88 é conhecida como Constituição Cidadã."),
    Q("CG", "5.4", 1,
      "Entre os Três Poderes, o que elabora as leis e fiscaliza o Executivo é o",
      "Legislativo.",
      ["Judiciário.", "Executivo.", "Ministério Público.", "Poder Moderador."],
      "Executivo = administra e executa políticas públicas; Legislativo = elabora leis e fiscaliza o Executivo; "
      "Judiciário = interpreta e aplica as leis, soluciona conflitos e garante direitos."),
    Q("CG", "5.6", 2,
      "Segundo a apostila, entre os impactos da inteligência artificial estão",
      "transformações no mercado de trabalho e riscos relacionados à privacidade e a vieses algorítmicos.",
      ["o fim da necessidade de pensamento crítico diante das informações.",
       "a eliminação da desinformação nas redes sociais.",
       "a garantia de neutralidade nas decisões automatizadas.",
       "a redução da automação de atividades."],
      "A IA envolve sistemas que executam tarefas associadas à inteligência humana. Seus impactos incluem mudanças "
      "no trabalho e na educação, automação, novas possibilidades de pesquisa e riscos de privacidade e vieses "
      "algorítmicos."),
    Q("CG", "5.7", 2,
      "A ideia de que os danos ambientais não atingem todas as populações da mesma maneira, expondo mais os grupos "
      "socialmente vulnerabilizados à poluição, às enchentes e à falta de saneamento, corresponde ao conceito de",
      "justiça ambiental.",
      ["desenvolvimento sustentável.", "consumo consciente.", "relativismo cultural.", "globalização."],
      "Justiça ambiental considera a distribuição desigual dos danos ambientais. Desenvolvimento sustentável é atender "
      "às necessidades atuais sem comprometer as das futuras gerações."),
    Q("CG", "5.8", 1,
      "Avaliar outras culturas usando a própria cultura como padrão superior caracteriza o",
      "etnocentrismo.",
      ["relativismo cultural.", "pluralismo político.", "multiculturalismo.", "pensamento crítico."],
      "Etnocentrismo é tomar a própria cultura como padrão superior. O relativismo cultural procura compreender "
      "práticas em seus contextos — sem abandonar a análise crítica de práticas que violem direitos humanos."),
    Q("CG", "5.9", 1,
      "Segundo a apostila, a cidadania",
      "não se limita ao voto: envolve participação social, conhecimento de direitos e responsabilidades e a "
      "possibilidade de reivindicar políticas públicas.",
      ["resume-se ao direito de votar e ser votado.",
       "consiste apenas no cumprimento de deveres perante o Estado.",
       "é garantida automaticamente, sem necessidade de participação.",
       "depende da inserção no mercado formal de trabalho."],
      "Pensamento crítico e cidadania envolvem questionar informações, reconhecer preconceitos, identificar relações "
      "de poder, avaliar fontes e participar das decisões coletivas. A cidadania vai além do voto."),

    # ------------------------------------------------------------------ 6. Desenvolvimento humano
    Q("DH", "6.2", 1,
      "O processo de mudanças biológicas e neurológicas que possibilitam o desenvolvimento de determinadas "
      "capacidades é chamado de",
      "maturação.",
      ["aprendizagem.", "hereditariedade.", "acomodação.", "internalização."],
      "Hereditariedade = características transmitidas geneticamente; ambiente = condições externas; maturação = "
      "mudanças biológicas e neurológicas; aprendizagem = aquisição pela experiência. O desenvolvimento resulta da "
      "interação desses fatores."),
    Q("DH", "6.3", 1,
      "Uma criança que já tem o esquema de \"cachorro\" vê um lobo e o chama de cachorro. Para Piaget, ela está "
      "realizando",
      "assimilação.",
      ["acomodação.", "equilibração.", "conservação.", "internalização."],
      "Assimilação = incorporar a nova informação a um esquema já existente (o lobo entra no esquema de cachorro). "
      "Acomodação seria modificar o esquema ao perceber a diferença, criando nova categoria. Equilibração é a "
      "reorganização entre as duas."),
    Q("DH", "6.3", 1,
      "Na teoria de Piaget, o desenvolvimento da **permanência do objeto** — compreender que algo continua existindo "
      "mesmo quando não está visível — é característico do estágio",
      "sensório-motor.",
      ["pré-operatório.", "operatório concreto.", "operatório formal.", "personalismo."],
      "No sensório-motor (0 a 2 anos), a criança conhece o mundo pelos sentidos e movimentos, e desenvolve a "
      "permanência do objeto. Personalismo é um estágio de Wallon, não de Piaget."),
    Q("DH", "6.3", 2,
      "Compreender que a quantidade de água permanece a mesma quando transferida para um recipiente de formato "
      "diferente indica, para Piaget, a aquisição da",
      "conservação, característica do estágio operatório concreto.",
      ["conservação, característica do estágio pré-operatório.",
       "permanência do objeto, característica do estágio operatório formal.",
       "função simbólica, característica do estágio sensório-motor.",
       "reversibilidade, característica do estágio sensório-motor."],
      "No operatório concreto (7 a 11/12 anos) surgem conservação, classificação, seriação e reversibilidade. A "
      "dificuldade de conservação é típica do pré-operatório."),
    Q("DH", "6.3", 2,
      "Egocentrismo cognitivo, animismo, faz de conta e dificuldade de conservação são características do estágio",
      "pré-operatório.",
      ["sensório-motor.", "operatório concreto.", "operatório formal.", "categorial."],
      "O pré-operatório (2 a 7 anos) é marcado pela função simbólica e pela linguagem, com egocentrismo (dificuldade "
      "de considerar outras perspectivas) e animismo (atribuir vida a objetos). Categorial é estágio de Wallon."),
    Q("DH", "6.3", 1,
      "Para Vygotsky, a **Zona de Desenvolvimento Proximal** representa a distância entre",
      "o que a pessoa consegue realizar sozinha e o que consegue realizar com a ajuda de alguém mais experiente.",
      ["o estágio sensório-motor e o operatório formal.",
       "a assimilação e a acomodação de esquemas.",
       "a hereditariedade e o ambiente.",
       "a afetividade e a inteligência."],
      "A ZDP é a distância entre o nível de desenvolvimento real (o que se faz sozinho) e o potencial (o que se faz "
      "com ajuda). O papel do professor é oferecer mediações que possibilitem novas aprendizagens."),
    Q("DH", "6.3", 2,
      "Na teoria histórico-cultural de Vygotsky, linguagem, números e sistemas de escrita são exemplos de",
      "signos, recursos simbólicos que organizam os processos psicológicos.",
      ["instrumentos, ferramentas que transformam a realidade externa.",
       "esquemas, estruturas mentais que organizam a percepção.",
       "estímulos incondicionados, que provocam respostas naturais.",
       "campos funcionais, que integram afeto e movimento."],
      "Vygotsky diferencia instrumentos (lápis, computador, martelo — transformam a realidade externa) e signos "
      "(linguagem, números, símbolos — organizam os processos psicológicos). Ambos participam da mediação."),
    Q("DH", "6.3", 2,
      "Henri Wallon compreende o desenvolvimento como processo integrado. Seus quatro campos funcionais são",
      "afetividade, movimento, inteligência e pessoa.",
      ["sensação, percepção, memória e atenção.",
       "oral, anal, fálico e genital.",
       "assimilação, acomodação, equilibração e esquema.",
       "instrumento, signo, mediação e internalização."],
      "Para Wallon, o desenvolvimento não se explica só pelo intelecto: afetividade e motricidade são fundamentais. "
      "Os campos são afetividade, movimento, inteligência e pessoa (integração dos demais)."),
    Q("DH", "6.3", 2,
      "Na teoria psicanalítica freudiana, a fase em que o prazer está relacionado ao controle dos esfíncteres, "
      "envolvendo questões de autonomia e controle, é a",
      "fase anal.",
      ["fase oral.", "fase fálica.", "fase genital.", "período de latência."],
      "Oral (0–1 ano) = boca; anal (1–3 anos) = controle dos esfíncteres; fálica (3–6 anos) = complexo de Édipo; "
      "latência (6 anos até a puberdade) = diminuição relativa das pulsões; genital (puberdade) = reorganização da "
      "sexualidade. A apostila lembra que as fases pertencem à teoria freudiana, não são etapas biológicas universais."),
    Q("DH", "6.5", 1,
      "O procedimento conhecido como **Situação Estranha**, usado para investigar padrões de apego, está associado a",
      "Mary Ainsworth.",
      ["John Bowlby.", "Erik Erikson.", "Lawrence Kohlberg.", "Henri Wallon."],
      "Bowlby formulou a teoria do apego (a figura de apego como base segura). Ainsworth investigou os padrões de "
      "apego com a Situação Estranha: seguro, inseguro evitativo, inseguro ambivalente/resistente e, depois, "
      "desorganizado."),
    Q("DH", "6.6", 2,
      "Nos estágios psicossociais de Erik Erikson, o interesse da vida adulta em contribuir para as próximas gerações "
      "e para a sociedade corresponde ao conflito",
      "generatividade × estagnação.",
      ["intimidade × isolamento.", "integridade × desespero.", "identidade × confusão de papéis.",
       "diligência × inferioridade."],
      "Intimidade × isolamento = início da vida adulta (vínculos profundos); generatividade × estagnação = vida "
      "adulta; integridade × desespero = velhice; identidade × confusão de papéis = adolescência; diligência × "
      "inferioridade = idade escolar."),
    Q("DH", "6.7", 2,
      "Na teoria do desenvolvimento moral de Kohlberg, a orientação para punição e obediência pertence ao nível",
      "pré-convencional.",
      ["convencional.", "pós-convencional.", "operatório formal.", "personalista."],
      "Pré-convencional: estágio 1 (punição e obediência) e estágio 2 (interesses próprios e trocas). Convencional: "
      "estágios 3 (aprovação) e 4 (leis e ordem). Pós-convencional: estágios 5 (contrato social) e 6 (princípios "
      "éticos universais)."),

    # ------------------------------------------------------------------ 7. Educação inclusiva
    Q("EI", "7.2", 2,
      "A diferença mais importante entre **integração** e **inclusão** escolar está",
      "na responsabilidade pela adaptação: na integração o estudante se ajusta ao sistema; na inclusão o sistema "
      "também se transforma.",
      ["no local de atendimento: a integração ocorre em escolas especiais, e a inclusão, na escola comum.",
       "no público atendido: a integração é para pessoas com deficiência, e a inclusão, para as demais.",
       "na legislação: a integração é prevista na LDB, e a inclusão, apenas no ECA.",
       "na avaliação: a integração dispensa avaliação, e a inclusão exige diagnóstico prévio."],
      "Na integração o estudante frequenta a escola comum, mas precisa se adaptar às condições existentes; na "
      "inclusão a escola transforma práticas e estruturas para garantir participação e aprendizagem de todos. "
      "Atendimento em espaços separados é segregação."),
    Q("EI", "7.3", 2,
      "Sobre o Atendimento Educacional Especializado (AEE), é correto afirmar que",
      "organiza recursos pedagógicos e de acessibilidade para eliminar barreiras, sem substituir a escolarização na "
      "classe comum.",
      ["substitui a escolarização na classe comum para os estudantes do público-alvo.",
       "é destinado a qualquer estudante com baixo rendimento escolar.",
       "dispensa o uso de tecnologia assistiva e de comunicação alternativa.",
       "é oferecido apenas em escolas especiais segregadas."],
      "O AEE identifica e organiza recursos (comunicação alternativa, materiais acessíveis, tecnologia assistiva) "
      "para eliminar barreiras à participação e à aprendizagem. A apostila é explícita: não substitui a classe comum."),
    Q("EI", "7.3", 2,
      "De acordo com a política educacional brasileira, integram o público-alvo da Educação Especial as pessoas com "
      "deficiência, com transtornos globais do desenvolvimento (incluindo o autismo) e",
      "com altas habilidades ou superdotação.",
      ["com baixo rendimento escolar sem diagnóstico.",
       "em distorção idade-série.",
       "recém-chegadas de outros países.",
       "com faltas frequentes às aulas."],
      "O público-alvo, segundo a apostila, inclui pessoas com deficiência, com transtornos globais do desenvolvimento "
      "(incluindo o autismo) e com altas habilidades ou superdotação. Dificuldades escolares, por si só, não "
      "significam deficiência ou transtorno."),
    Q("EI", "7.4", 1,
      "A lei que institui a Política Nacional de Proteção dos Direitos da Pessoa com Transtorno do Espectro Autista e "
      "a reconhece como pessoa com deficiência para todos os efeitos legais é a",
      "Lei nº 12.764/2012.",
      ["Lei nº 13.146/2015.", "Lei nº 9.394/1996.", "Lei nº 8.069/1990.", "Lei nº 10.216/2001."],
      "12.764/2012 = TEA; 13.146/2015 = Lei Brasileira de Inclusão (Estatuto da Pessoa com Deficiência); 9.394/1996 = "
      "LDB; 8.069/1990 = ECA; 10.216/2001 = Reforma Psiquiátrica."),
    Q("EI", "7.4", 1,
      "A Lei Brasileira de Inclusão, também conhecida como Estatuto da Pessoa com Deficiência, é a",
      "Lei nº 13.146/2015.",
      ["Lei nº 12.764/2012.", "Lei nº 9.394/1996.", "Lei nº 8.069/1990.", "Lei nº 4.119/1962."],
      "A LBI (13.146/2015) estabelece direitos ligados a educação, saúde, trabalho, acessibilidade, transporte e "
      "participação social. A 4.119/1962 regulamenta a profissão de psicólogo."),
    Q("EI", "7.5", 2,
      "Uma pessoa que usa cadeira de rodas encontra dificuldades para frequentar uma escola sem rampas nem elevadores. "
      "Segundo o **modelo social** da deficiência, o problema",
      "não está apenas na condição física da pessoa, mas também na falta de acessibilidade do ambiente.",
      ["está exclusivamente na condição física da pessoa, que deve ser tratada clinicamente.",
       "deve ser resolvido com a transferência da pessoa para uma escola especial.",
       "é responsabilidade apenas da família, que deve adaptar-se à escola.",
       "decorre de um transtorno de aprendizagem que exige medicação."],
      "O modelo social entende que a deficiência é produzida também pela interação entre características corporais e "
      "barreiras sociais (arquitetônicas, comunicacionais, atitudinais, tecnológicas, institucionais). O modelo médico "
      "a vê como condição individual."),
    Q("EI", "7.6", 1,
      "Um professor acredita que determinado aluno não conseguirá aprender por ter deficiência intelectual. Trata-se "
      "de uma barreira",
      "atitudinal.",
      ["arquitetônica.", "comunicacional.", "tecnológica.", "pedagógica."],
      "Barreiras atitudinais são preconceitos, discriminação e atitudes que desvalorizam as capacidades das pessoas "
      "com deficiência — é o exemplo da apostila. Arquitetônicas = espaço físico; comunicacionais = falta de recursos "
      "como intérprete de Libras; pedagógicas = metodologias rígidas."),
    Q("EI", "7.8", 2,
      "Sobre a crítica à medicalização da educação, é correto afirmar que ela",
      "não nega a existência do TDAH nem o uso de medicamentos, mas busca evitar diagnósticos precipitados e "
      "considerar os múltiplos fatores das dificuldades escolares.",
      ["afirma que o TDAH não existe e que medicamentos nunca devem ser utilizados.",
       "defende que toda dificuldade de aprendizagem seja tratada como transtorno.",
       "considera que a Ritalina tem como princípio ativo a fluoxetina.",
       "propõe que a escola atribua o problema exclusivamente ao aluno."],
      "Medicalização é interpretar problemas sociais, escolares ou relacionais predominantemente como questões "
      "médicas. A Ritalina é marca de medicamento cujo princípio ativo é o metilfenidato. Ideia central: nem todo "
      "problema de aprendizagem é um problema do aluno."),
    Q("EI", "7.9", 2,
      "A diferença entre Psicologia Educacional e Psicologia Escolar é que",
      "a Educacional é campo de produção de conhecimentos sobre os processos psicológicos na educação, e a Escolar é "
      "campo de atuação profissional do psicólogo no contexto educacional.",
      ["a Escolar produz conhecimento teórico, e a Educacional se limita ao atendimento clínico de alunos.",
       "as duas são sinônimos e designam o diagnóstico de estudantes com dificuldades.",
       "a Educacional atua apenas na educação infantil, e a Escolar, no ensino médio.",
       "a Escolar se restringe a diagnosticar e tratar estudantes individualmente."],
      "Educacional = produção de conhecimento; Escolar = atuação profissional. A atuação do psicólogo escolar não se "
      "limita a diagnosticar ou tratar: inclui formação de professores, mediação de conflitos, prevenção do bullying, "
      "inclusão e relação família-escola."),
    Q("EI", "7.10", 1,
      "O bullying caracteriza-se por comportamentos agressivos",
      "intencionais e repetitivos, envolvendo desequilíbrio de poder entre os envolvidos.",
      ["acidentais e isolados entre colegas de mesma força.",
       "restritos à agressão física, excluídas as ofensas verbais e virtuais.",
       "que devem ser tratados como simples brincadeira entre crianças.",
       "que dependem exclusivamente da responsabilização individual de quem agride."],
      "O bullying pode ser físico, verbal, psicológico, social ou virtual (cyberbullying). Não é brincadeira nem "
      "conflito pontual, e o enfrentamento exige analisar a cultura institucional, não só responsabilizar "
      "individualmente quem agride."),
    Q("EI", "7.11", 1,
      "A obra *A Produção do Fracasso Escolar*, que critica explicações individualizantes do fracasso escolar, é de",
      "Maria Helena Souza Patto.",
      ["Silvia Lane.", "Maritza Montero.", "Lev Vygotsky.", "Howard Gardner."],
      "Patto mostra que o fracasso escolar deve ser compreendido considerando condições sociais, desigualdade, "
      "preconceitos, relações institucionais, práticas pedagógicas, expectativas dos professores e organização "
      "escolar — e não como característica do aluno."),

    # ------------------------------------------------------------------ 8. Processos psicológicos básicos
    Q("PPB", "8.3", 1,
      "Detectar diferentes frequências sonoras e reconhecer que determinado som é um alarme correspondem, "
      "respectivamente, a",
      "sensação e percepção.",
      ["percepção e sensação.", "atenção e memória.", "sensação e atenção.", "memória e percepção."],
      "A sensação detecta os estímulos (recepção e transdução); a percepção organiza e interpreta, atribuindo "
      "significado. É o exemplo da apostila: detectar frequências × reconhecer música, voz ou alarme."),
    Q("PPB", "8.3", 1,
      "O princípio da Gestalt segundo o qual tendemos a completar formas incompletas é o de",
      "fechamento.",
      ["proximidade.", "semelhança.", "continuidade.", "figura e fundo."],
      "Figura e fundo = distinguir o elemento principal; proximidade = elementos próximos agrupados; semelhança = "
      "semelhantes agrupados; continuidade = padrões contínuos; fechamento = completar formas incompletas."),
    Q("PPB", "8.4", 1,
      "A capacidade de manter a concentração durante determinado período, como ao acompanhar uma aula longa, é a "
      "atenção",
      "sustentada.",
      ["seletiva.", "alternada.", "dividida.", "difusa."],
      "Seletiva = concentrar-se em um estímulo ignorando outros (estudar na biblioteca com conversas ao redor); "
      "sustentada = manter a concentração; alternada = mudar o foco entre tarefas; dividida = distribuir recursos "
      "entre atividades simultâneas."),
    Q("PPB", "8.5", 2,
      "Realizar mentalmente uma operação matemática exige manter e manipular informações temporariamente, o que "
      "corresponde à memória",
      "de trabalho.",
      ["sensorial icônica.", "episódica.", "semântica.", "implícita."],
      "Memória de trabalho = manter e manipular informações temporariamente. A de curto prazo apenas mantém pequenas "
      "quantidades (lembrar um telefone enquanto digita). Icônica é sensorial visual; episódica e semântica são "
      "declarativas de longo prazo."),
    Q("PPB", "8.5", 2,
      "Lembrar conscientemente como foi o dia da própria formatura envolve a memória",
      "episódica, um tipo de memória declarativa de longo prazo.",
      ["semântica, que armazena conhecimentos gerais e conceitos.",
       "implícita, que dispensa a recordação consciente.",
       "ecoica, que retém brevemente informações auditivas.",
       "de trabalho, que manipula informações por poucos segundos."],
      "A memória declarativa (explícita) divide-se em episódica (experiências pessoais e acontecimentos) e semântica "
      "(conhecimentos gerais). A não declarativa (implícita) inclui habilidades motoras, hábitos e condicionamento."),
    Q("PPB", "8.6", 2,
      "No condicionamento clássico de Pavlov, o som que, após ser associado repetidamente à comida, passa sozinho a "
      "provocar salivação é o",
      "estímulo condicionado.",
      ["estímulo incondicionado.", "resposta incondicionada.", "reforço positivo.", "estímulo discriminativo."],
      "A comida é o estímulo incondicionado (provoca a salivação naturalmente, resposta incondicionada). O som, antes "
      "neutro, torna-se estímulo condicionado e provoca a resposta condicionada. Reforço positivo é conceito do "
      "condicionamento operante de Skinner."),
    Q("PPB", "8.6", 3,
      "Um estudante realiza a tarefa e, com isso, deixa de receber cobranças constantes, passando a realizar as "
      "tarefas com mais frequência. Segundo Skinner, trata-se de",
      "reforço negativo, pois a retirada de um estímulo desagradável aumenta o comportamento.",
      ["punição negativa, pois um estímulo é retirado.",
       "punição positiva, pois as cobranças são desagradáveis.",
       "reforço positivo, pois o comportamento aumenta com um estímulo agradável acrescentado.",
       "extinção, pois o comportamento deixa de ser reforçado."],
      "Reforço aumenta o comportamento; punição diminui. Positivo acrescenta estímulo; negativo retira. Retirar a "
      "cobrança (desagradável) para aumentar o comportamento é reforço negativo. Atenção: reforço negativo não é "
      "punição."),
    Q("PPB", "8.6", 2,
      "Na Teoria Social Cognitiva de Albert Bandura, a crença da pessoa em sua capacidade de realizar determinada "
      "tarefa, que influencia motivação e persistência, chama-se",
      "autoeficácia.",
      ["autorrealização.", "autoestima.", "modelagem.", "motivação intrínseca."],
      "Bandura destacou a aprendizagem por observação (modelagem, observação, imitação, autorregulação) e a "
      "autoeficácia. Autorrealização é o topo da hierarquia de Maslow."),
    Q("PPB", "8.7", 2,
      "\"Todos os seres humanos são mortais; Maria é humana; portanto, Maria é mortal.\" Esse raciocínio é",
      "dedutivo, pois parte de uma afirmação geral para chegar a uma conclusão específica.",
      ["indutivo, pois parte de observações particulares para uma generalização.",
       "divergente, pois produz diferentes possibilidades criativas.",
       "indutivo, pois sua conclusão é apenas provável.",
       "intuitivo, típico do estágio pré-operatório."],
      "Dedução: do geral para o específico. Indução: de observações particulares para uma conclusão geral ou "
      "provável (por exemplo, vários metais se expandem quando aquecidos). A conclusão indutiva não tem a mesma "
      "necessidade lógica da dedutiva."),
    Q("PPB", "8.10", 3,
      "A teoria segundo a qual a emoção envolve ativação fisiológica **e** interpretação cognitiva da situação é a",
      "teoria dos dois fatores de Schachter-Singer.",
      ["teoria de James-Lange.", "teoria de Cannon-Bard.", "teoria das inteligências múltiplas.",
       "hierarquia das necessidades."],
      "James-Lange: mudanças corporais participam da experiência emocional. Cannon-Bard: experiência e respostas "
      "fisiológicas simultâneas. Schachter-Singer: ativação fisiológica + interpretação cognitiva."),
    Q("PPB", "8.11", 1,
      "Estudar Psicologia porque se gosta de compreender o comportamento humano é exemplo de motivação",
      "intrínseca.",
      ["extrínseca.", "fisiológica.", "condicionada.", "de segurança."],
      "Motivação intrínseca: a atividade é feita pelo interesse ou satisfação que proporciona. Extrínseca: para obter "
      "recompensa ou evitar consequência negativa (estudar só pela nota)."),

    # ------------------------------------------------------------------ 9. Ética
    Q("ETI", "9.2", 1,
      "Sobre a diferença entre ética e moral, é correto afirmar que",
      "a moral se relaciona aos costumes e normas de um grupo, e a ética investiga criticamente esses valores.",
      ["a ética é o conjunto de costumes de um grupo, e a moral é a reflexão filosófica sobre eles.",
       "ética e moral são sinônimos perfeitos.",
       "a ética consiste apenas em obedecer às regras estabelecidas.",
       "a moral é universal e não varia entre sociedades."],
      "Moral = valores, costumes, normas e regras compartilhados por uma sociedade ou grupo. Ética = reflexão crítica "
      "sobre esses valores e normas. A ética não consiste apenas em obedecer regras."),
    Q("ETI", "9.3", 2,
      "A formulação segundo a qual a humanidade deve ser tratada sempre como um fim em si mesma, e nunca apenas como "
      "meio, pertence à ética",
      "deontológica de Immanuel Kant.",
      ["das virtudes de Aristóteles.", "utilitarista de Bentham e Mill.", "da responsabilidade.",
       "das representações sociais de Moscovici."],
      "Kant associa a moralidade ao dever e a princípios racionais universalizáveis (imperativo categórico). Uma das "
      "formulações manda tratar a humanidade como fim em si mesma — reconhecer dignidade e autonomia."),
    Q("ETI", "9.3", 1,
      "A coragem compreendida como equilíbrio entre a covardia e a imprudência ilustra a ética",
      "das virtudes, de Aristóteles.",
      ["deontológica, de Kant.", "utilitarista, de Bentham.", "utilitarista, de Mill.", "da responsabilidade."],
      "Para Aristóteles, a vida ética envolve desenvolver virtudes pelo hábito, encontrando a medida adequada entre "
      "extremos. O utilitarismo avalia as consequências (maior benefício para o maior número)."),
    Q("ETI", "9.3", 1,
      "A teoria ética que considera moralmente adequada a ação que produz o maior benefício possível para o maior "
      "número de pessoas é o",
      "utilitarismo.",
      ["imperativo categórico.", "relativismo cultural.", "personalismo.", "etnocentrismo."],
      "O utilitarismo (Bentham e Mill) avalia as ações por suas consequências e pela promoção do bem-estar. O "
      "imperativo categórico é kantiano."),
    Q("ETI", "9.5", 1,
      "O Código de Ética Profissional do Psicólogo foi aprovado pela",
      "Resolução CFP nº 010/2005.",
      ["Resolução CFP nº 006/2019.", "Resolução CFP nº 001/1999.", "Lei nº 4.119/1962.",
       "Resolução CNS nº 466/2012."],
      "O Código de Ética é a Resolução CFP 010/2005. A 006/2019 trata dos documentos psicológicos; a 001/1999, da "
      "orientação sexual; a Lei 4.119/1962 regulamenta a profissão; a CNS 466/2012 trata de ética em pesquisa."),
    Q("ETI", "9.5", 2,
      "Em situações de conflito envolvendo o sigilo profissional, o Código de Ética prevê que o psicólogo",
      "considere o menor prejuízo e comunique apenas o estritamente necessário.",
      ["divulgue livremente as informações que considerar relevantes.",
       "mantenha o sigilo de forma absoluta, sem qualquer exceção.",
       "transfira a decisão para a pessoa atendida, sem avaliar o caso.",
       "registre as informações em documento público para resguardar-se."],
      "O sigilo é dever fundamental, mas pode ser relativizado em situações específicas previstas nas normas. Mesmo "
      "assim, o profissional decide pelo menor prejuízo e comunica só o estritamente necessário — nunca divulga "
      "livremente."),
    Q("ETI", "9.6", 2,
      "Sobre o Sistema Conselhos de Psicologia, é correto afirmar que",
      "o registro no Conselho Regional competente é necessário para o exercício regular da profissão.",
      ["o CFP atua apenas regionalmente, e os CRPs, nacionalmente.",
       "a profissão é regulamentada pela Lei nº 13.146/2015.",
       "o registro profissional é facultativo para quem atua em instituições públicas.",
       "os Conselhos não têm atribuição de fiscalização."],
      "A profissão é regulamentada pelas Leis 4.119/1962 e 5.766/1971. O CFP atua nacionalmente (orienta, "
      "regulamenta e fiscaliza) e os CRPs, regionalmente. O registro no CRP é necessário para exercer a profissão."),
    Q("ETI", "9.7", 2,
      "Assinale a associação correta entre a resolução do CFP e seu tema.",
      "Resolução CFP nº 018/2002 — atuação em relação ao preconceito e à discriminação racial.",
      ["Resolução CFP nº 001/1999 — atuação em relação às pessoas transexuais e travestis.",
       "Resolução CFP nº 001/2018 — atuação em relação à orientação sexual.",
       "Resolução CFP nº 008/2020 — Código de Ética Profissional do Psicólogo.",
       "Resolução CFP nº 010/2005 — documentos escritos produzidos pelo psicólogo."],
      "001/1999 = orientação sexual (veda tratar a homossexualidade como doença); 018/2002 = discriminação racial; "
      "001/2018 = pessoas transexuais e travestis; 008/2020 = peritos e assistentes técnicos em violência doméstica "
      "contra a mulher; 010/2005 = Código de Ética; 006/2019 = documentos."),
    Q("ETI", "9.8", 2,
      "A dimensão relacionada à busca de sentido, propósito e conexão, que pode ou não estar vinculada a uma "
      "religião, é a",
      "espiritualidade.",
      ["religiosidade.", "religião.", "moral.", "ideologia."],
      "Religião = sistema organizado de crenças, práticas e tradições; religiosidade = como o indivíduo vivencia e "
      "pratica sua religião; espiritualidade = busca de sentido, propósito e conexão, com ou sem religião. O psicólogo "
      "não pode impor crenças nem usar o atendimento para converter."),
    Q("ETI", "9.9", 2,
      "Nas três dimensões clássicas da cidadania associadas a T. H. Marshall, o direito ao voto e à possibilidade de "
      "ocupar cargos públicos pertence aos direitos",
      "políticos.",
      ["civis.", "sociais.", "difusos.", "trabalhistas."],
      "Direitos civis = liberdades individuais, igualdade perante a lei, proteção da pessoa; políticos = participação "
      "nas decisões, voto, ocupar cargos públicos; sociais = educação, saúde, trabalho, moradia e proteção social."),
]
