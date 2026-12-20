
import streamlit as st
import fitz
import re
import hashlib
import os
from google import genai
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 PDF RAG Assistant")
st.caption("Upload a PDF and ask questions using AI.")

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

embedding_model = load_embedding_model()

st.header("1. Upload your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()
    current_hash = hashlib.sha256(pdf_bytes).hexdigest()

    st.success(f"Selected: {uploaded_file.name}")

    if st.button("Process PDF", type="primary"):

        try:
            with st.spinner("Processing PDF..."):

                doc = fitz.open(
                    stream=pdf_bytes,
                    filetype="pdf"
                )

                pages = []

                for page_number, page in enumerate(doc, start=1):
                    pages.append({
                        "page": page_number,
                        "text": page.get_text()
                    })

                doc.close()

                chunks = []

                for page in pages:

                    text = re.sub(
                        r"[ \t]+", " ", page["text"]
                    )
                    text = re.sub(
                        r"\n{2,}", "\n", text
                    ).strip()

                    start = 0

                    while start < len(text):

                        chunks.append({
                            "page": page["page"],
                            "text": text[start:start + 1000]
                        })

                        start += 850

                if not chunks:
                    raise ValueError(
                        "No readable text found in this PDF."
                    )

                embeddings = embedding_model.encode(
                    [c["text"] for c in chunks],
                    convert_to_numpy=True
                ).astype("float32")

                index = faiss.IndexFlatL2(
                    embeddings.shape[1]
                )
                index.add(embeddings)

                tokenized_chunks = [
                    re.findall(r"\b\w+\b", c["text"].lower())
                    for c in chunks
                ]

                bm25 = BM25Okapi(tokenized_chunks)

                st.session_state.chunks = chunks
                st.session_state.index = index
                st.session_state.bm25 = bm25
                st.session_state.pdf_hash = current_hash
                st.session_state.pdf_name = uploaded_file.name

            st.success("PDF processed successfully!")
            st.write("Total pages:", len(pages))
            st.write("Total chunks:", len(chunks))

        except Exception as e:
            st.error(f"Processing failed: {e}")

st.divider()



# --------------------------------
# 5. Hybrid Retrieval
# --------------------------------

def hybrid_search(question, top_k=3, rrf_k=60):

    chunks = st.session_state.chunks
    index = st.session_state.index
    bm25 = st.session_state.bm25

    query_embedding = embedding_model.encode(
        [question], convert_to_numpy=True
    ).astype("float32")

    _, faiss_indices = index.search(
        query_embedding, len(chunks)
    )

    tokens = re.findall(r"\b\w+\b", question.lower())
    bm25_scores = bm25.get_scores(tokens)
    bm25_indices = np.argsort(bm25_scores)[::-1]

    scores = {}

    for rank, idx in enumerate(faiss_indices[0]):
        scores[idx] = scores.get(idx, 0) + 1 / (rrf_k + rank + 1)

    for rank, idx in enumerate(bm25_indices):
        scores[idx] = scores.get(idx, 0) + 1 / (rrf_k + rank + 1)

    ranked = sorted(scores, key=scores.get, reverse=True)

    return [
        {
            "page": chunks[idx]["page"],
            "text": chunks[idx]["text"]
        }
        for idx in ranked[:top_k]
    ]


# --------------------------------
# 6. Gemini Answer Generation
# --------------------------------

def rag_answer(question):

    results = hybrid_search(question, top_k=3)

    context = "\n".join(
        f"Page {r['page']}: {r['text']}"
        for r in results
    )

    api_key = os.environ.get("GEMINI_API_KEY")
    model_name = os.environ.get("MODEL_NAME")

    if not api_key or not model_name:
        raise ValueError("Gemini API configuration is missing.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    Answer the question using ONLY the supplied PDF context.

    Do not invent information.
    If the answer is unavailable, say:
    Information not found in the document.

    Cite only pages that directly support the answer.

    CONTEXT:
    {context}

    QUESTION:
    {question}
    """

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text, results


# --------------------------------
# 7. Question Answering Interface
# --------------------------------

st.divider()
st.header("2. Ask Questions")

if "chunks" in st.session_state:

    question = st.text_input(
        "Enter your question",
        placeholder="What is the maximum grant amount per project?"
    )

    if st.button("Ask Question", type="primary"):

        if question.strip():

            try:
                with st.spinner("Searching PDF and generating answer..."):

                    answer, sources = rag_answer(question)

                st.subheader("Generated Answer")
                st.write(answer)

                st.subheader("Retrieved Source Pages")

                for page in sorted(set(
                    item["page"] for item in sources
                )):
                    st.write(f"PDF Page: {page}")

            except Exception as e:
                st.error(f"Unable to generate answer: {e}")

        else:
            st.warning("Please enter a question.")

else:
    st.info("Please upload and process a PDF first.")
