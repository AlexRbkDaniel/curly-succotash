# PDF Summarizer CLI

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-v0.3%2B-brightgreen)](https://python.langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-orange)](https://platform.openai.com/)

A simple command-line tool for PDF summarization using LangChain and OpenAI's GPT-3.5-turbo. Extract key insights from any PDF document in seconds with AI-powered bullet-point summaries.

## Features
✅ CLI-oriented workflow for quick PDF analysis  
✅ Automatic text extraction from multi-page PDFs  
✅ AI-powered summarization with GPT-3.5-turbo  
✅ Concise 3-5 bullet point outputs  
✅ Secure API key management with environment variables  

## Project Structure
```text
curly-succotash/
├── .env.local            # Your API key (not committed)
├── .gitignore            # Git ignore rules
├── LICENSE               # MIT License
├── README.md             # This file
├── pdf/                  # Place your PDFs here
│   └── <your-pdf-files>.pdf
├── requirements.txt      # Python dependencies
├── test_setup.py         # Setup verification script
└── .venv/                # Virtual environment (not committed)
```

---

## 🚀 Quick Start

### 1. Initial Setup (One-time)

**Clone and navigate to the project:**
```zsh
cd /Users/alexandrudanila/Personal-Workspace/py-workspace/curly-succotash
```

**Create and activate virtual environment:**
```zsh
python3 -m venv .venv
source .venv/bin/activate
```

**Install dependencies:**
```zsh
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 2. Configure OpenAI API Key

**Get your API key:**
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign in or create an account
3. Click **"Create new secret key"**
4. Copy the key (starts with `sk-proj-` or `sk-`)

**Create `.env.local` file:**
```zsh
echo 'OPENAI_API_KEY=your-actual-key-here' > .env.local
```

Or manually create `.env.local` in the project root:
```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**⚠️ Important:** Never commit your API key! The `.env.local` file is already in `.gitignore`.

### 3. Verify Setup (Optional)
```zsh
python test_setup.py
```

---

## 📖 How to Use

### Basic Usage

**Activate the virtual environment (if not already active):**
```zsh
source .venv/bin/activate
```

**Summarize a PDF:**
```zsh
python pdf_summarizer.py <path-to-pdf>
```

### Examples

**Summarize a PDF in the `pdf/` folder:**
```zsh
python pdf_summarizer.py "pdf/Strategic Roadmap.pdf"
```

**Summarize a PDF from your Downloads:**
```zsh
python pdf_summarizer.py ~/Downloads/report.pdf
```

**Summarize a PDF with spaces in the filename:**
```zsh
python pdf_summarizer.py "~/Documents/My Research Paper.pdf"
```

**Summarize using absolute path:**
```zsh
python pdf_summarizer.py /Users/alexandrudanila/Documents/analysis.pdf
```

### Output Example

```
- Transitioning from SAP Commerce Developer to AI Specialist by 2026 with focus on AI, Python, and SAP BTP
- Three phases in the strategic career roadmap: Foundation, Applied AI Engineering, and SAP Integration
- Specific actions and resources recommended for each phase, including learning Python, AI concepts, building projects
- Glossary of key AI nomenclature terms such as LLM, RAG, Tokens, Embeddings, Inference, Hallucination, Temperature
```

---

## 🔧 Troubleshooting

### Error: "No such file or directory"
- Verify the PDF path is correct
- Use quotes around paths with spaces
- Check that the file exists: `ls "pdf/Strategic Roadmap.pdf"`

### Error: "Invalid API key"
- Ensure `.env.local` exists in the project root
- Verify the key format: should start with `sk-proj-` or `sk-`
- No extra spaces or quotes around the key
- Check your key is active at [OpenAI Platform](https://platform.openai.com/api-keys)

### Error: "billing_not_active"
- Add payment method to your OpenAI account
- Verify your account has credits at [OpenAI Billing](https://platform.openai.com/account/billing)

### No text extracted
- The PDF might contain only scanned images (requires OCR)
- Try a different PDF to verify the script works
- Check if the PDF is password-protected

### Deprecation warnings
- These are normal and don't affect functionality
- LangChain is notifying about future API changes

---

## 💰 Cost Information

The script uses OpenAI's **GPT-3.5-turbo** model:
- **Input:** ~$0.0005 per 1K tokens
- **Output:** ~$0.0015 per 1K tokens
- **Average cost per PDF page:** < $0.01

A typical 10-page document costs less than $0.10 to summarize.

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.9+ | Core language |
| langchain | 0.3+ | AI framework |
| langchain-openai | 0.3+ | OpenAI integration |
| pypdf | 6.8+ | PDF text extraction |
| python-dotenv | 1.2+ | Environment variable management |
| openai | 2.26+ | OpenAI API client |

---

## 📝 Additional Commands

**Verify virtual environment:**
```zsh
which python
python -m pip -V
python -m pip list
```

**Deactivate virtual environment:**
```zsh
deactivate
```

**Re-activate virtual environment:**
```zsh
source .venv/bin/activate
```

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

---

## 🎯 What's Next?

This is a complete mini-project for PDF summarization! Possible enhancements:
- Add support for multiple PDFs at once
- Save summaries to text files
- Add different summary styles (technical, executive, detailed)
- Support for other LLM models (GPT-4, Claude, etc.)
- Add OCR for scanned PDFs

---

**Made with ❤️ using LangChain and OpenAI**





