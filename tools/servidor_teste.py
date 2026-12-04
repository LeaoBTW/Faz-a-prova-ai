# -*- coding: utf-8 -*-
"""Servidor local para testar a exclusão agendada sem Supabase.

Serve o site (raiz do repositório) em http://localhost:8770 e imita as funções de
supabase/exclusao-agendada.sql em /rest/v1/rpc/<função>. config/servidor.js usa este servidor
automaticamente quando o site é aberto em localhost:8770.

Para simular a passagem do tempo:
    POST /teste/avancar   {"dias": 8}     adianta o relógio do servidor
    POST /teste/zerar                     volta o relógio e apaga os agendamentos
    GET  /teste/estado                    mostra o estado e o relógio

Uso: python tools/servidor_teste.py [--porta 8770] [--estado CAMINHO.json]
O estado fica em um arquivo JSON (padrão: .servidor-teste.json na raiz, ignorado pelo git).
"""
import argparse
import datetime as dt
import functools
import http.server
import json
import os
import threading

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAVA = threading.Lock()
CONCURSOS = {"psicologia": 7}  # mesmo cadastro inicial do SQL


def utc(s):
    return dt.datetime.fromisoformat(s) if s else None


class Estado:
    def __init__(self, caminho):
        self.caminho = caminho
        self.dados = {"desvio_s": 0, "linhas": {}, "log": []}
        if os.path.exists(caminho):
            with open(caminho, encoding="utf-8") as f:
                self.dados = json.load(f)
        for c, dias in CONCURSOS.items():
            self.dados["linhas"].setdefault(c, {"dias": dias, "agendado_em": None, "cancelado_em": None,
                                                "excluido_em": None})

    def salvar(self):
        with open(self.caminho, "w", encoding="utf-8") as f:
            json.dump(self.dados, f, ensure_ascii=False, indent=1)

    def agora(self):
        return dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=self.dados["desvio_s"])

    def json_de(self, c):
        e = self.dados["linhas"].get(c)
        if e is None:
            return None
        ag = utc(e["agendado_em"])
        return {"concurso": c, "dias": e["dias"], "agendado_em": e["agendado_em"], "cancelado_em": e["cancelado_em"],
                "excluir_em": (ag + dt.timedelta(days=e["dias"])).isoformat() if ag else None,
                "excluido_em": e["excluido_em"], "agora": self.agora().isoformat()}

    def rpc(self, funcao, c):
        e = self.dados["linhas"].get(c)
        agora = self.agora()
        if e is not None:
            ag = utc(e["agendado_em"])
            vence = ag + dt.timedelta(days=e["dias"]) if ag else None
            mudou = None
            if funcao == "agendar_exclusao" and ag is None and not e["excluido_em"]:
                e.update(agendado_em=agora.isoformat(), cancelado_em=None)
                mudou = "agendou"
            elif funcao == "cancelar_exclusao" and ag and not e["excluido_em"] and agora < vence:
                e.update(agendado_em=None, cancelado_em=agora.isoformat())
                mudou = "cancelou"
            elif funcao == "marcar_excluido" and ag and not e["excluido_em"] and agora >= vence:
                e.update(excluido_em=agora.isoformat())
                mudou = "excluiu"
            if mudou:
                self.dados["log"].append({"concurso": c, "acao": mudou, "em": agora.isoformat()})
                self.salvar()
        return self.json_de(c)


class Handler(http.server.SimpleHTTPRequestHandler):
    estado = None

    def _json(self, obj, status=200):
        corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def _corpo(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}") if n else {}

    def end_headers(self):
        if not self.path.startswith("/rest/") and not self.path.startswith("/teste/"):
            self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path == "/teste/estado":
            with TRAVA:
                return self._json({"agora": self.estado.agora().isoformat(), **self.estado.dados})
        return super().do_GET()

    def do_POST(self):
        with TRAVA:
            if self.path.startswith("/rest/v1/rpc/"):
                if not self.headers.get("apikey"):
                    return self._json({"message": "sem apikey"}, 401)
                funcao = self.path.rsplit("/", 1)[1]
                if funcao not in ("estado_exclusao", "agendar_exclusao", "cancelar_exclusao", "marcar_excluido"):
                    return self._json({"message": "função desconhecida"}, 404)
                return self._json(self.estado.rpc(funcao, self._corpo().get("p_concurso")))
            if self.path == "/teste/avancar":
                dias = float(self._corpo().get("dias", 0))
                self.estado.dados["desvio_s"] += int(dias * 86400)
                self.estado.salvar()
                return self._json({"agora": self.estado.agora().isoformat()})
            if self.path == "/teste/zerar":
                self.estado.dados = {"desvio_s": 0, "linhas": {}, "log": []}
                for c, dias in CONCURSOS.items():
                    self.estado.dados["linhas"][c] = {"dias": dias, "agendado_em": None, "cancelado_em": None,
                                                      "excluido_em": None}
                self.estado.salvar()
                return self._json({"ok": True})
        self.send_error(404)

    def log_message(self, fmt, *args):
        if "/rest/" in self.path or "/teste/" in self.path:
            super().log_message(fmt, *args)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, default=8770)
    ap.add_argument("--estado", default=os.path.join(RAIZ, ".servidor-teste.json"))
    args = ap.parse_args()
    Handler.estado = Estado(args.estado)
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", args.porta),
                                               functools.partial(Handler, directory=RAIZ))
    print("Site + servidor de teste em http://localhost:%d  (Ctrl+C para parar)" % args.porta, flush=True)
    servidor.serve_forever()


if __name__ == "__main__":
    main()
