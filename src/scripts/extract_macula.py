"""Extrai palavras, participantes e frames dos arquivos MACULA lowfat de Rute.

Fase F5. Saída: data/processed/ruth-words.tsv (inspeção) e, futuramente,
indivíduos RDF via rdflib.

Uso:
    python src/scripts/extract_macula.py data/raw/08-Rut-*.xml
"""

import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

FIELDS = [
    "ref", "text", "lemma", "class", "gloss", "english",
    "role", "frame", "referent", "person", "gender", "number",
]


def extract(paths: list[str], out: str = "data/processed/ruth-words.tsv") -> None:
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, delimiter="\t")
        w.writeheader()
        for p in sorted(paths):
            root = ET.parse(p).getroot()
            for word in root.iter("w"):
                row = {k: word.attrib.get(k, "") for k in FIELDS if k != "text"}
                row["text"] = word.text or ""
                w.writerow(row)
    print(f"OK -> {out}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    extract(sys.argv[1:])
