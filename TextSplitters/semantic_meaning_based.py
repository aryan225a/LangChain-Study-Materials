from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

# 1. Initialize your embedding model
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# 2. Initialize SemanticChunker
splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=90,  # Lowering from 95 creates more, smaller chunks
    min_chunk_size=100               # Prevents tiny, fragmented chunks
)

sample_text = """
Photosynthesis is the process used by plants to convert light energy into chemical energy. 
Chlorophyll absorbs sunlight primarily in the blue and red wavelengths.
On the other hand, classical mechanics describes the motion of macroscopic objects.
Newton's laws of motion form the foundation for classical mechanics.
"""

# 3. Create LangChain Document objects (or use .split_text() for strings)
docs = splitter.create_documents([sample_text])

for i, doc in enumerate(docs):
    print(f"--- Chunk {i+1} ---")
    print(doc.page_content.strip())
