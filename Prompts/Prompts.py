from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate 
load_dotenv()
model = ChatOpenAI(model="gpt-3.5-turbo")

st.header("Reasearch tool")

paper = st.selectbox(
    "Select Research Paper Name",
    ["Paper A: AI in Healthcare", "Paper B: Quantum Computing", "Paper C: Climate Change Models"]
)

# Dropdown 2: Explanation type
explanation_type = st.selectbox(
    "Select Explanation Type",
    ["Simple Overview", "Technical Details", "Use Cases", "Critical Analysis"]
)

# Dropdown 3: Explanation length
explanation_length = st.selectbox(
    "Select Explanation Length",
    ["Short (50 words)", "Medium (150 words)", "Long (300+ words)"]
)


# Button to generate
if st.button("Generate Explanation"):
    # Prepare the prompt
    prompt = (
        f"You are an expert researcher.\n"
        f"Explain the research paper '{paper}' in the style of '{explanation_type}' "
        f"with a length of '{explanation_length}'.\n"
    )
    template  = PromptTemplate(
        template="""
        Please summarize the research paper titled "{paper_input}" with the following specifications:

Explanation Style: {style_input}  
Explanation Length: {length_input}  

1. Mathematical Details:  
   - Include relevant mathematical equations if present in the paper.  
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.  

2. Analogies:  
   - Use relatable analogies to simplify complex ideas.  

If certain information is not available in the paper, respond with: "Insufficient information in the provided research paper."
    """,
    input_variables= ['paper','planation_type','explanation_length']
    )

    # Call LLM
    result = model.invoke(prompt)

    # Display result
    st.subheader("Generated Explanation:")
    st.write(result.content)
