#!/usr/bin/env python3
"""Monta o vídeo final de uma história curta a partir dos clipes das cenas.

Lê o mesmo cenas.json usado pelo pacote.py e procura cena01.mp4,
cena02.mp4... (ou .mov/.webm, ou imagens .png/.jpg) na pasta de mídia.
A duração de cada cena sai do tamanho da narração; com --audio, as
janelas são reescaladas para caber na narração gravada. Cena sem
arquivo vira um quadro escuro, com aviso no terminal.

Requer ffmpeg no PATH (ou informe com --ffmpeg).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FPS = 30
EXTENSOES_VIDEO = (".mp4", ".mov", ".webm", ".mkv")
EXTENSOES_IMAGEM = (".png", ".jpg", ".jpeg", ".webp")


def dimensoes(formato):
    texto = str(formato).replace(" ", "")
    if "16:9" in texto:
        return 1920, 1080
    if "1:1" in texto:
        return 1080, 1080
    if "4:5" in texto:
        return 1080, 1350
    return 1080, 1920


def executar(comando):
    resultado = subprocess.run(comando, capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
    if resultado.returncode != 0:
        raise SystemExit("ffmpeg falhou:\n" + resultado.stderr[-1200:])


def duracao_midia(ffmpeg, arquivo):
    resultado = subprocess.run([ffmpeg, "-hide_banner", "-i", str(arquivo)],
                               capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
    achado = re.search(r"Duration: (\d+):(\d+):([\d.]+)", resultado.stderr)
    if not achado:
        raise SystemExit(f"não consegui medir a duração de {arquivo}")
    return int(achado.group(1)) * 3600 + int(achado.group(2)) * 60 + float(achado.group(3))


def localizar(pasta, numero):
    for extensao in EXTENSOES_VIDEO + EXTENSOES_IMAGEM:
        for nome in (f"cena{numero:02d}{extensao}", f"cena{numero}{extensao}"):
            candidato = pasta / nome
            if candidato.exists():
                return candidato
    return None


def renderizar_cena(ffmpeg, arquivo, segundos, largura, altura, destino):
    quadros = max(1, round(segundos * FPS))
    enquadrar = (f"scale={largura}:{altura}:force_original_aspect_ratio=increase,"
                 f"crop={largura}:{altura},setsar=1,fps={FPS}")
    if arquivo is None:
        entrada = ["-f", "lavfi", "-i", f"color=c=0x141414:s={largura}x{altura}:r={FPS}"]
        filtro = []
    elif arquivo.suffix.lower() in EXTENSOES_VIDEO:
        entrada = ["-stream_loop", "-1", "-i", str(arquivo)]
        filtro = ["-vf", enquadrar]
    else:
        entrada = ["-loop", "1", "-i", str(arquivo)]
        filtro = ["-vf", enquadrar]
    executar([ffmpeg, "-y", *entrada, *filtro, "-frames:v", str(quadros),
              "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
              "-pix_fmt", "yuv420p", str(destino)])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("plano", help="arquivo cenas.json")
    parser.add_argument("midia", help="pasta com cena01.mp4, cena02.mp4...")
    parser.add_argument("saida", help="arquivo de vídeo final")
    parser.add_argument("--audio", help="narração gravada (mp3/wav); reescala os tempos")
    parser.add_argument("--musica", help="trilha de fundo, mixada bem abaixo da voz")
    parser.add_argument("--legenda", help="arquivo .srt para gravar na tela")
    parser.add_argument("--ritmo", type=float, default=2.5,
                        help="palavras por segundo da narração (padrão: 2.5)")
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "ffmpeg")
    args = parser.parse_args(argv)
    if not (shutil.which(args.ffmpeg) or Path(args.ffmpeg).exists()):
        print("ERRO: ffmpeg não encontrado no PATH", file=sys.stderr)
        return 1
    plano = json.loads(Path(args.plano).read_text(encoding="utf-8"))
    cenas = plano["cenas"]
    largura, altura = dimensoes(plano.get("formato", "9:16"))
    duracoes = [max(1.0, len(str(c["narracao"]).split()) / args.ritmo) for c in cenas]
    if args.audio:
        real = duracao_midia(args.ffmpeg, args.audio)
        fator = real / sum(duracoes)
        duracoes = [d * fator for d in duracoes]
        print(f"Narração de {real:.1f}s: tempos ajustados pelo fator {fator:.2f}.")
    pasta = Path(args.midia)
    faltando = []
    with tempfile.TemporaryDirectory() as temporaria:
        trabalho = Path(temporaria)
        trechos = []
        for numero, (cena, segundos) in enumerate(zip(cenas, duracoes), start=1):
            arquivo = localizar(pasta, numero)
            if arquivo is None:
                faltando.append(numero)
            trecho = trabalho / f"trecho{numero:03d}.mp4"
            renderizar_cena(args.ffmpeg, arquivo, segundos, largura, altura, trecho)
            trechos.append(trecho)
            print(f"cena {numero:02d}: {segundos:.1f}s "
                  f"({arquivo.name if arquivo else 'sem mídia, quadro escuro'})")
        lista = trabalho / "lista.txt"
        lista.write_text("\n".join(f"file '{t.as_posix()}'" for t in trechos) + "\n",
                         encoding="utf-8")
        unido = trabalho / "unido.mp4"
        executar([args.ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                  "-c", "copy", str(unido)])
        comando = [args.ffmpeg, "-y", "-i", str(unido)]
        total = sum(duracoes)
        if args.audio or args.musica:
            if args.audio:
                comando += ["-i", args.audio]
                voz = "[1:a]aresample=48000[voz]"
                rotulo_voz = "[voz]"
                proximo = 2
            else:
                voz = f"anullsrc=r=48000:cl=stereo,atrim=0:{total:.2f}[voz]"
                rotulo_voz = "[voz]"
                proximo = 1
            filtro = voz
            if args.musica:
                comando += ["-stream_loop", "-1", "-i", args.musica]
                filtro += (f";[{proximo}:a]aresample=48000,volume=0.1,"
                           f"afade=t=out:st={max(0.0, total - 2):.2f}:d=2[trilha]"
                           f";{rotulo_voz}[trilha]amix=inputs=2:duration=first:normalize=0[mix]"
                           ";[mix]loudnorm=I=-14:TP=-1.5:LRA=11[som]")
            else:
                filtro += f";{rotulo_voz}loudnorm=I=-14:TP=-1.5:LRA=11[som]"
            comando += ["-filter_complex", filtro, "-map", "0:v", "-map", "[som]",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest"]
        if args.legenda:
            caminho = Path(args.legenda).resolve().as_posix().replace(":", "\\:")
            comando += ["-vf", f"subtitles='{caminho}':force_style="
                               "'Fontsize=16,Outline=2,MarginV=70'",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p"]
        else:
            comando += ["-c:v", "copy"]
        executar(comando + [args.saida])
    print(f"\nVídeo pronto: {args.saida} ({len(cenas)} cenas, {total:.1f}s, "
          f"{largura}x{altura})")
    if faltando:
        print("AVISO: cenas sem mídia:", faltando)
    return 0


if __name__ == "__main__":
    sys.exit(main())
