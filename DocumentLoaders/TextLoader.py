from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders.text import TextLoader

import os
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=os.getenv("GEMINI_API_KEY"))

loader = TextLoader(r"DocumentLoaders\cricket.txt", encoding="utf-8")

docs = loader.load()

# print(docs[0])

prompt = PromptTemplate(
    template = "Write a summary for the following poem - \n {poem}.",
    input_variables=["poem"]
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'poem' : docs[0].page_content})

print(result)