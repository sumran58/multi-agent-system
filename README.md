# 🔍 AI Research Report Generator

An intelligent research pipeline that automatically searches the web, gathers information, writes detailed reports, and provides critical feedback—all through a sleek Streamlit UI.

## 🎯 Features

- **Search Agent**: Finds recent, reliable information using Tavily Search
- **Reader Agent**: Scrapes relevant URLs for deeper content analysis
- **Writer Agent**: Generates structured, professional research reports
- **Critic Agent**: Reviews reports and provides constructive feedback
- **Streamlit UI**: Clean interface to run the entire pipeline
- **Report Download**: Save generated reports as text files

## 📋 Prerequisites

- Python 3.8+
- API Keys:
  - **Groq API Key** (for LLM)
  - **Tavily API Key** (for web search)

## 🚀 Setup

### 1. Clone/Download the project
```bash
cd your-project-directory
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
pip install streamlit  # Add if not in requirements
```

### 3. Configure API Keys
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### 4. Run the Streamlit App
```bash
streamlit run streamlit_app.py
```

The app will open at `http://localhost:8501`

## 📁 Project Structure

```
.
├── streamlit_app.py      # Streamlit UI
├── pipeline.py           # Main research pipeline orchestrator
├── agents.py             # LangChain agent & chain definitions
├── tools.py              # Web search & URL scraping tools
├── requirements.txt      # Python dependencies
├── .env                  # API keys (create this)
└── README.md            # This file
```

## 🔧 How It Works

1. **User Input**: Enter a research topic in the UI
2. **Search Phase**: Search agent finds 5 relevant sources
3. **Scraping Phase**: Reader agent extracts content from the best source
4. **Writing Phase**: Writer agent creates a structured report
5. **Review Phase**: Critic agent evaluates the report and provides feedback

## 📊 Example Output

- Introduction section
- 3+ key findings with explanations
- Conclusion
- Source URLs
- Critic feedback with score (0-10)

## 🛠️ Customization

**Modify LLM Model** (in `agents.py`):
```python
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
```

**Adjust Search Results** (in `tools.py`):
```python
results = tavily.search(query=query, max_results=5)  # Change 5 to desired number
```

**Change Report Structure** (in `agents.py`):
Edit the `writer_prompt` ChatPromptTemplate

## 📝 Notes

- The pipeline takes 1-3 minutes depending on content size
- Reports are limited to 3000 characters of scraped content
- Ensure `.env` file is in the root directory
- Don't commit `.env` with real API keys to version control

## 🐛 Troubleshooting

**"API Key not found"**: Check `.env` file is in root and properly formatted

**"No results found"**: Ensure Tavily API key is valid and has credits

**"Timeout error"**: Network issue—increase timeout in `tools.py` or try again

## 📦 Dependencies (Key)

- `langchain` - Agent orchestration
- `langchain-groq` - Groq LLM integration
- `tavily-python` - Web search
- `beautifulsoup4` - Web scraping
- `streamlit` - UI framework

## 📄 License

MIT

---

**Ready to generate reports?** Run `streamlit run streamlit_app.py` and start researching! 🚀
