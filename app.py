import streamlit as st
from ocr import extract_text_image, extract_text_pdf
from rag import generate_answer


st.set_page_config(
    page_title="RAG OCR + PDF",
    layout="wide"
)


st.markdown(
    """
    <style>

    /* Fond général */
    .stApp {
        background: linear-gradient(135deg, #F7F6CF, #B6D8F2);
        font-family: 'Segoe UI', sans-serif;
        color: #2e2e2e;
    }

    /* Titre principal */
    h1 {
        text-align: center;
        color: #5784BA;
        font-weight: 700;
    }

    /* Sous-titres */
    h2, h3 {
        color: #5784BA;
        font-weight: 600;
    }

    /* Conteneur central */
    .block-container {
        background-color: #ffffff;
        padding: 3rem;
        border-radius: 20px;
        box-shadow: 0px 10px 28px rgba(87, 132, 186, 0.25);
        max-width: 1200px;
        margin: auto;
    }

    /* Boutons */
    .stButton > button {
        background: linear-gradient(90deg, #5784BA, #9AC8EB);
        color: #ffffff;
        border: none;
        border-radius: 30px;
        padding: 12px 36px;
        font-size: 16px;
        font-weight: 600;
        transition: 0.3s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #9AC8EB, #5784BA);
        transform: scale(1.04);
    }

    /* Champ question */
    .stTextInput input {
        border-radius: 12px;
        padding: 12px;
        font-size: 15px;
        border: 1px solid #9AC8EB;
        background-color: #F7F6CF;
    }

    /* Zone texte */
    textarea {
        border-radius: 12px !important;
        background-color: #F7F6CF !important;
        font-size: 14px;
        border: 1px solid #B6D8F2;
    }

    /* Upload fichier */
    .stFileUploader {
        border: 2px dashed #5784BA;
        border-radius: 16px;
        padding: 20px;
        background-color: #F7F6CF;
    }

    /* Message succès */
    .stAlert.success {
        background-color: #F4CFDF;
        border-left: 5px solid #5784BA;
        color: #2e2e2e;
    }

    </style>
    """,
    unsafe_allow_html=True
)


st.title("RAG OCR + PDF")
st.write("Téléversez une image ou un PDF pour extraire le texte et poser vos questions.")

st.divider()

uploaded_file = st.file_uploader(
    "Choisir un fichier (PNG, JPG, JPEG ou PDF)",
    type=["png", "jpg", "jpeg", "pdf"]
)

text = ""

if uploaded_file:
    file_type = uploaded_file.name.split(".")[-1].lower()

    with st.spinner("Extraction du texte en cours..."):
        if file_type in ["png", "jpg", "jpeg"]:
            text = extract_text_image(uploaded_file)
        elif file_type == "pdf":
            text = extract_text_pdf(uploaded_file)
        else:
            st.error("Format non supporté")

if text:
    st.subheader("Texte extrait")
    st.text_area("", text, height=280)

st.divider()

question = st.text_input("Posez votre question sur le document")

if st.button("Obtenir la réponse") and text and question:
    with st.spinner("Génération de la réponse..."):
        context = "\n".join(text.split("\n")[:5])
        answer = generate_answer(context, question)

    st.subheader("Réponse")
    st.success(answer)
