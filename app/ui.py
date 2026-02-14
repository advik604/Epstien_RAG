import streamlit as st
import requests

st.set_page_config(page_title="Epstein RAG Search", layout="wide")
st.title("📄 Epstein RAG Search with Groq API")

st.write(
    "Type your question below, and the system will retrieve relevant text from the PDFs "
    "and generate an answer using Groq."
)

query = st.text_input("Enter your question:")

if st.button("Search") and query:
    with st.spinner("Fetching answer..."):
        try:
            # Hit your FastAPI backend
            response = requests.post(
                "http://127.0.0.1:8000/query",
                json={"question": query},
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                
                st.subheader("Answer:")
                st.write(result.get("answer", "No answer returned."))
                
                st.subheader("Sources:")
                sources = result.get("sources", [])
                if sources:
                    for src in sources:
                        st.write(f"- {src}")
                else:
                    st.write("No sources found.")
            else:
                st.error(f"Error {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"Error: {e}")
