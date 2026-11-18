#!/usr/bin/env python3
"""Estrae il testo dal materiale del prof (docx, pptx, pdf, txt, md).

Uso:
  estrai_materiale.py --indice [CARTELLA]   elenco di tutti i file con titolo e prime righe
  estrai_materiale.py FILE [FILE ...]        testo completo dei file indicati

Solo libreria standard: docx/pptx sono zip di XML, i PDF passano da `pdftotext`
(o `textutil`/`mdls` su macOS se manca).
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

ESTENSIONI = {".docx", ".pptx", ".pdf", ".txt", ".md", ".doc", ".ppt", ".odt", ".rtf"}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def testo_docx(path):
    righe = []
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    # le caselle di testo compaiono due volte (mc:Choice + mc:Fallback): tengo solo Choice
    for padre in root.iter():
        for figlio in list(padre):
            if figlio.tag.endswith("}Fallback"):
                padre.remove(figlio)
    for p in root.iter(W + "p"):
        if p.find(f".//{W}p") is not None:  # paragrafo che contiene una casella di testo
            continue
        stile = p.find(f"{W}pPr/{W}pStyle")
        t = "".join(x.text or "" for x in p.iter(W + "t")).strip()
        if not t:
            continue
        s = stile.get(W + "val", "") if stile is not None else ""
        m = re.search(r"(?:Heading|Titolo|Title)\s*(\d?)", s, re.I)
        if m:
            livello = int(m.group(1) or 1)
            t = "#" * min(livello, 6) + " " + t
        elif p.find(f"{W}pPr/{W}numPr") is not None:
            t = "- " + t
        righe.append(t)
    # tabelle: già incluse paragrafo per paragrafo, sufficiente per il confronto
    return "\n".join(righe)


def testo_pptx(path):
    out = []
    with zipfile.ZipFile(path) as z:
        slide = sorted(
            (n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)),
            key=lambda n: int(re.search(r"(\d+)", n.rsplit("/", 1)[1]).group(1)),
        )
        for i, nome in enumerate(slide, 1):
            root = ET.fromstring(z.read(nome))
            paragrafi = []
            for p in root.iter(A + "p"):
                t = "".join(x.text or "" for x in p.iter(A + "t")).strip()
                if t:
                    paragrafi.append(t)
            note = nome.replace("slides/slide", "notesSlides/notesSlide")
            testo_note = ""
            if note in z.namelist():
                nr = ET.fromstring(z.read(note))
                testo_note = " ".join(
                    (x.text or "").strip() for x in nr.iter(A + "t") if (x.text or "").strip()
                )
            out.append(f"--- Slide {i} ---\n" + "\n".join(paragrafi))
            if testo_note:
                out.append(f"[note relatore] {testo_note}")
    return "\n".join(out)


def testo_pdf(path):
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    return f"[impossibile estrarre il PDF {path}: usare il tool Read sul file]"


def testo_textutil(path):
    if shutil.which("textutil"):
        r = subprocess.run(["textutil", "-convert", "txt", "-stdout", path], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    return f"[formato non supportato senza textutil: {path}]"


def estrai(path):
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext == ".docx":
            return testo_docx(path)
        if ext == ".pptx":
            return testo_pptx(path)
        if ext == ".pdf":
            return testo_pdf(path)
        if ext in {".txt", ".md"}:
            with open(path, encoding="utf-8", errors="replace") as f:
                return f.read()
        return testo_textutil(path)
    except Exception as e:  # file corrotto o formato strano: non bloccare l'indice
        return f"[errore estraendo {path}: {e}]"


def indice(cartella):
    for radice, _, files in os.walk(cartella):
        for nome in sorted(files):
            if os.path.splitext(nome)[1].lower() not in ESTENSIONI or nome.startswith("~$"):
                continue
            path = os.path.join(radice, nome)
            testo = estrai(path)
            righe = [r.strip() for r in testo.splitlines() if r.strip() and not r.startswith("--- Slide")]
            parole = len(testo.split())
            print(f"=== {path}  ({parole} parole)")
            for r in righe[:12]:
                print("   " + r[:160])
            print()


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    if args[0] == "--indice":
        indice(args[1] if len(args) > 1 else "Materiale")
        return
    for path in args:
        print(f"=================== {path} ===================")
        print(estrai(path))
        print()


if __name__ == "__main__":
    main()
