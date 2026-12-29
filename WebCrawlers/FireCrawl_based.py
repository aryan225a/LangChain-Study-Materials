# Dynamic Web Page Extraction using Firecrawl

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_firecrawl import FirecrawlLoader

from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")

if not FIRECRAWL_API_KEY:
    raise ValueError("FIRECRAWL_API_KEY not found in .env")


model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=GEMINI_API_KEY)

prompt = PromptTemplate(
    template="""
    Answer the following question:
    {question}

    Use the following webpage content:
    {text}
    """,
    input_variables=["question", "text"]
)

parser = StrOutputParser()

url = input("Enter webpage URL: ")

loader = FirecrawlLoader(
    url=url,
    mode="scrape",
    api_key=FIRECRAWL_API_KEY
)

docs = loader.load()

if not docs:
    raise ValueError("No content extracted from webpage.")

webpage_content = docs[0].page_content

print("Extracted content length:", len(webpage_content))

chain = prompt | model | parser

question = input("Enter your question: ")

result = chain.invoke({
    "question": question,
    "text": webpage_content
})

print("\nAnswer:\n", result)