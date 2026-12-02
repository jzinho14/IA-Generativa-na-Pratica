"""Separa o JSON de transcrições em um arquivo Markdown por vídeo.

Uso:
    python3 scripts/separar_transcricoes.py CAMINHO_DO_JSON referencias/transcricoes

O JSON é uma lista de objetos com: id, url, title, channel, lengthSeconds,
publishDate, description, hasCaptions, transcriptPanelText.
O texto do painel vem do YouTube em português: cada trecho aparece como
"0:08", depois "8 segundos", depois a fala. Este script remove a linha de
duração por extenso e junta marca de tempo e fala na mesma linha.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ORDEM = [
    "EWvNQjAaOHw", "WPWZ8tqrd3Y", "ANDl5Tkru7g", "cIMlBw2nqfA", "j1Vk6Y-23CY",
    "mQZB0l-rhxE", "K4-flzsPraE", "qOjleN2-50c", "eSP7PLTXNy8", "yUuFvL1lK4k",
    "C33hJGt-ySg", "KrlfehIapEA", "2YHa1vhnmK0", "AGr_Xolg0Ps", "MSiAd36bGeQ",
    "44eFf-tRiSg", "EKMHiOQPwpc", "VMgEQ7ym9WU", "UaeWJK_vv-Y", "8Aoq6mJeAXI",
    "bjdBVZa66oU", "19HDQ9HppOA",
]

TEMPO = re.compile(r"^\d+:\d{2}(:\d{2})?$")
EXTENSO = re.compile(r"^(\d+ horas?)?(, | e )?(\d+ minutos?)?(, | e )?(\d+ segundos?)?$")
CABECALHO = {"Transcrição", "Pesquisar transcrição", "Neste vídeo", "Capítulos"}


def slug(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^a-zA-Z0-9]+", "-", texto).strip("-").lower()
    return texto[:60]


def limpar(painel: str) -> str:
    saida, tempo = [], None
    for linha in painel.split("\n"):
        linha = linha.strip()
        if not linha or linha in CABECALHO:
            continue
        if TEMPO.match(linha):
            tempo = linha
            continue
        if EXTENSO.match(linha):
            continue
        if linha.startswith("Capítulo "):
            saida.append(f"\n### {linha}\n")
            continue
        saida.append(f"[{tempo}] {linha}" if tempo else linha)
        tempo = None
    return "\n".join(saida).strip()


def main() -> None:
    origem, destino = Path(sys.argv[1]), Path(sys.argv[2])
    destino.mkdir(parents=True, exist_ok=True)
    videos = json.loads(origem.read_text(encoding="utf-8"))
    for v in videos:
        n = ORDEM.index(v["id"]) + 1 if v["id"] in ORDEM else 99
        minutos = round((v.get("lengthSeconds") or 0) / 60)
        corpo = limpar(v.get("transcriptPanelText") or "")
        partes = [
            f"# {v.get('title', v['id'])}",
            "",
            f"- ID: V{n:02d}",
            f"- Link: {v['url']}",
            f"- Canal: {v.get('channel', '')}",
            f"- Publicado em: {v.get('publishDate', '')}",
            f"- Duração: {minutos} min",
            "",
            "## Descrição",
            "",
            v.get("description", "").strip() or "(sem descrição)",
            "",
            "## Transcrição",
            "",
            corpo or "(vídeo sem legendas no YouTube)",
            "",
        ]
        nome = f"V{n:02d}_{slug(v.get('title', v['id']))}.md"
        (destino / nome).write_text("\n".join(partes), encoding="utf-8")
        print(f"{nome}: {len(corpo)} caracteres de transcrição")


if __name__ == "__main__":
    main()
