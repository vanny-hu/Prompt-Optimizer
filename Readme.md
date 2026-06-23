# 🚀 Prompt Optimizer

Prompt Optimizer è un'applicazione Streamlit che utilizza Ollama per trasformare prompt generici in prompt più chiari, completi e professionali.

L'app consente di:

- Ottimizzare automaticamente un prompt.
- Analizzare le modifiche apportate.
- Scaricare il prompt ottimizzato in formato `.txt`.
- Utilizzare modelli LLM locali tramite Ollama.

---

## Prerequisiti

Assicurati di avere installato:

- Python 3.11 o superiore
- Ollama

Scarica Ollama da:

https://ollama.com

---

## Installazione

### 1. Clonare il repository

```bash
git clone https://github.com/<tuo-utente>/prompt-optimizer.git
cd prompt-optimizer
```

### 2. Installare le dipendenze

```bash
pip install -r requirements.txt
```

### 3. Scaricare il modello

```bash
ollama pull gemma3:1b
```

---

## Avvio dell'applicazione

Verificare che Ollama sia in esecuzione.

Successivamente avviare l'app:

```bash
streamlit run app.py


---

## Utilizzo

1. Inserire il prompt nel riquadro **Prompt iniziale**.
2. Cliccare sul pulsante **🚀 Ottimizza**.
3. Visualizzare il risultato nel riquadro **Prompt ottimizzato**.
4. Consultare la sezione **Analisi delle modifiche**.
5. Scaricare il risultato tramite **📥 Scarica prompt ottimizzato**.

---

## Struttura del progetto

```text
prompt-optimizer/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Tecnologie utilizzate

- Streamlit
- Ollama
- Gemma 3 1B

---

## Licenza

Questo progetto è distribuito con licenza MIT.