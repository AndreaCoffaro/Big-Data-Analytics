# Classificazione mediante reti convoluzionali

## Descrizione

Applicazione di reti neurali convoluzionali monodimensionali a dati tabellari.

Progetto universitario svolto nell'ambito
dell'insegnamento di Big Data Analytics.

## Prova con dati sintetici

Il notebook usa il CSV sintetico in `demo/` se non trova quello originale accanto al notebook. I risultati della prova servono a verificare il codice. Per replicare lo studio occorre il dataset originale descritto di seguito.

## Dataset

- File: `student-data.csv`
- Numero di record: 395

## Struttura del progetto

- `classBinConv.ipynb`: implementazione del progetto.
- `student-data.csv`: dataset richiesto.
- `requirements.txt`: dipendenze Python.

## Installazione

Eseguire dalla directory del progetto:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Esecuzione

    jupyter notebook classBinConv.ipynb

## Contesto

Progetto universitario con finalita didattiche
e sperimentali.
