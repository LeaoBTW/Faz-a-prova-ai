# -*- coding: utf-8 -*-
"""Gera banco/psicologia.js (perfil temporário "Psicologia") a partir de tools/psicologia/questoes.py.

Uso: python3 tools/psicologia/gerar.py             (gera o arquivo e mostra as contagens)
     python3 tools/psicologia/gerar.py --conferir  (falha se o arquivo estiver desatualizado)

Ids: PSI-<SIGLA>-0001 por disciplina, na ordem de questoes.py.
A posição do gabarito é sorteada com semente fixa, de modo que as letras A–E fiquem equilibradas.
Este perfil é temporário: tools/excluir_temporario.py apaga este arquivo, a pasta tools/psicologia e
config/psicologia.js quando a exclusão agendada no site vence.
"""
import collections
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from questoes import DISCIPLINAS, SECOES, QUESTOES  # noqa: E402

CONCURSO = "psicologia"
ARQUIVO = os.path.join(RAIZ, "banco", "psicologia.js")
LETRAS = "ABCDE"
DATA = "2026-12-04"
FONTE = "Inédita – Apostila de Psicologia"
CAB = ("/*\n * Psicologia (perfil temporário) — questões criadas a partir da \"Apostila Geral de Revisão — Psicologia\".\n"
       " * Gerado por tools/psicologia/gerar.py (não editar à mão). Só para o concurso %s.\n"
       " * Cada BANCO.push recebe um objeto JSON válido (chaves entre aspas) — ver docs/esquema.md.\n */\n"
       "window.BANCO = window.BANCO || [];\n" % CONCURSO)


def montar():
    nomes = dict(DISCIPLINAS)
    n = len(QUESTOES)
    posicoes = [i % len(LETRAS) for i in range(n)]
    random.Random(2026).shuffle(posicoes)
    cont = collections.Counter()
    saida = []
    for i, q in enumerate(QUESTOES):
        cont[q["sigla"]] += 1
        qid = "PSI-%s-%04d" % (q["sigla"], cont[q["sigla"]])
        erradas = q["erradas"][:]
        random.Random(qid).shuffle(erradas)
        pos = posicoes[i]
        ordem = erradas[:pos] + [q["certa"]] + erradas[pos:]
        gab = LETRAS[pos]
        titulo = SECOES[q["sec"]]
        disc = q["sec"].split(".")[0]
        saida.append(collections.OrderedDict([
            ("id", qid), ("concursos", [CONCURSO]), ("banca_estilo", None),
            ("bloco", "psicologia"), ("materia", nomes[q["sigla"]]), ("eixo", None), ("topico", titulo),
            ("ref_apostila", {"modulo": disc, "secao": q["sec"], "titulo": titulo, "link": None}),
            ("origem", {"tipo": "apostila", "fonte": "%s §%s" % (FONTE, q["sec"]), "id_pai": None, "anulada": False}),
            ("formato", "multipla_5"), ("dificuldade", q["dif"]), ("texto_base", None),
            ("enunciado", q["enun"]), ("imagem", None), ("alternativas", dict(zip(LETRAS, ordem))), ("gabarito", gab),
            # sem "Gabarito: X" no texto: as alternativas são embaralhadas e o app já mostra a letra certa
            ("comentario", "%s\n\nRevisar: apostila, §%s %s." % (q["exp"], q["sec"], titulo)),
            ("tags", ["psicologia"]), ("embaralhavel", True), ("status", "validada"),
            ("validacao", {"por": "autor", "em": DATA, "obs": "Criada a partir da apostila; gabarito conferido no texto."}),
            ("versao", 1),
        ]))
    return saida


def checar(questoes):
    erros = []
    siglas = dict(DISCIPLINAS)
    for q, bruto in zip(questoes, QUESTOES):
        if bruto["sigla"] not in siglas:
            erros.append("%s: sigla desconhecida" % q["id"])
        if bruto["sec"] not in SECOES:
            erros.append("%s: seção sem título em SECOES: %s" % (q["id"], bruto["sec"]))
        alts = [a.strip().lower() for a in q["alternativas"].values()]
        if len(set(alts)) != 5:
            erros.append("%s: alternativas repetidas" % q["id"])
        if not bruto["exp"].strip():
            erros.append("%s: sem explicação" % q["id"])
    return erros


def texto(questoes):
    partes = [CAB]
    for q in questoes:
        partes.append("\nBANCO.push(%s);\n" % json.dumps(q, ensure_ascii=False, indent=2))
    return "".join(partes)


def main():
    questoes = montar()
    erros = checar(questoes)
    for e in erros:
        print("ERRO:", e)
    if erros:
        sys.exit(1)
    novo = texto(questoes)
    if "--conferir" in sys.argv:
        atual = open(ARQUIVO, encoding="utf-8").read() if os.path.exists(ARQUIVO) else ""
        if atual != novo:
            print("banco/psicologia.js está desatualizado: rode python3 tools/psicologia/gerar.py")
            sys.exit(1)
        print("OK: banco/psicologia.js em dia (%d questões)." % len(questoes))
        return
    with open(ARQUIVO, "w", encoding="utf-8", newline="\n") as f:
        f.write(novo)
    por_disc = collections.Counter(q["materia"] for q in questoes)
    por_letra = collections.Counter(q["gabarito"] for q in questoes)
    print("banco/psicologia.js: %d questões" % len(questoes))
    for nome, n in por_disc.items():
        print("  %-60s %3d" % (nome, n))
    print("Gabaritos: " + ", ".join("%s=%d" % kv for kv in sorted(por_letra.items())))


if __name__ == "__main__":
    main()
