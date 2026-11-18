# Guida di formattazione Obsidian per le note del corso

## Stile del vault (da rispettare)

Le note devono **spiegare**, come fa il prof a lezione, non elencare: chi le legge deve capire l'argomento anche se non era in aula. Il modello di riferimento sono le note in `Argomenti/` (es. `Argomenti/8. Cloud computing.md`).

**Spiegare, non elencare**
- ogni sezione si apre con il **problema** o la domanda a cui risponde ("perché serve?", "cosa succede se manca?"), poi arriva la soluzione;
- ogni concetto si spiega **prima a parole semplici** (cos'è, a cosa serve, perché esiste) e solo dopo arriva il termine tecnico in **grassetto** e il callout `definition`;
- ogni sigla si scioglie e si spiega la prima volta che compare (es. "la **PDND** (Piattaforma Digitale Nazionale Dati), cioè...");
- **esempi concreti** e quotidiani per ogni concetto astratto (un comune, un supermercato, un cittadino che cambia residenza); se possibile un esempio che ritorna in tutta la nota;
- **analogie** dove aiutano davvero (HDFS come biblioteca con più sedi, IaaS/PaaS/SaaS come la pizza), in un callout `> [!tip] In parole semplici`;
- gli aneddoti e i casi raccontati dal prof si riportano per intero, con la loro **morale**, in `> [!example]`.

**Scrittura**
- frasi complete e paragrafi brevi (3-5 righe); niente frasi spezzate da appunto, niente elenchi di sole parole chiave;
- **transizioni** tra le sezioni ("Abbiamo visto che... Ora resta da capire..."), così il testo ha un filo logico;
- gli elenchi puntati vanno bene per enumerare elementi paralleli, ma ogni punto è una frase che spiega, non un'etichetta;
- `->` solo nelle catene di processo brevi (`censimento -> analisi -> qualità`), non al posto di un ragionamento;
- **grassetto** sui termini chiave, non su frasi intere;
- registro chiaro e diretto, senza retorica e senza formule vuote ("è importante sottolineare che...").

**Struttura**
- **tabelle** per confrontare 2+ concetti su più caratteristiche (tipi, modelli, livelli, pro/contro), sempre **precedute da una spiegazione in prosa**: la tabella riassume, non sostituisce il testo;
- `---` per separare i blocchi tematici principali (tra un `##` e l'altro);
- titoli: `##` per gli argomenti, `###` per i sotto-argomenti, `####` solo se serve davvero;
- **non togliere contenuti** per spiegare meglio: articoli di legge, numeri, sigle, soglie e sanzioni restano tutti, ma spiegati.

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
| `[!definition]` | (personalizzato del vault) | come `note` (blu, icona matita) | **definizione** di un concetto, in una riga: `>[!definition] Termine -> definizione`. Arriva **dopo** la spiegazione a parole semplici, per fissare il termine tecnico di ogni concetto centrale |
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
