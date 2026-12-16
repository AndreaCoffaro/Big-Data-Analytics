# Regressione mediante reti neurali

## Descrizione

Previsione dei valori immobiliari mediante reti neurali.

Progetto universitario svolto nell'ambito
dell'insegnamento di Big Data Analytics.

## Prova con dati sintetici

Il notebook usa il CSV sintetico in `demo/` se non trova quello originale accanto al notebook. I risultati della prova servono a verificare il codice. Per replicare lo studio occorre il dataset originale descritto di seguito.

## Dataset

- File: `housing.csv`
- Numero di record: 20640

## Struttura del progetto

- `sim5.ipynb`: implementazione del progetto.
- `housing.csv`: dataset richiesto.
- `requirements.txt`: dipendenze Python.

## Installazione

Eseguire dalla directory del progetto:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Esecuzione

    jupyter notebook sim5.ipynb

## Contesto

Progetto universitario con finalita didattiche
e sperimentali.
