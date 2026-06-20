import os
import chromadb
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
api_key=os.getenv("GEMINI_API_KEY")
)

client = chromadb.PersistentClient(path="db")

collection = client.get_collection(
name="document_knowledge_base"
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

while True:

    question = input("\nAsk Question: ")

    if question.lower() == "exit":
        break

    results = collection.query(
    query_texts=[question],
    n_results=1
)

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    context = ""

    for doc, meta in zip(docs, metas):

        context += f"""
Source: {meta['source']}
Page: {meta['page']}

{doc}
"""

    prompt = f"""
Context:
{context}

Question:
{question}

Answer:
"""

    response = model.generate_content(prompt)

    print(response.text)