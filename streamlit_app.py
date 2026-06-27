import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Chatbot")
st.markdown("Ask questions from your uploaded PDF documents.")

question = st.text_input(
    "Enter your question",
    placeholder="Example: What is Machine Learning?"
)

if st.button("Ask"):

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    with st.spinner("Searching documents..."):

        try:

            response = requests.post(
                API_URL,
                json={
                    "question": question
                }
            )

            if response.status_code == 200:

                result = response.json()

                st.success("Answer")

                st.write(result["answer"])

                st.divider()

                st.subheader("Sources")

                for source in result["sources"]:

                    st.write(
                        f"📄 {source['document']} | Page {source['page']}"
                    )

                st.divider()

                st.info(
                    f"Retrieved Chunks : {result['retrieved_chunks']}"
                )

                st.info(
                    f"Response Time : {result['response_time']}"
                )

            else:

                st.error(response.text)

        except Exception as e:

            st.error(str(e))