# Classificazione multiclasse

## Descrizione

Classificazione delle prestazioni degli studenti.

Progetto universitario svolto nell'ambito
dell'insegnamento di Big Data Analytics.

## Prova con dati sintetici

Il notebook usa il CSV sintetico in `demo/` se non trova quello originale accanto al notebook. I risultati della prova servono a verificare il codice. Per replicare lo studio occorre il dataset originale descritto di seguito.

## Dataset

- File: `hybrid_student_performance_1200.csv`
- Numero di record: 1200

## Struttura del progetto

- `esame_classMulti.ipynb`: implementazione del progetto.
- `hybrid_student_performance_1200.csv`: dataset richiesto.
- `requirements.txt`: dipendenze Python.

## Installazione

Eseguire dalla directory del progetto:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Esecuzione

    jupyter notebook esame_classMulti.ipynb

## Contesto

Progetto universitario con finalita didattiche
e sperimentali.
