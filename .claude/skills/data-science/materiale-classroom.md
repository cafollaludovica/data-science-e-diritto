# Materiale del prof: corrispondenze e sincronizzazione con Classroom

`Materiale/` è la copia locale della cartella Drive **"Data Science e Diritto"** collegata alla Classroom del corso (account universitario, `authuser=1`). Le dispense stanno in `Materiale/`, le slide in `Materiale/Slide/`. I nomi dei file restano **identici a quelli del prof**, refusi compresi (`Interpoerabilità.docx`, `DistribuitedLeadger&Cryptoasset.docx`), così il confronto con Drive resta immediato.

## Corrispondenze argomento → materiale

Allineate al 1° dicembre 2026 (42 file su Drive: 24 dispense, 18 slide numerate e 2 presentazioni extra).

| Argomento (`Argomenti/`) | Dispense | Slide |
| --- | --- | --- |
| 1. Big Data e Hadoop | `BigDataAnalytics.docx`, `hadoop.docx`, `NoSQL.docx`, `bigdata_Analytics.docx` (IoT, data engineering) | `01_BigDataAnalytics`, `06_NoSQL`, `08_Hadoop`, `18_esercitazione` (ripasso su `bigdata_Analytics.docx`) |
| 2. Data Warehouse, Data Lake ed ETL | `DataWarehouse.docx`, `businessIntelligence.docx` | `02_DataWarehouse`, `07_businessIntelligence` |
| 3. Analisi dei dati, KDD e Machine Learning | `kdd.docx`, `IA.docx` (§1-7), `bigdata_Analytics.docx` (statistica, valutazione dei modelli) | `03_IA`, `09_kdd` |
| 4. Linguaggio naturale, ontologie e web semantico | `Ontologie.docx`, `IA.docx` (NLP) | `05_Ontologie` |
| 5. GDPR e regolamentazione dell'IA | `regolamentoUePrivacy.docx`, `IA.docx` (§8-14: AI Act, NIST, HUDERIA, ISO 42001) | `04_Privacy`, `03_IA` |
| 6. Amministrazione digitale e interoperabilità | `cad.docx`, `pec.docx`, `piattaformaSENDAppIO.docx`, `lineeguidaacquisizioneeriuso.docx`, `SPC.docx`, `Interpoerabilità.docx` (ModI, porte di dominio), `SOA.docx`, `WSREST.docx`, `cloud.docx` (§2.2 PDND e Single Digital Gateway nel PNRR) | `10_cad`, `13_Interoperabilita`, `14_SOA`, `15_WSREST` |
| 7. Open Data | `opendata.docx` | `11_opendata` |
| 8. Cloud computing | `Cloud_Computing.docx`, `cloud.docx` (PNRR: Strategia Cloud Italia, Polo Strategico Nazionale) | `12_Cloud_Computing` |
| *(nuovo)* Sicurezza dei dati | — | `16_sicurezza` (triade CIA, cubo di McCumber, risk management) |
| *(nuovo)* Distributed ledger e cripto-attività | `DistribuitedLeadger&Cryptoasset.docx` | `17DistribuitedLedger` |

Presentazioni extra, non legate a una lezione teorica: `Kick-Off Studio di Fattibilita IA per la Codifica ICF_v2.1.pptx` (caso reale INPS: IA per la codifica ICF) e `La sapienza.pptx` (come trasformare un'idea in un progetto finanziabile). Usale solo se la lezione ne parla.

Quando una lezione apre un argomento *(nuovo)* della tabella, crea la nota per argomento come descritto al passo 8 della skill e aggiorna questa tabella.

## Sincronizzare `Materiale/` con Classroom

Da fare quando l'utente lo chiede o quando una lezione cita materiale che manca. Serve che in **Safari** sia aperta (anche in background) la cartella Drive del corso: dalla Classroom, "Cartella Drive del corso".

1. **Leggere l'elenco dei file.** Con AppleScript si legge il sorgente della scheda Drive; nomi e ID sono negli attributi `data-id` e `aria-label` (`"<nome> Microsoft Word Shared"`). Se la scheda è sospesa (sorgente vuoto), renderla attiva per qualche secondo con `set current tab of window 1 to tab N of window 1` e poi rileggere.
   ```bash
   osascript -e 'tell application "Safari" to get {name, URL} of every tab of window 1'
   osascript -e 'tell application "Safari" to get source of tab N of window 1' > <scratchpad>/drive.html
   ```
2. **Scaricare** con la sessione di Safari, che è già autenticata sull'account del corso. In una scheda nuova e dedicata, un file alla volta:
   ```
   https://drive.usercontent.google.com/download?id=<ID>&export=download&authuser=1
   ```
   I file arrivano in `~/Downloads`; aspettare che compaia ciascun file prima di passare al successivo. Alla fine chiudere la scheda e spostare i file in una cartella del scratchpad. (Il connettore Google Drive di Claude è collegato a un altro account e **non** vede la cartella del corso.)
3. **Confrontare** ogni file con la copia in `Materiale/` (o `Materiale/Slide/`) con `cmp`. Per i docx che risultano diversi, confrontare il testo estratto con `estrai_materiale.py` e `diff` per capire cosa è cambiato.
4. **Aggiornare**: i file nuovi si aggiungono, quelli diversi si **sostituiscono con la versione di Classroom** (è la più recente del prof), quelli identici restano. Non cancellare file locali che su Drive non ci sono più: segnalarli.
5. **Propagare**: aggiornare la tabella delle corrispondenze qui sopra, la sezione "Le dispense del prof" in `Studio/1. Mappa del corso e calendario.md` (e il suo PDF), e la proprietà `materiale:` delle note di lezione a cui il materiale nuovo si riferisce.
6. Commit e push come al passo 10 della skill, con un messaggio tipo `Sincronizza il materiale del prof con Classroom`.
