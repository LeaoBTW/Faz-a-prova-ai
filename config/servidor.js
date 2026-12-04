/*
 * Servidor da exclusão agendada de perfis temporários (ex.: Psicologia).
 *
 * O site é estático (GitHub Pages); o estado "agendado em / cancelado" precisa ficar num servidor para valer
 * para todo mundo. Usa um projeto Supabase com as funções de supabase/exclusao-agendada.sql.
 * Preencha com Project Settings → API: "Project URL" e a chave "anon public" (pode ficar no site: a tabela
 * não é acessível diretamente, só pelas funções agendar/cancelar/consultar).
 * Vazio = exclusão agendada desligada (o botão aparece desabilitado, com aviso).
 */
window.SERVIDOR = {
  url: "",
  chave: ""
};

// Teste local: com `python tools/servidor_teste.py` (http://localhost:8770) o app usa o servidor de teste,
// que imita as mesmas funções e permite avançar o relógio.
if (location.hostname === "localhost" && location.port === "8770") {
  window.SERVIDOR = { url: location.origin, chave: "teste", teste: true };
}
