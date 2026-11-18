# Data Science e Diritto

Appunti del corso, scritti in [Obsidian](https://obsidian.md).
Le immagini sono nella cartella `Allegati/`.

Le dispense del corso sono nella cartella `Materiale/`.

## Generare una nuova nota

In Claude Code, dalla cartella del repository:

```
/data-science <trascrizione della lezione o appunti>
```

Il comando abbina la lezione al materiale in `Materiale/`, scrive la nota Obsidian numerata con callout, tabelle e collegamenti, ne genera il PDF impaginato in `PDF/`, poi fa commit e push su `main`.

Per rigenerare il PDF di una nota qualsiasi:

```
python3 .claude/skills/data-science/scripts/md_to_pdf.py "<nota>.md"
```

La skill è in `.claude/skills/data-science/`.
