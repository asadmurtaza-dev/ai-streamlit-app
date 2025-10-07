import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_together import ChatTogether
from langchain_community.chat_models import ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Job Roadmap AI", page_icon="🧠")
st.title("Job Roadmap AI")

gemini_model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
together_model = ChatTogether(model="meta-llama/Meta-Llama-3-70B-Instruct")
merge_model = ChatHuggingFace(model="facebook/bart-large-mnli") 

parser = StrOutputParser()

job_desc = st.text_area("Enter the job description:", height=200)

if st.button("Analyze Job Roadmap") and job_desc.strip() != "":
    with st.spinner("Generating insights..."):
        
        roadmap_template = PromptTemplate(
            template="Write a clear, professional 'Roadmap' for this job description:\n\n{job_desc}",
            input_variables=["job_desc"]
        )

        skills_template = PromptTemplate(
            template="List the key skills and technologies mentioned in this job description:\n\n{job_desc}",
            input_variables=["job_desc"]
        )
        
        questions_template = PromptTemplate(
            template="Generate 10 interview questions based on this job description:\n\n{job_desc}",
            input_variables=["job_desc"]
        )

        merge_template = PromptTemplate(
            template=(
                "Combine and format the following into a single Career Insights Report:\n\n"
                "Roadmap:\n{roadmap}\n\n"
                "Skills:\n{skills}\n\n"
                "Interview Questions:\n{questions}\n\n"
                "Return a neatly formatted professional report."
            ),
            input_variables=["roadmap", "skills", "questions"]
        )
        
        parallel_chain = RunnableParallel({
            "roadmap": roadmap_template | gemini_model | parser,
            "skills": skills_template | gemini_model | parser,
            "questions": questions_template | together_model | parser
        })
        
        merge_chain = merge_template | merge_model | parser
        
        full_chain = parallel_chain | merge_chain
        
        result = full_chain.invoke({"job_desc": job_desc})
        
        #Result
        st.subheader("Job Roadmap Report📄")
        st.code(result, language='text')
else:
    st.info("Enter a job description above and click 'Analyze Job Description'.")

