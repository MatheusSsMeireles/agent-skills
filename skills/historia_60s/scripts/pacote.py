#!/usr/bin/env python3
"""Valida o plano de cenas de uma história curta e gera o material de produção.

Entrada: um JSON com titulo, formato, estilo, personagens e cenas.
Cada cena traz narracao, imagem, movimento e som; camera e mostra são
opcionais e servem para a tabela de tempos. Personagens entram nos
prompts como {nome} e são trocados pela descrição cadastrada.

Saída (pasta --saida): prompts.md, roteiro.txt, tempos.md, legendas.srt.
Retorna 1 quando encontra problema que impede a produção.
"""
import argparse
import json
import re
import sys
from pathlib import Path

MARCADOR = re.compile(r"\{([a-z][a-z0-9_]*)\}")
TERMOS_CLOSE = ("close-up", "close up", "portrait", "facing the camera",
                "looking at the camera", "talking", "speaking")
TERMOS_COSTAS = ("from behind", "back view", "silhouette", "face hidden")
LIMITE_PALAVRAS_CENA = 24


def contar_palavras(texto):
    return len(texto.split())


def relogio_srt(segundos):
    total_ms = int(round(segundos * 1000))
    horas, resto = divmod(total_ms, 3_600_000)
    minutos, resto = divmod(resto, 60_000)
    seg, ms = divmod(resto, 1000)
    return f"{horas:02d}:{minutos:02d}:{seg:02d},{ms:03d}"


def validar(plano, ritmo):
    problemas, recados = [], []
    for chave in ("titulo", "formato", "estilo", "personagens", "cenas"):
        if chave not in plano:
            problemas.append(f"campo obrigatório ausente: {chave}")
    if problemas:
        return problemas, recados, []
    elenco = plano["personagens"]
    cenas = plano["cenas"]
    if not cenas:
        problemas.append("a lista de cenas está vazia")
    vistos = set()
    janelas = []
    cursor = 0.0
    for numero, cena in enumerate(cenas, start=1):
        for chave in ("narracao", "imagem", "movimento", "som"):
            if not str(cena.get(chave, "")).strip():
                problemas.append(f"cena {numero}: '{chave}' está vazio")
        texto_imagem = str(cena.get("imagem", ""))
        for campo in ("imagem", "movimento"):
            for nome in MARCADOR.findall(str(cena.get(campo, ""))):
                vistos.add(nome)
                if nome not in elenco:
                    problemas.append(f"cena {numero}: personagem {{{nome}}} não cadastrado")
        palavras = contar_palavras(str(cena.get("narracao", "")))
        duracao = max(1.0, palavras / ritmo)
        janelas.append((cursor, cursor + duracao))
        cursor += duracao
        if palavras > LIMITE_PALAVRAS_CENA:
            problemas.append(
                f"cena {numero}: {palavras} palavras estouram um clipe curto; divida em duas")
        voz = cena.get("voz", "narrador")
        imagem_baixa = texto_imagem.lower()
        if voz == "narrador" and MARCADOR.search(texto_imagem):
            if any(t in imagem_baixa for t in TERMOS_CLOSE) and not any(
                    t in imagem_baixa for t in TERMOS_COSTAS):
                problemas.append(
                    f"cena {numero}: close de rosto com voz de narrador faz o gerador "
                    "mexer a boca do personagem; prefira plano aberto, perfil ou 3/4")
        if voz != "narrador" and len(set(MARCADOR.findall(texto_imagem))) > 1:
            recados.append(f"cena {numero}: fala de personagem com mais de um rosto em cena")
    for nome in elenco:
        if nome not in vistos:
            recados.append(f"personagem '{nome}' cadastrado mas nunca usado")
    if cenas:
        abertura = re.split(r"(?<=[.!?])\s", str(cenas[0].get("narracao", "")).strip())[0]
        if contar_palavras(abertura) / ritmo > 4:
            recados.append("a primeira frase passa de 4 segundos; encurte o gancho")
        if not str(cenas[-1].get("narracao", "")).strip().endswith("?"):
            recados.append("a última cena não fecha com pergunta")
    alvo = plano.get("duracao_alvo_s")
    if alvo and abs(cursor - alvo) > alvo * 0.3:
        recados.append(f"duração estimada de {cursor:.0f}s longe do alvo de {alvo}s")
    return problemas, recados, janelas


def descrever(texto, elenco):
    return MARCADOR.sub(lambda m: elenco.get(m.group(1), m.group(0)), texto)


def personagens_recorrentes(plano):
    contagem = {}
    for cena in plano["cenas"]:
        for nome in set(MARCADOR.findall(str(cena.get("imagem", "")))):
            contagem[nome] = contagem.get(nome, 0) + 1
    return [n for n in plano["personagens"] if contagem.get(n, 0) >= 2]


def montar_prompts(plano, narracao_no_clipe):
    elenco = plano["personagens"]
    recorrentes = personagens_recorrentes(plano)
    partes = [f"# Prompts — {plano['titulo']}", "",
              "Gere primeiro as folhas de personagem, depois as cenas na ordem. "
              "Cada bloco é autossuficiente.", ""]
    for nome in recorrentes:
        partes += [f"## Folha de {nome}", "", "```",
                   f"Gere uma imagem de referência do personagem: {elenco[nome]}. "
                   f"Três vistas de corpo inteiro lado a lado (frente, perfil e costas), "
                   f"fundo liso claro, luz suave e uniforme. Estilo: {plano['estilo']}. "
                   "Sem texto, sem letras, sem marca d'água.",
                   f"Salve como folha-{nome}.png.", "```", ""]
    for numero, cena in enumerate(plano["cenas"], start=1):
        anexos = [n for n in recorrentes if "{" + n + "}" in str(cena.get("imagem", ""))]
        titulo = f"## Cena {numero}"
        if anexos:
            titulo += " (anexar " + ", ".join(f"folha-{n}.png" for n in anexos) + ")"
        voz = cena.get("voz", "narrador")
        if not narracao_no_clipe:
            audio = f"Áudio: apenas som ambiente ({cena['som']}); ninguém fala."
        elif voz == "narrador":
            audio = (f"Áudio: narração em voz fora de cena, em português do Brasil, "
                     f"dizendo: \"{cena['narracao']}\" Fundo sonoro: {cena['som']}. "
                     "Quem aparece mantém a boca fechada.")
        else:
            audio = (f"Áudio: o personagem em cena fala em português do Brasil: "
                     f"\"{cena['narracao']}\" Fundo sonoro: {cena['som']}.")
        partes += [titulo, "", "```",
                   f"Gere um vídeo {plano['formato']}.",
                   f"Imagem: {descrever(cena['imagem'], elenco)}. Estilo: {plano['estilo']}. "
                   "Sem texto, sem letras, sem legendas, sem marca d'água.",
                   f"Movimento: {descrever(cena['movimento'], elenco)}.",
                   audio,
                   f"Salve como cena{numero:02d}.mp4.", "```", ""]
    return "\n".join(partes)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("plano", help="arquivo cenas.json")
    parser.add_argument("--saida", default="pacote", help="pasta de saída")
    parser.add_argument("--ritmo", type=float, default=2.5,
                        help="palavras por segundo da narração (padrão: 2.5)")
    parser.add_argument("--sem-narracao-no-clipe", action="store_true",
                        help="clipes só com som ambiente; a voz entra na montagem")
    args = parser.parse_args(argv)
    try:
        plano = json.loads(Path(args.plano).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        print(f"ERRO: não li o plano ({erro})", file=sys.stderr)
        return 1
    problemas, recados, janelas = validar(plano, args.ritmo)
    for item in problemas:
        print("ERRO:", item)
    for item in recados:
        print("AVISO:", item)
    if problemas:
        print(f"\n{len(problemas)} problema(s) para corrigir antes de gerar.")
        return 1
    destino = Path(args.saida)
    destino.mkdir(parents=True, exist_ok=True)
    cenas = plano["cenas"]
    (destino / "prompts.md").write_text(
        montar_prompts(plano, not args.sem_narracao_no_clipe), encoding="utf-8")
    roteiro = []
    for cena in cenas:
        voz = cena.get("voz", "narrador")
        prefixo = "" if voz == "narrador" else f"[{voz}] "
        roteiro.append(prefixo + str(cena["narracao"]).strip())
    (destino / "roteiro.txt").write_text("\n".join(roteiro) + "\n", encoding="utf-8")
    linhas = [f"# Tempos — {plano['titulo']}", "",
              "| cena | janela | narração |", "|---|---|---|"]
    for numero, (cena, (inicio, fim)) in enumerate(zip(cenas, janelas), start=1):
        linhas.append(f"| {numero} | {inicio:.1f}–{fim:.1f}s | {cena['narracao']} |")
    (destino / "tempos.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    blocos = []
    for numero, (cena, (inicio, fim)) in enumerate(zip(cenas, janelas), start=1):
        blocos.append(f"{numero}\n{relogio_srt(inicio)} --> {relogio_srt(fim)}\n{cena['narracao']}\n")
    (destino / "legendas.srt").write_text("\n".join(blocos), encoding="utf-8")
    total = janelas[-1][1] if janelas else 0
    print(f"\nPronto: {len(cenas)} cenas, duração estimada de {total:.0f}s. "
          f"Arquivos em {destino.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
