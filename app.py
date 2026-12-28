import requests
import streamlit as st

NOM = "Nova"                               # CHANGE LE NOM SI TU VEUX
CARACTERE = "DECRIS_SA_PERSONNALITE"       # À CHANGER
CREATEUR = "TON_PSEUDO"                    # À CHANGER

st.title(NOM)
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

if question := st.chat_input("Écris ton message"):
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    consigne = {"role": "system", "content":
                f"Tu t'appelles {NOM}. {CARACTERE}. {CREATEUR} a créé ce site ; "
                "le modèle de langage vient d'un autre éditeur. "
                "Réponds en français."}
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['CLE']}"},
            json={"model": "openai/gpt-oss-120b",
                  "messages": [consigne] + st.session_state.messages[-9:]},
            timeout=60)
        r.raise_for_status()
        reponse = r.json()["choices"][0]["message"]["content"]
        st.chat_message("assistant").write(reponse)
        st.session_state.messages.append(
            {"role": "assistant", "content": reponse})
    except requests.RequestException:
        st.session_state.messages.pop()
        st.error("Nova ne répond pas. Réessaie plus tard.")
