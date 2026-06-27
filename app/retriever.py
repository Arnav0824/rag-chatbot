from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.config import  (
    CHROMA_DB_PATH,
    EMBEDDING_MODEL,
    TOP_K,
)


class Retriever:

    def __init__(self):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

        self.vector_db = Chroma(
            persist_directory=CHROMA_DB_PATH,
            embedding_function=self.embedding_model,
        )

    def retrieve(self, question):

        results = self.vector_db.similarity_search_with_score(
            query=question,
            k=TOP_K,
        )

        return results