from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt
import os
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

#OpenAI model direct initialization
model = ChatOpenAI(model="gpt-4o", temperature=0.5, max_tokens=1024, api_key=OPENAI_API_KEY)

st.header('Research Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = load_prompt('template.json')

if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)

# To run this code, you need to have a Streamlit environment set up. 
# You can run the script using the command `streamlit run <script_name>.py`. 
# This will start a local web server and open the application in your default web browser. 
# You can then select a research paper, explanation style, and explanation length from the dropdown menus and click the "Summarize" button to generate a summary of the selected research paper based on your preferences.