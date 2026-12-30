from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

# detailed way
template = PromptTemplate.from_template('Greet this person in 5 languages. The name of the person is {name}')

# fill the values of the placeholders
prompt = template.format_prompt(name='John')

result = model.invoke(prompt)

print(result.content)

# PromptTemplate is a class that allows you to create prompts with placeholders that can be filled in with specific values.
