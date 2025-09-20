from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.6
)

st.title("Personal Finance Planner💰")

income = st.number_input("Enter your Monthly Income", min_value=0)
expenses = st.number_input("Enter your Monthly Expenses", min_value=0)
goal = st.text_input("Enter your Financial Goal (e.g., buy a car, save for travel, buy own home)")
age = st.number_input("Enter your Age", min_value=10)
lifestyle = st.selectbox("Select your Lifestyle Preference", ["Basic", "Balanced", "Luxury"])

prompt = f"""
You are a financial advisor. Based on the details below, create a simple personal finance plan.

USER DETAILS:
- Monthly Income: {income}
- Monthly Expenses: {expenses}
- Financial Goal: {goal}
- Age: {age}
- Lifestyle Preference: {lifestyle}

OUTPUT REQUIREMENTS:
1. Budget Breakdown (needs, wants, savings)
2. Savings Advice
3. Suggestions to reach the financial goal
4. Simple Tips for better money management

IMPORTANT RULES:
- Do NOT provide any legal, tax, or medical advice.
- Keep advice practical, simple, and beginner-friendly.
- Ensure expenses + savings do not exceed income.
- If income < expenses, mention it clearly and give advice accordingly.
"""

# Generate
if st.button("Generate Plan"):
    with st.spinner("Generating Plan.."):
        result = model.invoke(prompt)
        st.subheader("Your Finance Plan")
        st.write(result.content)
