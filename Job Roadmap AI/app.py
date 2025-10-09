import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Job Roadmap AI", page_icon="🧠")
st.title("Job Roadmap AI")

gemini_model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

questions_model = HuggingFacePipeline.from_model_id(
    model_id="distilgpt2",
    task="text-generation",
    model_kwargs={"max_length": 200}  
)
api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")
job_desc_model = ChatOpenAI(
    model="llama-3.3-70b-versatile",
    api_key=api_key,
    base_url=base_url
)

parser = StrOutputParser()

job_desc = st.text_area("Enter the job description:", height=100)

if st.button("Analyze Job Roadmap") and job_desc.strip() != "":
    with st.spinner("Generating insights..."):

        job_desc_truncated = job_desc[:1024]

        roadmap_template = PromptTemplate(
            template="Write a clear, professional 'Roadmap' for this job description:{job_desc}",
            input_variables=["job_desc"]
        )

        skills_template = PromptTemplate(
            template="List the key skills and technologies mentioned in this job description:{job_desc}",
            input_variables=["job_desc"]
        )

        questions_template = PromptTemplate(
            template="Generate 3 interview questions based on this job description:{job_desc}",
            input_variables=["job_desc"]
        )

        merge_template = PromptTemplate(
            template=(
                "Combine and format the following into a single Career Insights Report:\n\n"
                "Roadmap:{roadmap}\n"
                "Skills:{skills}\n"
                "Interview Questions:\n{questions}\n"
                "Return a neatly formatted professional report."
            ),
            input_variables=["roadmap", "skills", "questions"]
        )

        parallel_chain = RunnableParallel({
            "roadmap": roadmap_template | job_desc_model | parser,
            "skills": skills_template | job_desc_model | parser,
            "questions": questions_template | questions_model | parser
        })

        merge_chain = merge_template | gemini_model | parser
        parallel_result = parallel_chain.invoke({"job_desc": job_desc_truncated})
        full_result = merge_chain.invoke({
            "roadmap": parallel_result["roadmap"],
            "skills": parallel_result["skills"],
            "questions": parallel_result["questions"]
        })

        st.subheader("Job Roadmap Report📄")
        st.text_area("Career Insights Report", value=full_result, height=600)


else:
    st.info("Enter a job description above and click 'Analyze Job Roadmap'.")
