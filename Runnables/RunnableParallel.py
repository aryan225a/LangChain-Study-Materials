from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence

from dotenv import load_dotenv
load_dotenv()
import os

prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a Linkedin post about {topic}',
    input_variables=['topic']
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

#Gemini model direct initialization
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=GEMINI_API_KEY)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'linkedin': RunnableSequence(prompt2, model, parser)
})

result = parallel_chain.invoke({"topic": "AI in healthcare"})
print(result['tweet'])
print(result['linkedin'])


# RunnableParallel is a class that allows you to run multiple runnable chains in parallel.
# It takes a dictionary where the keys are the names of the outputs and the values are the runnable chains to execute.
# The output of the RunnableParallel will be a dictionary where the keys are the same as the input dictionary and the values are the outputs of the corresponding runnable chains.
