import os
import io
import shutil
import fitz
import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

from PIL import Image
from tqdm import tqdm

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.config import (
    DATA_PATH,
    CHROMA_DB_PATH,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)


def get_embedding_model():
    """
    Load embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def clean_text(text: str) -> str:
    """
    Basic text cleaning.
    """

    text = text.replace("\n", " ")
    text = " ".join(text.split())

    return text


def perform_ocr(page):
    """
    Extract text using OCR.
    """

    pix = page.get_pixmap(dpi=300)

    image = Image.open(io.BytesIO(pix.tobytes("png")))

    text = pytesseract.image_to_string(image)

    return clean_text(text)


def extract_documents(pdf_path):

    documents = []

    pdf = fitz.open(pdf_path)

    filename = os.path.basename(pdf_path)

    print(f"\nProcessing : {filename}")

    for page_number in range(len(pdf)):

        page = pdf.load_page(page_number)

        text = page.get_text()

        
        if not text.strip():

            print(f"OCR -> Page {page_number + 1}")

            text = perform_ocr(page)

        text = clean_text(text)

        if not text:
            continue

        document = Document(
            page_content=text,
            metadata={
                "source": filename,
                "document_name": os.path.splitext(filename)[0],
                "page": page_number + 1,
                "file_path": pdf_path,
            },
        )

        documents.append(document)

    pdf.close()

    return documents

def load_all_documents():

    all_documents = []

    pdf_files = [
        file
        for file in os.listdir(DATA_PATH)
        if file.lower().endswith(".pdf")
    ]

    print(f"\nFound {len(pdf_files)} PDF(s)\n")

    for pdf in tqdm(pdf_files, desc="Reading PDFs"):

        pdf_path = os.path.join(DATA_PATH, pdf)

        docs = extract_documents(pdf_path)

        all_documents.extend(docs)

    return all_documents


def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):

        source = chunk.metadata["source"]

        page = chunk.metadata["page"]

        chunk.metadata["chunk_id"] = (
            f"{source}_page_{page}_chunk_{index}"
        )

    return chunks


def create_vector_database(chunks):

    if os.path.exists(CHROMA_DB_PATH):

        shutil.rmtree(CHROMA_DB_PATH)

    embedding_model = get_embedding_model()

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=CHROMA_DB_PATH,
    )

    print("\nVector Database Created Successfully")

    print(f"Indexed Chunks : {vector_db._collection.count()}")


def main():

    print("=" * 60)
    print("RAG PDF INGESTION")
    print("=" * 60)

    documents = load_all_documents()

    print(f"\nTotal Pages : {len(documents)}")

    chunks = chunk_documents(documents)

    print(f"Total Chunks : {len(chunks)}")

    create_vector_database(chunks)

    print("\nIngestion Completed Successfully")


if __name__ == "__main__":
    main()