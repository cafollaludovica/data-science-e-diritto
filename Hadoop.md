insieme di strutture che vengono combinate in un solo framework, particolarmente utile in quei contesti dove ho dati di particolare grandezza, per elaborare questo dato voglio utilizzare un sistema di elaborazione distribuito su più nodi sulla rete

##### Panoramica
quando ci serve hadoop?
lo usiamo come se fosse un DL ci buttiamo i dati grezzi senza elaborazione preliminare, se voglio aggiungere fonti di dati nuovi non avrò problemi in fase di importazione ma in fase di elaborazione
![[Pasted image 20261014121101.png|653]]

Database zone: Cassandra MondoDB, HBase e HCatalog
cassandra è particolarmente utile quando necessitiamo di una elaborazione molto veloce
HBase linguaggio per gestire la banca ...
HCatalog metadati che vengono associati agli archivi

Schema Map : schema di gestione delle processazioni condivise
Yarn: 

HDFS
sistema a doppia struttura
- Namenode: Struttura centralizzata che va a gestire tutti i nodi distribuiti
- DataNode: parte elaborativa che risiede su ognuno dei noti (struttura distribuita)
Sistema che va a sacrificare la proprità della consistenza, garantisce la partition tolleranze e ...

Le repliche dei nodi (ridondanza), i dati sono reperibili più facilmente in quanto se dovesse cadere un nodo ce sicuramente un'altra copia,
......

##### MapReduce
Schema elaborativo:
Divide le operazioni in N partizioni poi Il modello di programmazione e il motore di calcolo distribuito tradizionale divide l'elaborazione in due fasi principali: _Map_ (filtraggio e smistamento dei dati) e _Reduce_ (aggregazione e sintetizzazione dei risultati).
Svantaggi:
- hoverhead computazionale
- La velocità del sistema è = al nodo piu lento, se mi manca l'ultimo nodo non posso rispondere

Yarn
