import os
import chromadb
from pathlib import Path
from dotenv import load_dotenv

from pypdf import PdfReader
from docx import Document

# Load .env

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

DATA_DIR = "data"

# -------------------------

# Read PDF

# -------------------------

def read_pdf(file_path):
    pages = []


    reader = PdfReader(file_path)

    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            pages.append(
            {
                "text": text.strip(),
                "metadata": {
                    "source": os.path.basename(file_path),
                    "page": page_num,
                },
            }
        )

    return pages


# -------------------------

# Read DOCX

# -------------------------

def read_docx(file_path):
    doc = Document(file_path)


    text = "\n".join(
    para.text
    for para in doc.paragraphs
    if para.text.strip()
)

    return [
    {
        "text": text,
        "metadata": {
            "source": os.path.basename(file_path),
            "page": 1,
        },
    }
]


# -------------------------

# Load Documents

# -------------------------

def load_documents():
    all_pages = []


    for file in Path(DATA_DIR).glob("*"):

        if file.suffix.lower() == ".pdf":
            all_pages.extend(read_pdf(str(file)))

        elif file.suffix.lower() == ".docx":
            all_pages.extend(read_docx(str(file)))

    return all_pages


# -------------------------

# Chunk Documents

# -------------------------

def chunk_documents(
pages,
chunk_size=1000,
chunk_overlap=200,
):
    chunks = []


    for page in pages:

        text = page["text"]
        metadata = page["metadata"]

        start = 0

        while start < len(text):

            end = min(
            start + chunk_size,
            len(text)
        )

            chunk_text = text[start:end]

            chunks.append(
            {
                "text": chunk_text,
                "metadata": metadata,
            }
        )

            start += (
            chunk_size - chunk_overlap
        )

    return chunks

#-------------------
def save_to_chromadb(chunks):


    client = chromadb.PersistentClient(
    path="db"
)

    collection = client.get_or_create_collection(
    name="document_knowledge_base"
)

    ids = [
    f"chunk_{i}"
    for i in range(len(chunks))
]

    documents = [
    chunk["text"]
    for chunk in chunks
]

    metadatas = [
    chunk["metadata"]
    for chunk in chunks
]

    batch_size = 5000

    for i in range(0, len(ids), batch_size):

        collection.add(
        ids=ids[i:i + batch_size],
        documents=documents[i:i + batch_size],
        metadatas=metadatas[i:i + batch_size]
    )

    print(f"Stored {len(chunks)} chunks")




# -------------------------

# Main

# -------------------------

if __name__ == "__main__":


    print("Loading documents...")

    pages = load_documents()

    print(
    f"Loaded {len(pages)} pages"
)

    print("Creating chunks...")

    chunks = chunk_documents(pages)

    print(
    f"Created {len(chunks)} chunks"
)

    print("Saving to ChromaDB...") 
    save_to_chromadb(chunks)
    print("Done")

