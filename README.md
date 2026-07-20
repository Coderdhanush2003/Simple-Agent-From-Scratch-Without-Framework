```markdown
# Simple Agent From Scratch Without Framework

An implementation of a **ReAct (Reasoning + Acting) AI Agent** in Python. This project demonstrates how AI agents perform step-by-step reasoning, dynamic tool selection, observation processing, and semantic RAG retrieval without relying on heavy frameworks like LangChain or LlamaIndex.

---

## ✨ Features

- **ReAct Loop Built from Scratch:** Native implementation of Thought-Action-Observation reasoning cycles.
- **Dynamic Tool Calling:** Safely routes tasks to dedicated tools (Calculator, Word Counter, Text Reverser, and RAG Search).
- **Custom Vector RAG Pipeline:** Uses `pgvector` with PostgreSQL and Google Gemini Embeddings (`gemini-embedding-001`) for semantic document retrieval.
- **Groq Llama 3.3 Integration:** Ultra-fast reasoning powered by `llama-3.3-70b-versatile`.
- **Strict Formatting & Grounding Rules:** Enforced system prompt prevents hallucination and parametric memory leaks.

---

## 🏗️ Architecture & Flow

```text
[User Query] ➡️ [ReAct Loop] ➡️ [LLM Decision (Thought/Action)]
                     ⬆️                         ⬇️
              [Observation] ⬅️ ⬅️ ⬅️ ⬅️ ⬅️ [Tool Execution]
                                           ├── Calculator
                                           ├── Word Count
                                           ├── Reverse Text
                                           └── RAG Search (pgvector + Gemini)

```

---

## 📂 Project Structure

```text
.
├── agent.py        # Core agent logic and ReAct response parsing
├── config.py       # Configuration and environment variables
├── database.py     # Database engine setup and pgvector extension initialization
├── llm.py          # Groq API client integration
├── model.py        # SQLAlchemy models for content and vector embeddings
├── prompts.py      # System prompts and ReAct formatting constraints
├── tools.py        # Tools definitions (Calculator, Word Count, Reverser, RAG)
└── main.py         # Entry point to execute agent tasks

```

---

## 🚀 Getting Started

### Prerequisites

* Python 3.10+
* PostgreSQL database with the `pgvector` extension enabled
* API Keys:
* **Groq API Key** (for Llama 3.3 LLM)
* **Google Gemini API Key** (for embeddings and RAG generation)



### Installation

1. **Clone the repository:**
```bash
git clone [https://github.com/Coderdhanush2003/Simple-Agent-From-Scratch-Without-Framework.git](https://github.com/Coderdhanush2003/Simple-Agent-From-Scratch-Without-Framework.git)
cd Simple-Agent-From-Scratch-Without-Framework

```


2. **Install required dependencies:**
```bash
pip install groq google-genai sqlalchemy sqlalchemy-utils pgvector python-dotenv

```


3. **Configure Environment Variables:**
Create a `.env` file in the root directory:
```env
GROQ_API_KEY="your_groq_api_key"
GEMINI_API_KEY="your_gemini_api_key"
DB_URL="postgresql://user:password@localhost:5432/your_db_name"

```


4. **Initialize Database:**
Run `database.py` once to set up tables and enable the `pgvector` extension:
```bash
python database.py

```



---

## 💻 Usage

Run the agent via `main.py`:

```bash
python main.py

```

---

## 📊 Example Execution Output

Below is an actual execution trace showing how the agent breaks down a multi-part user request into step-by-step tool actions:

```text
========== STEP 1 ==========

AI Agent Response:
Thought: First, we need to calculate 100*100.
Action: calculator
Action Input: 100*100


Tool Selected: calculator
Tool Input: 100*100
Observation: 10000

========== STEP 2 ==========

AI Agent Response:
Thought: Now that we have the result of 100*100, we need to count the number of words in the text "i love you".
Action: word_count
Action Input: i love you


Tool Selected: word_count
Tool Input: i love you
Observation: 3

========== STEP 3 ==========

AI Agent Response:
Thought: We have the word count for "i love you" and the result of 100*100. However, we still need to find out the companytiming. 
Action: rag_agent
Action Input: company timing


Tool Selected: rag_agent
Tool Input: company timing
Converting user context into embeddings...
Fetching the semantic relationship...
sending to Gemini...
Observation: The business hours for ABC Technologies Pvt. Ltd. are 9:00 AM to 6:00 PM, Monday to Friday.

========== STEP 4 ==========

AI Agent Response:
Thought: Now we have all the required information.
Final Answer:
* 100*100: 10000
* Number of words in "i love you": 3
* Company timing: 9:00 AM to 6:00 PM, Monday to Friday

========== FINAL OUTPUT ==========
* 100*100: 10000
* Number of words in "i love you": 3
* Company timing: 9:00 AM to 6:00 PM, Monday to Friday

```
