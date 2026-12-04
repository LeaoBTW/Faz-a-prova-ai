# -*- coding: utf-8 -*-
"""Apaga do repositório os perfis temporários cuja exclusão agendada venceu.

Perfil temporário = config/<id>.js com `temporario: true` e a lista `arquivos: [...]` (caminhos a partir
da raiz). Apagar = remover esses arquivos/pastas e as linhas <script src="..."> deles no index.html.

Uso:
  python3 tools/excluir_temporario.py                       mostra os temporários e o estado no servidor
  python3 tools/excluir_temporario.py --aplicar             apaga os que venceram (consulta o servidor)
  python3 tools/excluir_temporario.py --aplicar --concursos psicologia   apaga sem consultar (ex.: no homolog)
  python3 tools/excluir_temporario.py --marcar psicologia   avisa o servidor que os arquivos já foram apagados
  --saida ARQ    acrescenta "excluidos=id1 id2" em ARQ (o $GITHUB_OUTPUT do workflow)

Servidor: SUPABASE_URL e SUPABASE_ANON_KEY (variáveis de ambiente) ou, na falta delas, config/servidor.js.
Só biblioteca padrão.
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import sys
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def temporarios():
    """{id: [arquivos]} dos configs com temporario: true."""
    saida = {}
    pasta = os.path.join(RAIZ, "config")
    for nome in sorted(os.listdir(pasta)):
        if not nome.endswith(".js"):
            continue
        txt = open(os.path.join(pasta, nome), encoding="utf-8").read()
        if not re.search(r"^\s*temporario:\s*true", txt, re.M):
            continue
        m_id = re.search(r'window\.CONFIGS\["([^"]+)"\]', txt)
        m_arq = re.search(r"^\s*arquivos:\s*\[(.*?)\]", txt, re.M | re.S)
        if not m_id or not m_arq:
            sys.exit("config/%s: temporário sem id ou sem a lista arquivos" % nome)
        arquivos = re.findall(r'"([^"]+)"', m_arq.group(1))
        for a in arquivos:
            if a.startswith(("/", "\\")) or ".." in a.replace("\\", "/").split("/"):
                sys.exit("config/%s: caminho inválido em arquivos: %r" % (nome, a))
        saida[m_id.group(1)] = arquivos
    return saida


def servidor():
    url, chave = os.environ.get("SUPABASE_URL", ""), os.environ.get("SUPABASE_ANON_KEY", "")
    if not (url and chave):
        txt = open(os.path.join(RAIZ, "config", "servidor.js"), encoding="utf-8").read()
        bloco = txt.split("window.SERVIDOR = {", 1)[1].split("};", 1)[0]
        url = (re.search(r'url:\s*"([^"]*)"', bloco) or [None, ""])[1]
        chave = (re.search(r'chave:\s*"([^"]*)"', bloco) or [None, ""])[1]
    return url.rstrip("/"), chave


def rpc(funcao, concurso):
    url, chave = servidor()
    if not (url and chave):
        sys.exit("Servidor não configurado (SUPABASE_URL/SUPABASE_ANON_KEY ou config/servidor.js).")
    req = urllib.request.Request(url + "/rest/v1/rpc/" + funcao, data=json.dumps({"p_concurso": concurso}).encode(),
                                 headers={"Content-Type": "application/json", "apikey": chave,
                                          "Authorization": "Bearer " + chave}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def data(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def vencido(st):
    if not st:
        return False
    if st.get("excluido_em"):
        return True
    fim, agora = data(st.get("excluir_em")), data(st.get("agora"))
    return bool(fim and agora and agora >= fim)


def apagar(concurso, arquivos):
    apagados = []
    for a in arquivos:
        p = os.path.join(RAIZ, *a.split("/"))
        if os.path.isdir(p):
            shutil.rmtree(p)
            apagados.append(a + "/")
        elif os.path.exists(p):
            os.remove(p)
            apagados.append(a)
    idx = os.path.join(RAIZ, "index.html")
    linhas = open(idx, encoding="utf-8", newline="").read().splitlines(keepends=True)
    alvo = {a for a in arquivos if a.endswith(".js")}
    novas = [l for l in linhas if not any('src="%s"' % a in l for a in alvo)]
    if len(novas) != len(linhas):
        with open(idx, "w", encoding="utf-8", newline="") as f:
            f.write("".join(novas))
        apagados.append("index.html (%d linhas <script>)" % (len(linhas) - len(novas)))
    print("%s: %s" % (concurso, ", ".join(apagados) if apagados else "nada a apagar neste branch"))
    return apagados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--concursos", nargs="*", help="apaga estes sem consultar o servidor")
    ap.add_argument("--marcar", nargs="*", help="marca no servidor como excluídos")
    ap.add_argument("--saida")
    args = ap.parse_args()

    if args.marcar is not None:
        for c in args.marcar:
            print("%s: %s" % (c, json.dumps(rpc("marcar_excluido", c), ensure_ascii=False)))
        return

    temps = temporarios()
    if args.concursos is not None:
        alvo = [c for c in args.concursos if c in temps]
    elif temps and not all(servidor()):
        # ainda sem Supabase: nada pode ter vencido (não há como agendar); não falha o workflow diário
        print("Servidor não configurado (config/servidor.js): nenhuma exclusão a conferir.")
        alvo = []
    else:
        alvo = []
        for c in temps:
            st = rpc("estado_exclusao", c)
            print("%s: %s" % (c, json.dumps(st, ensure_ascii=False)))
            if vencido(st):
                alvo.append(c)
    if not temps:
        print("Nenhum perfil temporário em config/.")
    if args.aplicar:
        for c in alvo:
            apagar(c, temps[c])
    elif alvo:
        print("Vencidos (use --aplicar para apagar): " + " ".join(alvo))
    if args.saida:
        with open(args.saida, "a", encoding="utf-8") as f:
            f.write("excluidos=%s\n" % " ".join(alvo if args.aplicar else []))


if __name__ == "__main__":
    main()
