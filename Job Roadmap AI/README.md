# 🧠 Job Roadmap AI

**Job Roadmap AI** is an AI-powered web app built using **LangChain** and **Streamlit**.
It analyzes any **job description** and generates a complete **Career Insights Report** — including a **career roadmap**, **required skills**, and **interview questions** — by combining responses from **three different AI models**.

---

## 🚀 Features

✅ Generates a **Career Roadmap** for any job description
✅ Extracts **key skills & technologies**
✅ Creates **interview questions** for preparation
✅ Combines all responses into one neat report
✅ Uses **RunnableParallel** to run multiple models at once
✅ Simple and responsive **Streamlit UI**

---

## 🏗️ Tech Stack

| Component          | Description                                                               |
| ------------------ | ------------------------------------------------------------------------- |
| **Frontend**       | Streamlit                                                                 |
| **AI Framework**   | LangChain                                                                 |
| **Models Used**    | Gemini (Google), Hugging Face DistilGPT2, Llama 3.3 (via Together/OpenAI) |
| **Language**       | Python 3.10+                                                              |
| **Env Management** | dotenv                                                                    |

---

## 📁 Folder Structure

```
Job-Roadmap-AI/
│
├── app.py               # Main Streamlit application
├── requirements.txt     # Required Python libraries
├── .env                 # API keys and configuration
└── README.md            # Project documentation
```

---

## 🧩 Architecture Overview

Below is the conceptual workflow of the app:

```
User Input (Job Description)
          │
          ▼
 ┌───────────────────────────┐
 │  RunnableParallel Chain   │
 │  ───────────────────────  │
 │  • Llama Model → Roadmap  │
 │  • Llama Model → Skills   │
 │  • HuggingFace → Questions│
 └───────────────────────────┘
          │
          ▼
     Gemini Model
 (Combines and formats all outputs)
          │
          ▼
   Streamlit UI → Final Report
```

---

## 🧠 App Preview

Here’s what your app looks like in action 👇

![App Preview]("D:\OneDrive\Documents\Pictures\Screenshots 1\Screenshot 2025-10-09 111940.png")

* 📝 User pastes a **job description**
* ⚙️ App generates roadmap, skills, and questions in seconds
* 📄 Output displayed as a **Career Insights Report**

---

## ⚙️ Installation Guide

1. **Clone this repository**

   ```bash
   git clone https://github.com/yourusername/job-roadmap-ai.git
   cd job-roadmap-ai
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate   # for Windows
   source venv/bin/activate   # for macOS/Linux
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file** and add your keys:

   ```
   OPENAI_API_KEY=your_openai_key
   OPENAI_BASE_URL=https://api.together.xyz/v1
   GOOGLE_API_KEY=your_gemini_key
   ```

5. **Run the app**

   ```bash
   streamlit run app.py
   ```

---

## 🧬 RunnableParallel Usage

LangChain’s `RunnableParallel` lets multiple AI models run at the same time — boosting performance and efficiency.

```python
parallel_chain = RunnableParallel({
    "roadmap": roadmap_template | job_desc_model | parser,
    "skills": skills_template | job_desc_model | parser,
    "questions": questions_template | questions_model | parser
})
```

Each model works independently and their outputs are merged using Gemini for a clean final report.

---

## 🧩 Example Input & Output

**Input (Job Description):**

```
We are looking for a Frontend Developer experienced in React, JavaScript, and UI/UX design.
```

**Output (Summarized):**

* **Roadmap:** Learn HTML → CSS → JavaScript → React → UI/UX Design
* **Skills:** HTML, CSS, React, Figma, UI/UX, Git
* **Interview Questions:**

  1. What is Virtual DOM in React?
  2. How do you optimize React performance?
  3. What are React Hooks?

---

Would you like me to **generate a realistic preview image (app_preview.png)** for your `README` that looks like a running Streamlit app UI?
I can make it match your theme and layout.
