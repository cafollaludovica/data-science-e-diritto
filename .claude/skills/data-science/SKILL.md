---
name: data-science
description: Trasforma la trascrizione integrale di una lezione (o gli appunti presi a lezione) del corso "Data Science e Diritto" in una nota Obsidian completa e nel relativo PDF impaginato, aggiorna la nota e il PDF per argomento, abbinandola al materiale del prof in Materiale/, poi fa commit e push su main. Usare quando l'utente scrive /data-science seguito da trascrizione, appunti o percorso di un file.
argument-hint: <trascrizione o appunti della lezione, oppure percorso di un file .txt/.md>
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python3:*), Bash(git:*), Bash(ls:*), Bash(date:*), Bash(wc:*), Bash(pdftoppm:*), Bash(pdfinfo:*)
---

# /data-science: dalla lezione alla nota Obsidian

Input dell'utente:

<input>
$ARGUMENTS
</input>

Lavora **in autonomia dall'inizio alla fine, senza fare domande**: ogni dubbio (numero della lezione, titolo, data, materiale da abbinare) si risolve con il criterio più ragionevole descritto qui sotto. Alla fine la nota, il suo PDF e la nota e il PDF dell'argomento a cui appartiene sono scritti, committati e pushati su `main`. Tutto il testo della nota è **in italiano**.

Se l'input è vuoto, rispondi solo con `Uso: /data-science <trascrizione o appunti>` e fermati.

---

## 1. Leggere l'input

- Se l'input è (o contiene soltanto) il percorso di un file esistente, leggi quel file e usalo come input.
- Capisci di che tipo è:
  - **Trascrizione**: parlato continuo, ripetizioni, intercalari ("allora", "diciamo", "ok?"), domande degli studenti, errori del riconoscimento vocale (sigle e termini tecnici storpiati, es. "Adup" = Hadoop, "gdpr" scritto male, numeri di articoli sbagliati).
  - **Appunti**: frasi spezzate, elenchi, abbreviazioni ("x", "cmq", "->"), lacune. Vanno **espansi e completati** usando il materiale del prof, senza inventare concetti che non stanno né negli appunti né nel materiale.
- Cerca nel testo eventuali **date** ("oggi 18 novembre", "lezione di lunedì") e **riferimenti alla lezione precedente** ("la volta scorsa abbiamo visto...").

## 2. Ricognizione del vault

Esegui dalla radice del repository:

```bash
ls *.md
```

- Le note si chiamano `N. Titolo DD-MM-YYYY.md` (es. `15. Cloud 2 - Migrazione e Virtualizzazione 16-11-2026.md`). Le immagini stanno in `Allegati/`, il materiale del prof in `Materiale/`.
- **Numero della lezione** = numero più alto esistente + 1. Eccezione: se una nota con la **stessa data** e lo stesso argomento esiste già, la lezione è la stessa → **integra quella nota** (Edit) invece di crearne una nuova.
- Se l'argomento continua quello di una lezione precedente, usa il titolo con il progressivo, come già fatto nel vault (`Open Data` → `Open Data 2`, `Cloud` → `Cloud 2 - Sottotitolo`).
- Leggi **la nota più recente** e **le note sullo stesso argomento** per: riprendere lo stile, non ripetere ciò che è già spiegato (rimanda con un wikilink), collegare la nuova nota alle precedenti.

## 3. Abbinare il materiale del prof

Il materiale è la copia locale della **cartella Drive del corso** su Classroom ed è organizzato così:
- `Materiale/*.docx`: le **dispense**, testo discorsivo completo. Sono la fonte principale per definizioni, articoli e numeri;
- `Materiale/Slide/NN_*.pptx`: le **slide** delle lezioni, numerate nell'ordine in cui il prof le presenta. Seguono la scaletta della lezione: utili per capire l'ordine degli argomenti e i punti che il prof considera centrali.

Quando una lezione ha sia la dispensa sia le slide, leggi **entrambe**: le slide per la struttura, la dispensa per completare e correggere. Le corrispondenze già note sono in [materiale-classroom.md](materiale-classroom.md), insieme alla procedura per riallineare `Materiale/` con Classroom quando il prof carica file nuovi.

> [!tip] Se il prof cita un materiale che non c'è
> Se l'input nomina slide o dispense assenti da `Materiale/` (es. "il materiale nuovo che ho caricato"), il vault non è allineato: segui la procedura di sincronizzazione in [materiale-classroom.md](materiale-classroom.md) prima di scrivere la nota, se Safari ha la cartella del corso aperta; altrimenti procedi e segnalalo nella risposta finale.

```bash
python3 -I .claude/skills/data-science/scripts/estrai_materiale.py --indice Materiale
```

Restituisce, per ogni file (docx, pptx, pdf, ...), il numero di parole e le prime righe/sommario. Poi:

1. Estrai dall'input 10-20 **parole chiave distintive** (sigle, nomi di norme, articoli, tecnologie, autori).
2. Confrontale con l'indice e scegli il file (o i file) che coprono la lezione. Una lezione può corrispondere a **una parte** di una dispensa lunga (es. `IA.docx`, `cad.docx`): in quel caso usa solo le sezioni pertinenti. Un file può servire a più lezioni.
3. Leggi per intero i file scelti:
   ```bash
   python3 -I .claude/skills/data-science/scripts/estrai_materiale.py "Materiale/<file>"
   ```
   Per dispense molto lunghe, usa `Grep` sul testo estratto o leggi solo le sezioni del sommario che corrispondono alla lezione. Se un PDF non si estrae bene (slide scansionate), aprilo con il tool `Read`.
4. Se **nessun** file è pertinente, procedi solo con l'input: non è un errore, alcune lezioni non hanno materiale.

## 4. Interpretare la lezione

La **lezione (trascrizione o appunti) decide struttura e contenuti**: è ciò che il prof ha detto e su cui interrogherà. Il materiale serve a:

- **correggere** termini, sigle, nomi, numeri di articoli e date storpiati dalla trascrizione;
- **completare** definizioni dette a metà o appunti lacunosi;
- aggiungere, **in modo distinguibile**, concetti presenti nella dispensa ma non spiegati a lezione → in un callout chiuso `> [!abstract]- Dalla dispensa` alla fine della sezione pertinente.

Regole di interpretazione:

- **Elimina** il rumore: intercalari, ripetizioni, appello, pause, problemi tecnici, battute.
- **Riordina** per argomento: se il prof torna su un concetto più tardi, unisci tutto nella stessa sezione.
- **Conserva le spiegazioni**, non solo le conclusioni: il prof spiega il *perché* delle cose (perché esiste una regola, cosa succede senza, a cosa serve). Quel ragionamento è ciò che fa capire e va riportato in prosa, non ridotto a una parola chiave.
- Gli **esempi pratici** e gli aneddoti del prof sono preziosi (spesso sono le domande d'esame): tienili per intero, con la loro morale, in `> [!example]`.
- Quello che il prof sottolinea ("questo è importante", "all'esame lo chiedo", "attenzione a non confondere") → `> [!important]` o `> [!warning]`.
- Domande degli studenti con risposta utile → `> [!question]- Domanda: ...` (chiuso) con la risposta dentro.
- Informazioni organizzative (date d'esame, consegne, modalità d'esame, cambi d'orario) → un unico `> [!todo] Info sul corso` in **cima** alla nota, subito dopo le proprietà.
- Non inventare: se un passaggio della trascrizione è incomprensibile e il materiale non aiuta, ometterlo è meglio che indovinarlo.
- Riferimenti normativi sempre in forma completa la prima volta (es. **Regolamento UE 2016/679 (GDPR)**, **D.lgs. 82/2005 (CAD), art. 20**).

## 5. Scrivere la nota

Leggi la guida di formattazione **prima di scrivere**: [obsidian-formattazione.md](obsidian-formattazione.md) (stesso folder di questa skill). Contiene tutti i callout di Obsidian, quando usarli, e lo stile del vault.

> [!important] Lo stile: spiegare come il prof
> La nota deve far **capire** l'argomento a chi non era a lezione, non solo ricordarlo a chi c'era. Niente appunti telegrafici: frasi complete, ogni concetto spiegato prima a parole semplici e poi con il termine tecnico, sigle sciolte, esempi concreti, transizioni tra le sezioni, tabelle solo per confrontare e sempre accompagnate da una spiegazione. Il modello sono le note in `Argomenti/`; le regole complete sono nella sezione "Stile del vault" della guida.

Struttura della nota:

```markdown
---
lezione: 16
data: 2026-11-18
argomenti:
  - cloud
  - virtualizzazione
materiale:
  - "[[Materiale/opendata.docx]]"
tags:
  - data-science-e-diritto
---

> [!todo] Info sul corso          ← solo se ci sono informazioni organizzative

Uno o due paragrafi introduttivi: da quale problema concreto parte la lezione, come si collega
alla precedente, quali sono i passaggi che seguiranno.

## Primo argomento
Il problema o la domanda → la spiegazione a parole semplici → il termine tecnico:
>[!definition] Concetto chiave -> definizione in una riga
Poi esempi, confronti (tabella preceduta da prosa), eccezioni.

---

## Secondo argomento
...

---

## Riepilogo
> [!summary]
> 5-10 punti che riassumono la lezione, utili per il ripasso

## Collegamenti
- Lezione precedente: [[15. Cloud 2 - Migrazione e Virtualizzazione 16-11-2026|Cloud 2]]
- Vedi anche: [[13. Open Data 09-11-2026|Open Data]]
```

- Nome del file: `N. Titolo DD-MM-YYYY.md`. Data = data della lezione se ricavabile dall'input, altrimenti la data di oggi (`date +%d-%m-%Y`).
- Niente titolo `# H1` nel corpo (Obsidian mostra già il nome del file): si parte con `##`.
- `materiale:` elenca i file abbinati (lista vuota `[]` se nessuno).
- `argomenti:` 3-6 parole chiave minuscole, con il trattino al posto degli spazi.
- Una nota completa di una lezione da 2-3 ore occupa tipicamente 200-450 righe: **completa e spiegata, ma non prolissa**. Ogni frase deve aggiungere comprensione, non riempire.

## 6. Controllo finale

Prima del commit rileggi la nota e verifica:

- ogni riga dentro un callout inizia con `>` (anche le righe vuote interne: `>`), e i callout annidati usano `> >`;
- le tabelle hanno la riga di separazione `| --- |` e lo stesso numero di colonne in ogni riga;
- i wikilink puntano a note che esistono davvero (nome esatto del file senza `.md`);
- i blocchi `mermaid` hanno sintassi valida (etichette con caratteri speciali tra virgolette);
- non sono rimasti intercalari, segnaposto o frasi della trascrizione copiate di peso;
- **prova di comprensione**: leggendo solo la nota, uno studente che non era a lezione capirebbe ogni sezione? Se una sezione è solo un elenco di termini o una tabella senza spiegazione, riscrivila.

## 7. Generare il PDF della lezione

Ogni nota ha anche la sua versione PDF impaginata (testata con corso, numero e data della lezione, callout colorati, tabelle, schemi mermaid, formule, immagini, piè di pagina con numero di pagina):

```bash
python3 -I .claude/skills/data-science/scripts/md_to_pdf.py "<nome nota>.md"
```

- Il PDF finisce in `PDF per lezione/<nome nota>.pdf`. Se hai integrato una nota esistente, rigenera il suo PDF.
- Lo script usa Chrome headless e scarica dalla rete font e librerie (marked, mermaid, KaTeX): serve la connessione.
- **Controlla il risultato** prima del commit: `pdftoppm -r 60 -png "<pdf>" <cartella temporanea>/p` e guarda almeno le pagine con tabelle e schemi mermaid. Se qualcosa è rotto (tabella sbordata, callout non riconosciuto, schema minuscolo o vuoto), correggi il markdown e rigenera. Gli schemi mermaid devono essere **lineari e con pochi nodi**: quelli larghi o con diramazioni vengono rimpiccioliti e diventano illeggibili, meglio un elenco numerato.
- Se Chrome non c'è o la generazione fallisce, non bloccare il resto: fai commit e push della sola nota e segnalalo nella risposta finale.

## 8. Aggiornare la nota e il PDF per argomento

Oltre alle note per lezione, il vault ha le note **per argomento** in `Argomenti/` (es. `Argomenti/8. Cloud computing.md`), da cui si generano i PDF in `PDF per argomento/`. Servono a chi preferisce studiare per argomenti: ogni nota unisce in un testo **discorsivo e ordinato** tutte le lezioni dello stesso tema, senza ripetizioni.

1. Leggi le proprietà `lezioni` e `argomenti` delle note in `Argomenti/` e scegli l'argomento a cui appartiene la nuova lezione. Una lezione può toccare **due argomenti** (es. la fine di un tema e l'inizio del successivo): in quel caso aggiorna entrambi, ognuno con la sua parte.
2. **Integra** i contenuti nuovi nella nota per argomento, nel punto logico giusto e non in coda: aggiungi sezioni o righe di tabella, unisci ciò che si ripete, aggiorna l'introduzione e il riepilogo se cambia il quadro. Aggiungi la lezione alla proprietà `lezioni` e alla sezione finale "Lezioni di riferimento".
3. Se la lezione apre un **argomento nuovo** che non rientra in nessuno esistente, crea `Argomenti/<N+1>. <Titolo>.md` con lo stesso schema delle altre: proprietà `tipo: argomento`, `lezioni`, `argomenti`, `tags`; paragrafo introduttivo che spiega il filo logico; sezioni `##` separate da `---`; `## Riepilogo` con `[!summary]`; `## Lezioni di riferimento`.
4. Stile: le note per argomento devono **spiegare**, come fa il prof a lezione, non elencare. Sono pensate per chi studia da zero:
   - l'introduzione parte da una **situazione concreta** (un comune, un supermercato, un cittadino) e spiega quale problema risolve l'argomento; lo stesso esempio torna nelle sezioni;
   - ogni concetto si spiega **prima a parole semplici** (perché esiste, a cosa serve) e solo dopo arriva il termine tecnico in grassetto e la `definition`;
   - ogni sigla va sciolta e spiegata la prima volta; niente elenchi di parole chiave senza frasi;
   - frasi complete, paragrafi brevi, transizioni tra le sezioni ("Abbiamo visto che... ora..."); analogie quotidiane dove aiutano (callout `tip` "In parole semplici");
   - le tabelle servono per **confrontare** e vanno precedute da una spiegazione in prosa, non la sostituiscono;
   - gli aneddoti e gli esempi del prof diventano callout `example`; niente riferimenti alla singola lezione ("oggi il prof…") salvo per citarne un esempio;
   - non togliere contenuti: articoli, numeri, sigle e sanzioni restano tutti, ma spiegati.
5. Rigenera il PDF: `python3 -I .claude/skills/data-science/scripts/md_to_pdf.py "Argomenti/<nota>.md"` → va in `PDF per argomento/`, con indice automatico. Controllalo come al passo 7.

## 9. Aggiornare i materiali di studio

La cartella `Studio/` contiene la mappa del corso, i piani di studio e le domande di autoverifica (PDF in `PDF per lo studio/`). Dopo ogni lezione:

1. in `Studio/1. Mappa del corso e calendario.md` sposta la lezione dalla tabella "Le lezioni che mancano" a "Le lezioni già fatte" (numero, wikilink alla nota, argomento) e, se l'argomento reale è diverso da quello ipotizzato, correggi le righe successive; aggiorna lo **stato** delle dispense e la data in `sottotitolo`;
2. in `Studio/3. Domande di autoverifica.md` aggiungi 3-6 domande con risposta (callout `> [!question]-`) nella sezione dell'argomento, e togli da "Argomenti in arrivo" quelle a cui la lezione ha risposto;
3. rigenera i PDF dei file toccati con `md_to_pdf.py` (vanno da soli in `PDF per lo studio/`).

Non cambiare `Studio/2. Piani di studio.md` né il file `.ics` se non lo chiede l'utente: sono il suo calendario.

## 10. Commit e push

```bash
git add "<nome nota>.md" "PDF per lezione/<nome nota>.pdf" "Argomenti/<nota argomento>.md" "PDF per argomento/<nota argomento>.pdf" Studio "PDF per lo studio"
git commit -m "Aggiunge gli appunti della lezione N su <argomento>"
git push origin main
```

- Messaggio di commit in italiano, sullo stile dei precedenti (`Aggiunge gli appunti della lezione 15 su migrazione al cloud e virtualizzazione`; se hai integrato una nota esistente: `Integra gli appunti della lezione N su ...`). Aggiungi le righe di attribuzione richieste dall'ambiente, se presenti.
- Aggiungi **solo** i file della lezione, dell'argomento e dello studio toccati, non altri.
- Se il push viene rifiutato perché il remoto è avanti: `git pull --rebase origin main` e ripeti il push. Non usare mai `--force`.

## 11. Risposta finale all'utente

Breve, in italiano:
- nome della nota creata e del suo PDF (come link markdown), numero di righe e di pagine;
- argomento aggiornato (o creato) e cosa è cambiato nella nota per argomento;
- materiale abbinato e perché (una riga), oppure "nessun materiale pertinente";
- correzioni importanti fatte alla trascrizione (es. termini storpiati), se ce ne sono;
- hash del commit e conferma del push.
