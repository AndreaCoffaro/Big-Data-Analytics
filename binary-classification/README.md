# Classificazione binaria

## Descrizione

Classificazione del rischio di infarto mediante Machine Learning.

Progetto universitario svolto nell'ambito
dell'insegnamento di Big Data Analytics.

## Prova con dati sintetici

Il notebook usa il CSV sintetico in `demo/` se non trova quello originale accanto al notebook. I risultati della prova servono a verificare il codice. Per replicare lo studio occorre il dataset originale descritto di seguito.

## Dataset

- File: `heart_attack_prediction_dataset.csv`
- Numero di record: 8763

## Struttura del progetto

- `bin1.ipynb`: implementazione del progetto.
- `heart_attack_prediction_dataset.csv`: dataset richiesto.
- `requirements.txt`: dipendenze Python.

## Installazione

Eseguire dalla directory del progetto:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Esecuzione

    jupyter notebook bin1.ipynb

## Contesto

Progetto universitario con finalita didattiche
e sperimentali.
