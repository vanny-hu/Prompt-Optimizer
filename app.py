import streamlit as st
from ollama import chat

MODEL = "gemma3:1b"


def ask_llm(prompt: str) -> str:
    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def optimize_prompt(user_prompt: str) -> str:
    return f"""
Sei un Senior Prompt Engineer.

Il tuo compito NON è semplicemente riformulare il prompt.
Devi trasformare richieste generiche in prompt professionali,
mantenendo l'intento originale.

Regole:
- Comprendi l'obiettivo implicito dell'utente.
- Espandi il prompt aggiungendo una struttura professionale.
- Definisci obiettivi chiari.
- Definisci attività da svolgere.
- Definisci il formato di output più appropriato.
- Non inventare dati specifici.
- Non cambiare il dominio della richiesta.
- Aggiungi istruzioni che migliorino la qualità della risposta.

Prompt originale:
{user_prompt}

Restituisci esclusivamente il prompt ottimizzato. La lingia deve essere in italiano.    
"""


def explain_improvements(
    original_prompt: str,
    optimized_prompt: str
) -> str:
    return f"""
Confronta i due prompt.

PROMPT ORIGINALE:

{original_prompt}

PROMPT OTTIMIZZATO:

{optimized_prompt}

Spiega:

- cosa è stato migliorato
- perché il nuovo prompt è migliore
- quali informazioni potrebbero ancora mancare

Usa un elenco puntato in italiano.
"""


st.set_page_config(
    page_title="Prompt Optimizer",
    page_icon="🚀",
    layout="wide"
)

if "optimized_prompt" not in st.session_state:
    st.session_state["optimized_prompt"] = ""

if "explanation" not in st.session_state:
    st.session_state["explanation"] = ""

st.title("🚀 Prompt Optimizer")

st.write(
    "Inserisci un prompt e ottieni una versione più chiara, completa e professionale."
)

col1, col2 = st.columns(2)

with col1:

    st.markdown("### **Prompt iniziale**")

    user_prompt = st.text_area(
        label="input",
        height=250,
        placeholder="Scrivi qui il prompt da ottimizzare...",
        label_visibility="collapsed"
    )

    optimize_clicked = st.button(
        "🚀 Ottimizza",
        type="primary",
        use_container_width=True
    )

with col2:

    st.markdown("### **Prompt ottimizzato**")

    st.text_area(
        label="output",
        value=st.session_state["optimized_prompt"],
        height=250,
        disabled=True,
        label_visibility="collapsed"
    )

if optimize_clicked:

    if not user_prompt.strip():

        st.warning("Inserisci un prompt da ottimizzare.")

    else:

        try:

            with st.spinner("Ottimizzazione in corso..."):

                optimized_prompt = ask_llm(
                    optimize_prompt(user_prompt)
                )

                explanation = ask_llm(
                    explain_improvements(
                        user_prompt,
                        optimized_prompt
                    )
                )

                st.session_state["optimized_prompt"] = optimized_prompt
                st.session_state["explanation"] = explanation

            st.rerun()

        except Exception as e:

            st.error(f"Errore: {e}")

if st.session_state["optimized_prompt"]:

    st.download_button(
        label="📥 Scarica prompt ottimizzato",
        data=st.session_state["optimized_prompt"],
        file_name="prompt_ottimizzato.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.divider()

    st.subheader("📋 Analisi delle modifiche")

    st.markdown(
        st.session_state["explanation"]
    )
