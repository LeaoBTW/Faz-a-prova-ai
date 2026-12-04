/* Ponto de entrada: carrega o banco, o estado salvo e a primeira tela. */
(function () {
  "use strict";
  var FP = window.FP;
  function iniciar() {
    if (FP.HOMOLOG) {
      document.documentElement.classList.add("homolog");
      var faixa = document.getElementById("faixa-homolog");
      if (faixa) faixa.hidden = false;
    }
    var topo = document.querySelector(".topo");
    function medir() { document.documentElement.style.setProperty("--topo-h", topo.offsetHeight + "px"); }
    medir();
    window.addEventListener("resize", medir);
    // perfis temporários cuja exclusão já venceu (última consulta guardada) saem antes de carregar os perfis
    FP.exclusao.aplicarCache();
    FP.store.carregar();
    FP.store.ativarConcurso();
    // primeira visita: cria o perfil escolhendo o concurso
    if (FP.store.novo && !/^#\/./.test(location.hash)) location.hash = "#/novo-perfil";
    FP.ui.iniciar(document.getElementById("app"));
    // consulta o servidor (agendamentos feitos por outras pessoas, prazo vencido) e redesenha o aviso
    FP.exclusao.atualizar(function () { if (FP.ui.redesenharExclusao) FP.ui.redesenharExclusao(); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", iniciar);
  else iniciar();
})();
