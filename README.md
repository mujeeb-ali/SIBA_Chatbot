# SIBA AI - Sukkur IBA University Chatbot

Modern AI-powered conversational chatbot with Google Gemini integration for Sukkur IBA University.

## Key Features
- 🤖 **Hybrid Intelligence**: FAQ database (457 Q&A) + Google Gemini 2.5 Flash LLM
- 💬 **Conversational AI**: Natural responses like ChatGPT/Gemini
- 🌐 **Bilingual Support**: English + Urdu/Roman Urdu
- 🎯 **Smart Detection**: Automatically routes university vs general questions
- 📚 **Document-Aware**: Semantic search across university documents
- ⚡ **WhatsApp-Style UI**: Modern, responsive Streamlit interface

## Quick Start

### 1. Setup Environment

**Set API Key** (required for LLM features):
```powershell
# PowerShell
$env:GEMINI_API_KEY = "your-api-key-here"

# Linux/Mac
export GEMINI_API_KEY="your-api-key-here"
```

Get your Gemini API key: https://makersuite.google.com/app/apikey

Or create a `.env` file (see `.env.example`).

### 2. Run Web Interface
```powershell
streamlit run app/streamlit_app.py
```
Open browser: http://localhost:8501

### 3. Run CLI
```powershell
python code\cli.py
```

## What Can SIBA AI Answer?

### University Questions (from FAQ database):
- ✅ Admissions, deadlines, eligibility
- ✅ Fee structure (all programs)
- ✅ Scholarships & financial aid
- ✅ Programs: BS, MBA, MS, PhD
- ✅ Hostels, library, sports facilities
- ✅ Contact info, locations, infrastructure

### General Questions (AI-generated):
- ✅ Study tips & academic advice
- ✅ Science, technology, AI concepts
- ✅ Life guidance & motivation
- ✅ Creative requests (poems, jokes, facts)
- ✅ General knowledge & explanations

## Architecture

```
User Question
    ↓
Is it general? (NLP detection)
    ↓ YES → Google Gemini generates answer
    ↓ NO
Check FAQ database (TF-IDF similarity)
    ↓
High confidence (>1.0) → FAQ answer
Medium (0.7-1.0) → FAQ + LLM enhancement
Low (<0.7) → LLM with document context
```

## Technical Details
- **FAQ Matching**: TF-IDF + Cosine Similarity (ngrams 1-3)
- **LLM**: Google Gemini 2.5 Flash with system instruction
- **Dataset**: 457 bilingual Q&A pairs
- **Document Index**: Semantic search (309 sentences)
- **Confidence Thresholds**: Normalized [0,1], adaptive routing
- **Security**: Environment-based API key management

## Contact
Sukkur IBA University
Phone: +92-71-5644233-36
Email: info@iba-suk.edu.pk
Website: www.iba-suk.edu.pk

Made with love for Sukkur IBA University students!
