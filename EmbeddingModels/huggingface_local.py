from langchain_openai import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

HUGGINGFACEHUB_API_KEY = os.getenv("HUGGINGFACEHUB_API_KEY")

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

#query
query = "What is the capital of India?"
query_embeddings_vector = embeddings.embed_query(query)

#documents
documents = [
    "The capital of India is New Delhi.", 
    "The capital of France is Paris.", 
    "The capital of Japan is Tokyo."
]

docs_embeddings_vectors = embeddings.embed_documents(documents)