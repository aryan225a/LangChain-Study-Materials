from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

template1 = ChatPromptTemplate.from_template([
    ('system', 'You are a helpful {domain} assistant.'),
    ('human', 'Explain {topic} in simple terms.')
])

prompt1 = template1.format_prompt(domain='science', topic='quantum mechanics')


template2 = ChatPromptTemplate.from_messages([
    SystemMessage(content='You are a helpful {domain} assistant.'),
    HumanMessage(content='Explain {topic} in simple terms.')
])

prompt2 = template2.format_prompt(domain='science', topic='quantum mechanics')

# ChatPromptTemplate is a class that allows you to create chat prompts with a specific structure.
# Used in conversational AI applications, it helps define the roles of participants (system, human, AI) and the content of their messages.