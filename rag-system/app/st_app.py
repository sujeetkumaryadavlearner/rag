import streamlit as st
import requests

st.title("RAG System Demo")

st.header("Upload a Document")
uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])  # Extend as needed

if uploaded_file:
    files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
    response = requests.post("http://localhost:8000/api/upload_pdf", files=files)
    if response.ok:
        st.success("File uploaded successfully!")
    else:
        st.error("Failed to upload file.")

st.header("Ask a Question")
question = st.text_input("Enter your question:")

if st.button("Ask") and question:
    payload = {"query": question}
    response = requests.post("http://localhost:8000/search", json=payload)
    if response.ok:
        data = response.json()
        answer = data.get("answer")
        results = data.get("results", [])
        if answer:
            st.subheader("Answer:")
            st.write(answer)
        st.subheader("Results:")
        for idx, result in enumerate(results, 1):
            st.write(f"{idx}. {result['text']} (Score: {result['score']})")
    else:
        st.error("Failed to get answer.")
