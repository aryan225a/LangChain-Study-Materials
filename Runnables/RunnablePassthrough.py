from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough

import os
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=os.getenv("GEMINI_API_KEY"))

prompt1 = PromptTemplate(
    template = "Write a joke about {topic}.",
    input_variables=["topic"]
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

chain1 = RunnableSequence(prompt1, model, parser)

chain2 = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

result = chain1 | chain2

result = result.invoke({"topic": "robots"})
print(result)
# print(result['joke'])
# print(result['explanation'])


# RunnablePassthrough is a class that allows you to create a runnable that simply passes the input through to the output without any modification.
# It can be useful in cases where you want to include a runnable in a chain but don't want to modify the input in any way.