#!/usr/bin/env python3
"""Converte una nota Obsidian del corso in un PDF impaginato.

Uso:
  md_to_pdf.py "16. Titolo 18-11-2026.md" [--out PDF/] [--html]

- legge le proprietà YAML (lezione, data, argomenti) per la testata;
- trasforma wikilink, immagini ![[...]], ==evidenziato==, callout, mermaid e formule;
- stampa con Chrome/Chromium headless (nessuna dipendenza Python).
Il PDF va in "PDF per lezione/" oppure, per le note con `tipo: argomento`
(cartella Argomenti/), in "PDF per argomento/", con lo stesso nome della nota. Con --html salva anche l'HTML intermedio.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CORSO = "Data Science e Diritto"

CHROME_CANDIDATI = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
]


def trova_chrome():
    for c in CHROME_CANDIDATI:
        if os.path.exists(c):
            return c
    for nome in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(nome)
        if p:
            return p
    sys.exit("Chrome/Chromium non trovato: serve per generare il PDF")


def leggi_frontmatter(testo):
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", testo, re.S)
    if not m:
        return meta, testo
    chiave = None
    for riga in m.group(1).splitlines():
        if re.match(r"^\s+-\s+", riga) and chiave:
            meta.setdefault(chiave, []).append(riga.split("-", 1)[1].strip().strip('"'))
        elif ":" in riga:
            chiave, valore = riga.split(":", 1)
            chiave, valore = chiave.strip(), valore.strip()
            meta[chiave] = valore.strip('"') if valore and valore != "[]" else []
    return meta, testo[m.end():]


def trasforma_fuori_dal_codice(testo, funzione):
    """Applica `funzione` solo al testo fuori da blocchi ``` e da `codice inline`."""
    parti = re.split(r"(```.*?```)", testo, flags=re.S)
    out = []
    for i, parte in enumerate(parti):
        if i % 2:
            out.append(parte)
            continue
        pezzi = re.split(r"(`[^`\n]+`)", parte)
        out.append("".join(p if j % 2 else funzione(p) for j, p in enumerate(pezzi)))
    return "".join(out)


def prepara_markdown(corpo, radice):
    allegati = radice / "Allegati"

    def immagine(m):
        nome, _, larghezza = m.group(1).replace("\\|", "|").partition("|")
        path = allegati / nome.strip()
        if not path.exists():
            path = radice / nome.strip()
        w = f' style="width:{int(larghezza)}px"' if larghezza.strip().isdigit() else ""
        return f'<img src="{path.resolve().as_uri()}"{w} alt="{html.escape(nome)}">'

    def wikilink(m):
        interno = m.group(1).replace("\\|", "|")
        bersaglio, _, alias = interno.partition("|")
        if alias:
            testo = alias
        else:
            nota, _, sezione = bersaglio.partition("#")
            testo = sezione or re.sub(r"^\d+\.\s*", "", nota.split("/")[-1])
        return f'<span class="wikilink">{html.escape(testo.strip())}</span>'

    def testo(t):
        t = re.sub(r"!\[\[([^\]]+)\]\]", immagine, t)
        t = re.sub(r"\[\[([^\]]+)\]\]", wikilink, t)
        t = re.sub(r"==([^=\n]+)==", r"<mark>\1</mark>", t)
        t = re.sub(r"(?<![-<])->(?!>)", "→", t)
        t = re.sub(r"(?<=\s)<-(?![-<])", "←", t)
        return t

    return trasforma_fuori_dal_codice(corpo, testo)


def titolo_da_nome(nome):
    base = re.sub(r"\.md$", "", nome)
    numero = re.match(r"^(\d+)\.\s*", base)
    base = re.sub(r"^\d+\.\s*", "", base)
    data = re.search(r"\s(\d{1,2}-\d{1,2}-\d{4})$", base)
    if data:
        base = base[: data.start()]
    return (numero.group(1) if numero else ""), base.strip(), (data.group(1) if data else "")


def formatta_data(meta_data, data_nome):
    mesi = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
            "agosto", "settembre", "ottobre", "novembre", "dicembre"]
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", meta_data or "")
    if m:
        a, me, g = m.groups()
    else:
        m = re.match(r"(\d{1,2})-(\d{1,2})-(\d{4})", data_nome or "")
        if not m:
            return ""
        g, me, a = m.groups()
    return f"{int(g)} {mesi[int(me) - 1]} {a}"


def costruisci_html(path_md, radice):
    testo = path_md.read_text(encoding="utf-8")
    meta, corpo = leggi_frontmatter(testo)
    numero, titolo, data_nome = titolo_da_nome(path_md.name)
    numero = str(meta.get("lezione") or numero)
    data = formatta_data(meta.get("data") if isinstance(meta.get("data"), str) else "", data_nome)
    argomenti = meta.get("argomenti") or []
    if isinstance(argomenti, str):
        argomenti = [argomenti]
    md = prepara_markdown(corpo, radice)

    chip = "".join(f"<span>{html.escape(a.replace('-', ' '))}</span>" for a in argomenti)
    per_argomento = meta.get("tipo") == "argomento"
    if per_argomento:
        etichetta = f"Argomento {numero}" if numero else "Argomento"
        lezioni = meta.get("lezioni") or []
        if isinstance(lezioni, str):
            lezioni = [lezioni]
        numeri = [re.match(r"\[*(\d+)\.", l).group(1) for l in lezioni if re.match(r"\[*(\d+)\.", l)]
        if numeri:
            data = ("Dalla lezione " if len(numeri) == 1 else "Dalle lezioni ") + ", ".join(numeri)
    elif meta.get("tipo") == "studio":
        etichetta = meta.get("etichetta") or "Studio"
        data = meta.get("sottotitolo") or data
    else:
        etichetta = f"Lezione {numero}" if numero else "Appunti"
    piede = f"{CORSO} · {etichetta} · {titolo}".replace('"', "'")
    template = (Path(__file__).parent / "pdf_template.html").read_text(encoding="utf-8")
    return (template
            .replace("{{TITOLO_PAGINA}}", html.escape(f"{etichetta} - {titolo}"))
            .replace("{{PIEDE}}", json.dumps(piede, ensure_ascii=False)[1:-1])
            .replace("{{CORSO}}", html.escape(CORSO))
            .replace("{{ETICHETTA}}", html.escape(etichetta))
            .replace("{{TITOLO}}", html.escape(titolo))
            .replace("{{DATA}}", html.escape(data))
            .replace("{{CHIP}}", chip)
            .replace("{{INDICE}}", "true" if per_argomento or meta.get("tipo") == "studio" else "false")
            .replace("{{MARKDOWN_JSON}}", json.dumps(md).replace("</", "<\\/")))


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    salva_html = "--html" in args
    args = [a for a in args if a != "--html"]
    out_dir = None
    if "--out" in args:
        i = args.index("--out")
        out_dir = Path(args[i + 1])
        del args[i:i + 2]

    path_md = Path(args[0]).resolve()
    # radice del vault: la prima cartella risalendo che contiene Allegati/
    radice = next((d for d in [path_md.parent, *path_md.parent.parents] if (d / "Allegati").is_dir()), path_md.parent)
    if out_dir is None:
        meta, _ = leggi_frontmatter(path_md.read_text(encoding="utf-8"))
        out_dir = radice / {"argomento": "PDF per argomento", "studio": "PDF per lo studio"}.get(meta.get("tipo"), "PDF per lezione")
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf = out_dir / (path_md.stem + ".pdf")

    pagina = costruisci_html(path_md, radice)
    with tempfile.TemporaryDirectory() as tmp:
        path_html = Path(tmp) / "nota.html"
        path_html.write_text(pagina, encoding="utf-8")
        if salva_html:
            shutil.copy(path_html, out_dir / (path_md.stem + ".html"))
        cmd = [
            trova_chrome(), "--headless=new", "--disable-gpu", "--no-sandbox",
            "--allow-file-access-from-files", "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw", "--virtual-time-budget=20000",
            f"--user-data-dir={tmp}/profilo", f"--print-to-pdf={pdf}", path_html.as_uri(),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not pdf.exists() or pdf.stat().st_size == 0:
        sys.exit(f"Generazione PDF fallita:\n{r.stderr[-2000:]}")
    print(pdf)


if __name__ == "__main__":
    main()
