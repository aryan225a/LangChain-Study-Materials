
# Dynamic Web Page Extraction using Playwright

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document

from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=os.getenv("GEMINI_API_KEY"))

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

# Webpage URL
url = input("Enter webpage URL: ")

# Extract webpage content using Playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=True)

    page = browser.new_page()

    page.goto(
        url,
        wait_until="domcontentloaded",
        timeout=60000
    )

    page.wait_for_timeout(3000)

    # Get rendered HTML
    html = page.content()

    browser.close()

# Parse HTML
soup = BeautifulSoup(html, "html.parser")

# Remove unnecessary elements
for element in soup(["script", "style", "nav", "footer", "header"]):
    element.decompose()

# Extract clean text
webpage_content = soup.get_text(
    separator=" ",
    strip=True
)

if not webpage_content:
    raise ValueError("No content extracted from the webpage.")

# Convert into LangChain Document
doc = Document(
    page_content=webpage_content,
    metadata={"source": url}
)

print("\nExtracted content length:", len(doc.page_content))


chain = prompt | model | parser

question = input("\nEnter your question: ")

result = chain.invoke({
    "question": question,
    "text": doc.page_content
})

print("\nAnswer:\n", result)
