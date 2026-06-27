from app.retriever import Retriever
from app.llm import LLM


class RAG:

    def __init__(self):
        self.retriever = Retriever()
        self.llm = LLM()

    def ask(self, question: str):

        retrieved_docs = self.retriever.retrieve(question)

        context_parts = []
        sources = []

        for doc, score in retrieved_docs:

            source = doc.metadata["source"]
            page = doc.metadata["page"]

            context_parts.append(
                f"""
Source: {source}
Page: {page}

Content:
{doc.page_content}
"""
            )

            sources.append({
                "document": source,
                "page": page,
                "score": round(score, 4)
            })

        context = "\n\n".join(context_parts)

        prompt = f"""
You are an intelligent RAG assistant.

Use ONLY the information present in the context.

Rules:

1. Do NOT make up answers.
2. If information is missing, reply:
   "I couldn't find that information in the uploaded documents."
3. Be concise.
4. If possible, mention the source document and page.

=========================
CONTEXT
=========================

{context}

=========================
QUESTION
=========================

{question}

=========================
ANSWER
=========================
"""

        answer = self.llm.generate(prompt)

        return {
            "question": question,
            "answer": answer,
            "sources": sources,
            "retrieved_chunks": len(retrieved_docs),
        }