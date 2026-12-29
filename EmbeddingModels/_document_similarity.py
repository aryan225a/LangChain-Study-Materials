from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

embeddings = OpenAIEmbeddings(model = "text-embedding-3-large", dimension = 3072, api_key = OPENAI_API_KEY)


#documents
documents = [
    "The capital of India is New Delhi.", 
    "The capital of France is Paris.", 
    "The capital of Japan is Tokyo."
]
docs_embeddings_vectors = embeddings.embed_documents(documents)

#query
query = "What is the capital of India?"
query_embeddings_vector = embeddings.embed_query(query)

# Calculate cosine similarity between the query and each document
similarities = cosine_similarity([query_embeddings_vector], docs_embeddings_vectors)
print(similarities)

scores = similarities[0]

index, score = max(enumerate(scores), key=lambda x: x[1])
print(f"Most similar document: {documents[index]}, Similarity score: {score}")
