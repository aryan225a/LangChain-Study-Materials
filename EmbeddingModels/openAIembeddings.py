from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

embeddings = OpenAIEmbeddings(model = "text-embedding-3-large", dimension = 3072, api_key = OPENAI_API_KEY)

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

