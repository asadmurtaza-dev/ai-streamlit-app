🧠 Job Roadmap AI

Job Roadmap AI is an intelligent web app built with **Streamlit** and **LangChain(Parallel CHain)**that analyzes any job description and generates:
- A Career Roadmap
- A list of Key Skills & Technologies
- Interview Questions for preparation

It integrates multiple AI models (Gemini, HuggingFace, and OpenAI-compatible LLaMA) to deliver comprehensive career insights.

🚀 Features

✅ Analyze any job description  
✅ Generate a professional career roadmap  
✅ Extract key skills and tools required  
✅ Create smart interview questions  
✅ Interactive and simple Streamlit UI  

 🧩 Tech Stack

- **Frontend/UI:** Streamlit  
- **LLM Framework:** LangChain  
- **Models Used:**
  - Google Gemini 2.0 Flash (via `langchain_google_genai`)
  - HuggingFace `distilgpt2` (for interview questions)
  - LLaMA 3.3 70B (via `langchain_openai`)
Environment Management:python-dotenv

## 📂 Project Structure

Job-Roadmap-AI/
│
├── app.py # Main Streamlit app file
├── requirements.txt # Python dependencies
├── .env # API keys and environment variables
└── README.md # Project documentation


## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/job-roadmap-ai.git
cd job-roadmap-ai
2️⃣ Create and activate a virtual environment
bash
Copy code
python -m venv venv
venv\Scripts\activate   # for Windows
# source venv/bin/activate   # for macOS/Linux
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Add your environment variables
Create a .env file in the root folder and add:

ini
Copy code
OPENAI_API_KEY=your_openai_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
(You can use Groq’s free LLaMA 3.3 model for this setup.)

▶️ Run the App
bash
Copy code
streamlit run app.py
Then open the provided URL in your browser.
