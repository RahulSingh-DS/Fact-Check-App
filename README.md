# 🛡️ TruthLayer AI

AI-powered document fact-checking application that detects misinformation in PDF and DOCX files using live web verification.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Groq](https://img.shields.io/badge/Groq-LLM-black)
![Tavily](https://img.shields.io/badge/Tavily-Live_Search-green)

---

## 🚀 Overview

TruthLayer AI is an intelligent fact-checking application that extracts factual claims from uploaded documents and verifies them against live web sources.

It helps detect misinformation in:
- fake reports
- suspicious business documents
- manipulated research content
- misleading factual statements

The system automatically identifies and verifies claims such as:

✅ statistics  
✅ percentages  
✅ financial figures  
✅ dates  
✅ technical benchmarks  
✅ named factual assertions  

Each claim is classified as:

- 🟢 VERIFIED
- 🟠 INACCURATE
- 🔴 FALSE
- ⚪ UNVERIFIABLE

---

## ✨ Features

- Upload PDF documents
- Upload DOCX documents
- AI-powered claim extraction
- Live web fact verification
- Evidence-backed verdict classification
- Clean startup-style UI
- Fast claim analysis
- Misinformation detection

---

## 🛠 Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### AI / APIs
- Groq API (LLaMA 3.3 70B)
- Tavily Search API

### Document Processing
- PyMuPDF
- python-docx

---

## 📂 Project Structure

```bash
Fact-Check-App/
│── app.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env
│
└── services/
    │── pdf_parser.py
    │── claim_extractor.py
    │── verifier.py
    │── __init__.py
```

---

## ⚙️ Installation

Clone repository:

```bash
git clone https://github.com/RahulSingh-DS/Fact-Check-App.git
cd Fact-Check-App
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create environment variables:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Run locally:

```bash
streamlit run app.py
```

---

## 🔄 How It Works

1. Upload a PDF or DOCX document
2. Text is extracted from the document
3. AI identifies factual claims
4. Live web search retrieves evidence
5. Claims are compared against trusted sources
6. Verdicts are displayed instantly

---

## 🧪 Sample Use Cases

- Fake annual report detection
- News fact verification
- Corporate document validation
- Research report checking
- Fraudulent claim detection

---

## 📌 Example Claims

Example false claims the app can detect:

```text
Microsoft generated $900 trillion in revenue in 2025.
India's population crossed 5 billion in 2026.
Google acquired Apple in 2024.
Tesla was founded in 1888.
```

Expected verdict:
🔴 FALSE

---

## 🔮 Future Improvements

- Source citation links
- Multi-language support
- Exportable verification reports
- Confidence scores
- Batch document analysis
- Enterprise dashboard

---

## 👨‍💻 Author

**Rahul Singh**

GitHub: https://github.com/RahulSingh-DS