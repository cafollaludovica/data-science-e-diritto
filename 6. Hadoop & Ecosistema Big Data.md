insieme di strutture che vengono combinate in un solo framework, particolarmente utile in quei contesti dove ho dati di particolare grandezza, per elaborare questo dato voglio utilizzare un sistema di elaborazione distribuito su più nodi sulla rete

>[!definition] Apache Hadoop -> ecosistema **open source** di tecnologie che permette di scrivere applicazioni che elaborano grandi quantità di dati **in parallelo** su cluster di migliaia di nodi, garantendo affidabilità e disponibilità (**fault-tolerant**)

##### Panoramica
quando ci serve hadoop?
lo usiamo come se fosse un DL ci buttiamo i dati grezzi senza elaborazione preliminare, se voglio aggiungere fonti di dati nuovi non avrò problemi in fase di importazione ma in fase di elaborazione
- per i Big Data uno dei principi chiave è conservare **tutti i dati originali**, anche se non so ancora quando li userò, quindi gli archivi diventano enormi
- si potrebbe usare un database relazionale ma costerebbe troppo (calcolo e storage), per questo Google e Facebook hanno adottato strumenti diversi dagli RDBMS come Hadoop

| RDBMS                                                                                         | Hadoop                                                                                  |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **Schema on Write**: lo schema va creato prima di caricare i dati                             | **Schema on Read**: i dati vengono copiati nel file system senza trasformazioni         |
| ogni dato deve essere trasformato nella struttura interna del database                         | le colonne vengono estratte durante la lettura                                          |
| le nuove colonne vanno aggiunte esplicitamente prima di caricare i nuovi dati                  | i nuovi dati possono essere aggiunti ed estratti in qualsiasi momento                    |

![[Pasted image 20261014121101.png|653]]

Database zone: Cassandra MongoDB, HBase e HCatalog
cassandra è particolarmente utile quando necessitiamo di una elaborazione molto veloce
HBase: database distribuito di Hadoop che archivia i dati su HDFS con una struttura **chiave/valore**
HCatalog metadati che vengono associati agli archivi

Schema Map : schema di gestione delle processazioni condivise
Yarn: gestisce le risorse del cluster (memoria, CPU, storage)

| Componente        | Descrizione                                                                                                    |
| ----------------- | -------------------------------------------------------------------------------------------------------------- |
| **Hadoop common** | strato software comune che fornisce funzioni di supporto agli altri moduli                                     |
| **HDFS**          | file system distribuito, rende i dati ridondanti nel cluster, accetta dati in qualsiasi formato                |
| **MapReduce**     | pattern per la computazione parallela e distribuita secondo il principio del **divide et impera**              |
| **YARN**          | framework per creare applicazioni di calcolo distribuito, gestisce le risorse del cluster                       |

---

##### HDFS
sistema a doppia struttura
- Namenode: Struttura centralizzata che va a gestire tutti i nodi distribuiti -> gira sul server principale, gestisce il **namespace** (elenco dei nomi dei file e dei blocchi), controlla l'accesso ai file (apertura, chiusura, modifica dei nomi) e decide come distribuire i blocchi sui nodi e la strategia di replica
- DataNode: parte elaborativa che risiede su ognuno dei nodi (struttura distribuita) -> di solito uno per nodo, gestisce fisicamente lo storage del nodo
Sistema che va a sacrificare la proprietà della consistenza, garantisce la partition tolerance e la disponibilità (availability)

> [!info] Teorema CAP (dispensa NoSQL)
> un sistema distribuito non può garantire contemporaneamente **Consistency** (ogni nodo restituisce il dato più recente), **Availability** (ogni richiesta riceve una risposta) e **Partition tolerance**, ne può avere al massimo due. Secondo la dispensa: RDBMS -> CA, HBase -> CP, Cassandra e CouchDB -> AP

Le repliche dei nodi (ridondanza), i dati sono reperibili più facilmente in quanto se dovesse cadere un nodo ce sicuramente un'altra copia,
- le richieste di lettura vengono servite dai nodi **più vicini** al client, con i dati replicati è più facile trovarne uno vicino -> recupero dei dati più efficiente
- funziona con una logica **master/slave** (namenode = master, datanode = slave)
- i file sono organizzati in una struttura gerarchica di cartelle
- quando importo i dati vengono divisi in **blocchi da 64 MB**, assegnati a più datanode (anche ridondanti) e il namenode tiene traccia di dove si trovano

---

##### MapReduce
Schema elaborativo:
Divide le operazioni in N partizioni poi Il modello di programmazione e il motore di calcolo distribuito tradizionale divide l'elaborazione in due fasi principali: _Map_ (filtraggio e smistamento dei dati) e _Reduce_ (aggregazione e sintetizzazione dei risultati).
- si basa sulla **programmazione funzionale**: a differenza del multithreading i dati non sono condivisi ma passati tra le funzioni come parametri e valori di ritorno
- ogni parte del calcolo viene elaborata in modo autonomo da un nodo, poi i risultati parziali vengono "ridotti" in un unico risultato finale
- MapReduce gestisce da solo l'esecuzione dei task, il monitoraggio e la ripetizione in caso di errore
- i **compute node** stanno insieme ai DataNode di HDFS -> il calcolo viene fatto dove i dati sono già presenti

Un job MapReduce ha 4 componenti:
1. **dati di input** su HDFS
2. **funzione map**: trasforma l'input in coppie **chiave/valore**
3. **funzione reduce**: per ogni chiave elabora i valori associati e produce una o più coppie chiave/valore in output, prima le coppie vengono ordinate per chiave e raggruppate
4. **output** scritto su un file HDFS

Svantaggi:
- overhead computazionale: per scomporre i task e ricomporre il risultato
- La velocità del sistema è = al nodo piu lento, se mi manca l'ultimo nodo non posso rispondere -> una funzione deve aspettare le altre, quindi **non è adatto al real time**

---

##### Yarn
**Yet Another Resource Negotiator**: framework che permette di creare applicazioni o infrastrutture di calcolo distribuito di **qualsiasi tipo**
- gestisce le risorse del cluster (memoria, CPU, storage)
- un'applicazione MapReduce è un job eseguito da un ApplicationManager -> MapReduce è solo **uno** dei framework che si possono costruire con YARN

---

##### Altri componenti dell'ecosistema

**HCatalog**
- livello di gestione delle tabelle e delle strutture dati di Hadoop
- Hadoop non ha uno schema fisso, lo schema si applica in lettura ed è fatto di **metadati** che permettono query simili a SQL con **HiveQL**
- mostra all'utente una **vista tabellare** dei dati in HDFS, qualunque sia il formato di origine

**Zookeeper**
infrastruttura centralizzata che **sincronizza** gli oggetti comuni del cluster, es. le configurazioni che devono essere uguali su tutti i nodi

**Ambari**
strumento con interfaccia web per la **gestione e il monitoraggio** dei cluster Hadoop:
- wizard per l'installazione dei componenti
- avvio e arresto dei servizi su ogni nodo
- monitoraggio con dashboard di metriche e **alert** via mail nelle situazioni critiche
- supporta HDFS, MapReduce, Hive, HCatalog, HBase, Zookeeper, Oozie (pianifica le operazioni di Hadoop), Pig e Sqoop (trasferisce dati da database relazionali a Hadoop)

**Pig**
piattaforma di alto livello per creare programmi MapReduce, usa il linguaggio **Pig Latin** simile a SQL invece di scrivere MapReduce in Java, si può estendere con funzioni utente (UDF) in Java, Python, JavaScript, Ruby o Groovy

**Hive**
infrastruttura di **data warehouse** costruita sopra Hadoop per riepilogo, query e analisi dei dati, le unità di dati sono database, tabelle, partizioni e cluster

**Spark**
framework open source per il calcolo distribuito, è il **superamento di MapReduce**:
- MapReduce ogni volta legge l'input da HDFS e scrive l'output su HDFS -> lento e ripetitivo
- Spark lavora **in memoria** ed esegue le query in parallelo -> molto più veloce
- ha bisogno di un **gestore di cluster** (standalone, YARN o Apache Mesos) e di un **sistema di archiviazione distribuita** (HDFS, Cassandra, Amazon S3, OpenStack Swift, Apache Kudu..)
