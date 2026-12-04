/* Exclusão agendada de concursos/perfis temporários (config com temporario: true).

   O estado fica no servidor (Supabase, funções de supabase/exclusao-agendada.sql), chamado por REST:
     POST {url}/rest/v1/rpc/estado_exclusao   {p_concurso}
     POST {url}/rest/v1/rpc/agendar_exclusao  {p_concurso}   (o servidor grava a hora dele: now())
     POST {url}/rest/v1/rpc/cancelar_exclusao {p_concurso}
   Cada uma devolve {concurso, dias, agendado_em, cancelado_em, excluir_em, excluido_em, agora}.

   Vencido o prazo (relógio do servidor), o app tira o concurso de CONFIGS e apaga os perfis locais
   dele; o workflow .github/workflows/exclusao-agendada.yml apaga os arquivos do repositório.
   A última resposta fica guardada no navegador para esconder o perfil já na abertura seguinte,
   mesmo antes da nova consulta (ou sem internet). */
(function () {
  "use strict";
  var FP = window.FP;
  var CHAVE_CACHE = (FP.HOMOLOG ? "fazaprova:homolog:" : "fazaprova:") + "exclusoes";

  var E = (FP.exclusao = { estado: {}, erro: {}, carregando: {} });

  function servidor() {
    var s = window.SERVIDOR || {};
    return s.url && s.chave ? s : null;
  }
  E.configurado = function () { return !!servidor(); };
  E.temporarios = function () {
    var c = window.CONFIGS || {};
    return Object.keys(c).filter(function (id) { return c[id].temporario; });
  };

  function lerCache() {
    try { return JSON.parse(window.localStorage.getItem(CHAVE_CACHE) || "{}") || {}; } catch (e) { return {}; }
  }
  function gravarCache(c) {
    try { window.localStorage.setItem(CHAVE_CACHE, JSON.stringify(c)); } catch (e) { /* sem armazenamento */ }
  }

  /* Diferença entre o relógio do servidor e o do aparelho, para não depender da hora do celular. */
  function agoraServidor(st) {
    return Date.now() + ((st && st._desvio) || 0);
  }
  E.vencido = function (st) {
    if (!st) return false;
    if (st.excluido_em) return true;
    return !!(st.excluir_em && agoraServidor(st) >= Date.parse(st.excluir_em));
  };
  E.agendado = function (st) { return !!(st && st.agendado_em && !st.excluido_em); };

  function chamar(funcao, concurso) {
    var s = servidor();
    if (!s) return Promise.reject(new Error("Servidor da exclusão agendada não configurado (config/servidor.js)."));
    return fetch(s.url.replace(/\/$/, "") + "/rest/v1/rpc/" + funcao, {
      method: "POST",
      headers: { "Content-Type": "application/json", apikey: s.chave, Authorization: "Bearer " + s.chave },
      body: JSON.stringify({ p_concurso: concurso }),
      cache: "no-store"
    }).then(function (r) {
      if (!r.ok) return r.text().then(function (t) { throw new Error("Servidor respondeu " + r.status + (t ? ": " + t.slice(0, 200) : "")); });
      return r.json();
    }).then(function (st) {
      if (!st || !st.concurso) throw new Error("Concurso \"" + concurso + "\" não está cadastrado no servidor.");
      st._desvio = st.agora ? Date.parse(st.agora) - Date.now() : 0;
      E.estado[concurso] = st;
      E.erro[concurso] = null;
      // vencimento confirmado pelo servidor é definitivo (não dá mais para cancelar): vale para as próximas aberturas
      st._vencido_confirmado = E.vencido(st);
      var c = lerCache();
      c[concurso] = st;
      gravarCache(c);
      return st;
    });
  }

  /* Na abertura (antes de carregar os perfis): tira de CONFIGS o que o servidor já confirmou como vencido.
     Um agendamento guardado no cache não basta (alguém pode ter cancelado depois): esse só é mostrado
     até a nova consulta responder. */
  E.aplicarCache = function () {
    var c = lerCache();
    E.temporarios().forEach(function (id) {
      if (!c[id]) return;
      if (c[id]._vencido_confirmado) delete window.CONFIGS[id];
      else E.estado[id] = c[id];
    });
  };

  /* Remove o concurso do app agora (prazo vencido): config, perfis locais e tela. */
  function remover(id) {
    var cfg = (window.CONFIGS || {})[id];
    if (!cfg) return;
    delete window.CONFIGS[id];
    var nomes = FP.store.removerConcurso(id);
    FP.aviso("O perfil " + (cfg.nome_curto || cfg.nome) + " foi excluído (prazo de " + (cfg.exclusao_dias || 7) + " dias vencido)" +
      (nomes.length ? ". Perfis apagados neste aparelho: " + nomes.join(", ") : "") + ".");
    if (FP.ui && FP.ui.ir) FP.ui.ir("#/");
  }

  /* Consulta o servidor para cada concurso temporário; ao terminar, chama aoMudar() se houver tela a redesenhar. */
  E.atualizar = function (aoMudar) {
    if (!servidor()) return Promise.resolve();
    ultima = Date.now();
    return Promise.all(E.temporarios().map(function (id) {
      E.carregando[id] = true;
      return chamar("estado_exclusao", id).then(function (st) {
        E.carregando[id] = false;
        if (E.vencido(st)) remover(id);
      }, function (err) {
        E.carregando[id] = false;
        E.erro[id] = String(err && err.message || err);
      });
    })).then(function () { if (aoMudar) aoMudar(); });
  };

  E.agendar = function (id) {
    return chamar("agendar_exclusao", id).then(function (st) { if (E.vencido(st)) remover(id); return st; });
  };
  E.cancelar = function (id) {
    return chamar("cancelar_exclusao", id).then(function (st) {
      if (E.vencido(st)) { remover(id); throw new Error("o prazo já tinha vencido e o perfil foi excluído"); }
      if (E.agendado(st)) throw new Error("o servidor não aceitou o cancelamento");
      return st;
    });
  };

  /* Ao abrir a tela inicial de um perfil temporário: nova consulta se a última tiver mais de 1 minuto. */
  var ultima = 0;
  E.atualizarSeAntigo = function (aoMudar) {
    if (Date.now() - ultima < 60000) return;
    ultima = Date.now();
    E.atualizar(aoMudar);
  };

  /* "sexta-feira, 11/12/2026, 14:05" */
  E.fmtData = function (iso) {
    var d = new Date(iso);
    return d.toLocaleDateString("pt-BR", { weekday: "long", day: "2-digit", month: "2-digit", year: "numeric" }) +
      ", " + d.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" });
  };
  /* "faltam 6 dias e 23 h" */
  E.fmtFalta = function (st) {
    var ms = Date.parse(st.excluir_em) - agoraServidor(st);
    if (ms <= 0) return "prazo vencido";
    var min = Math.ceil(ms / 60000), d = Math.floor(min / 1440), h = Math.floor((min % 1440) / 60);
    min %= 60;
    if (d) return "faltam " + d + (d === 1 ? " dia" : " dias") + (h ? " e " + h + " h" : "");
    return "faltam " + (h ? h + " h" + (min ? " e " : "") : "") + (min || !h ? min + " min" : "");
  };
})();
