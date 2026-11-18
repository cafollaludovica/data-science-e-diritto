# Guida di formattazione Obsidian per le note del corso

## Stile del vault (da rispettare)

Lo stile è quello delle note già presenti (vedi ad esempio `15. Cloud 2 - Migrazione e Virtualizzazione 16-11-2026.md`):

- frasi **brevi e asciutte**, da appunto, non da manuale: niente introduzioni ("In questa lezione vedremo..."), niente conclusioni retoriche;
- **grassetto** sui termini chiave, non su frasi intere;
- `->` per conseguenze, passaggi logici e catene di processo (`censimento -> analisi -> qualità`);
- elenchi puntati con la minuscola iniziale e senza punto finale;
- `(es. ...)` per gli esempi brevi dentro la frase;
- **tabelle** ogni volta che si confrontano 2+ concetti su più caratteristiche (tipi, modelli, livelli, pro/contro);
- `---` per separare i blocchi tematici principali (tra un `##` e l'altro);
- titoli: `##` per gli argomenti, `###` per i sotto-argomenti, `####` solo se serve davvero.

## Callout

Sintassi:

```markdown
> [!tipo] Titolo facoltativo
> contenuto, anche su più righe
>
> - anche elenchi, tabelle, codice
```

- `> [!tipo]+ Titolo` → richiudibile, **aperto** di default
- `> [!tipo]- Titolo` → richiudibile, **chiuso** di default (per approfondimenti, domande, parti dalla dispensa)
- Callout annidati: `> > [!tipo]`
- Il tipo non distingue maiuscole/minuscole. Un tipo sconosciuto viene mostrato come `note`.

### Tipi disponibili in Obsidian e uso nel corso

| Callout | Alias | Colore | Uso nelle note del corso |
| --- | --- | --- | --- |
| `[!definition]` | (personalizzato del vault) | come `note` (blu, icona matita) | **definizione** di un concetto, in una riga: `>[!definition] Termine -> definizione`. È l'apertura tipica di ogni nota e di ogni concetto centrale |
| `[!note]` | | blu | osservazione generale, precisazione |
| `[!abstract]` | `summary`, `tldr` | azzurro | sintesi; `[!abstract]- Dalla dispensa` per i contenuti presi solo dal materiale del prof; `[!summary]` per il riepilogo finale |
| `[!info]` | | blu | contesto, dati di fatto, riferimenti normativi, numeri e date da ricordare |
| `[!todo]` | | blu | informazioni organizzative (esame, consegne, calendario) |
| `[!tip]` | `hint`, `important` | turchese | consigli, trucchi per ricordare, collegamenti utili tra concetti; `[!important]` per ciò che il prof dice essere importante o da esame |
| `[!success]` | `check`, `done` | verde | vantaggi, benefici, buone pratiche, requisiti soddisfatti |
| `[!question]` | `help`, `faq` | giallo | domande degli studenti o domande tipiche d'esame, con risposta dentro (chiuso: `[!question]-`) |
| `[!warning]` | `caution`, `attention` | arancione | eccezioni, attenzione a non confondere, limiti, casi particolari |
| `[!failure]` | `fail`, `missing` | rosso | svantaggi, cosa non è ammesso, errori tipici |
| `[!danger]` | `error` | rosso | rischi gravi, **sanzioni**, violazioni, divieti di legge |
| `[!bug]` | | rosso | problemi tecnici, vulnerabilità, punti deboli di un sistema |
| `[!example]` | | viola | esempi pratici e casi reali raccontati dal prof |
| `[!quote]` | `cite` | grigio | citazione testuale di un articolo di legge o di una frase del prof |

Non esistono tipi come `[!description]`, `[!lst]`, `[!damage]`: per una descrizione usa `[!definition]` o `[!info]`, per un elenco un normale elenco puntato (anche dentro un callout), per un danno o una sanzione `[!danger]`.

### Dosaggio

- I callout servono a far **saltare all'occhio** ciò che conta: in una nota media 8-20 callout, non uno per paragrafo.
- Il contenuto ordinario resta testo, elenchi e tabelle.
- Coppie efficaci per confronti: `[!success] Vantaggi` + `[!failure] Svantaggi`.
- Un callout per ogni definizione centrale, un `[!example]` per ogni esempio significativo, un `[!summary]` finale.

### Esempi pronti

```markdown
>[!definition] Data Warehouse -> ambiente informativo che raccoglie i dati in modo organizzato per supportare le decisioni di alto livello

> [!info] Riferimento normativo
> **D.lgs. 82/2005 (CAD), art. 20**: il documento informatico soddisfa la forma scritta quando vi è apposta una firma digitale

> [!important] All'esame
> Saper distinguere **titolare** e **responsabile** del trattamento: il prof lo chiede sempre

> [!example] Il caso INPS
> L'INPS ha sia una propria sala server sia molti applicativi sul cloud -> modello **ibrido**

> [!danger] Sanzioni
> Fino a **20 milioni di euro** o al **4% del fatturato** mondiale annuo

> [!question]- Domanda: i dati sensibili si possono mettere sul cloud?
> Sì, ma con **crittografia**, compartimentazione e misure di sicurezza specifiche

> [!abstract]- Dalla dispensa
> Concetti presenti nel materiale del prof ma non spiegati a lezione

> [!summary] Riepilogo
> - punto 1
> - punto 2
```

## Altre funzioni di Obsidian da usare

- **Proprietà** (frontmatter YAML) in cima alla nota: `lezione`, `data` (formato `YYYY-MM-DD`), `argomenti`, `materiale`, `tags`.
- **Wikilink** alle altre lezioni: `[[13. Open Data 09-11-2026|Open Data]]`; a una sezione: `[[13. Open Data 09-11-2026#Modello a cinque stelle|cinque stelle]]`. Usali quando un concetto è già spiegato altrove invece di rispiegarlo.
- **Evidenziato** `==testo==` con parsimonia, solo per la parola che non va dimenticata.
- **Mermaid** per processi, flussi, gerarchie e architetture (al posto di immagini che non abbiamo):

  ````markdown
  ```mermaid
  flowchart LR
      A[Selezione] --> B[Preprocessing] --> C[Trasformazione] --> D[Data mining] --> E[Interpretazione]
  ```
  ````

  Etichette con parentesi, due punti o caratteri accentati tra virgolette: `A["Fase 1: raccolta (dati grezzi)"]`.
- **Formule** in LaTeX: inline `$x$`, a blocco `$$ ... $$` (es. metriche, formule di confidenza e supporto).
- **Codice** con il linguaggio: ` ```sql `, ` ```python `, ` ```xml `.
- **Immagini** già presenti in `Allegati/`: `![[nome file.png|500]]`. Non creare riferimenti a immagini che non esistono.
- **Note a piè di pagina** `[^1]` solo per fonti o precisazioni marginali.
