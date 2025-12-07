# 🚀 Advanced Chatbot Implementation Guide
## Unlimited Questions ke liye Solution

---

## 📊 Current vs Advanced Architecture

### **Current System (Limited):**
```
User Question → TF-IDF Match → CSV Answer
                      ↓
                If no match → Generic fallback
```
**Problem:** Sirf jo questions CSV mein hain unka answer milta hai

---

### **Advanced System (Unlimited) - Recommended:**
```
User Question → Semantic Search → Website Content → LLM → Dynamic Answer
```
**Benefits:** 
- ✅ User **KOI BHI** question kar sakta hai
- ✅ AI khud **relevant answer generate** karta hai
- ✅ Natural conversation flow
- ✅ Context-aware responses

---

## 🎯 Implementation Options

### **Option 1: RAG with OpenAI/Gemini (Best Quality)** ⭐⭐⭐⭐⭐

**What you need:**
```python
pip install openai chromadb langchain sentence-transformers
```

**Architecture:**
```python
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.llms import OpenAI
from langchain.chains import RetrievalQA

# 1. Load website content + CSV data
documents = load_all_content()

# 2. Create vector database
embeddings = HuggingFaceEmbeddings()
vectordb = Chroma.from_documents(documents, embeddings)

# 3. Setup retrieval chain
llm = OpenAI(temperature=0.7)  # or Gemini
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vectordb.as_retriever(),
    return_source_documents=True
)

# 4. Get answer for ANY question
response = qa_chain("Sukkur IBA mein konse labs hain?")
```

**Cost:** $0.002 per 1000 tokens (very cheap!)

---

### **Option 2: RAG with Local LLM (Free)** ⭐⭐⭐⭐

**What you need:**
```bash
pip install sentence-transformers chromadb llama-cpp-python
```

**Use local models:**
- Llama 2/3
- Mistral
- Phi-3
- GPT4All

**Benefits:**
- ✅ Completely FREE
- ✅ Privacy (no data sent outside)
- ✅ Works offline
- ❌ Slower than cloud APIs
- ❌ Needs good hardware (8GB+ RAM)

---

### **Option 3: Hybrid (Smart Fallback)** ⭐⭐⭐⭐⭐

**Best of both worlds:**
```python
def get_response(question):
    # Step 1: Check CSV for exact/similar match
    csv_answer, score = find_best_match(question)
    
    if score > 0.75:  # High confidence
        return csv_answer
    
    # Step 2: Use RAG for new questions
    rag_answer = rag_chain(question)
    return rag_answer
```

**Benefits:**
- ✅ Fast for common questions (CSV)
- ✅ Flexible for new questions (RAG)
- ✅ Cost-effective

---

## 🔧 Step-by-Step Implementation

### **Phase 1: Prepare Knowledge Base**

```python
# knowledge_base_builder.py

import pandas as pd
from bs4 import BeautifulSoup
import requests

class KnowledgeBaseBuilder:
    def __init__(self):
        self.documents = []
    
    def add_csv_data(self, csv_path):
        """Add existing CSV Q&A"""
        df = pd.read_csv(csv_path)
        for _, row in df.iterrows():
            self.documents.append({
                'content': f"Q: {row['question']}\nA: {row['answer']}",
                'source': 'csv',
                'language': row.get('language', 'english')
            })
    
    def add_website_content(self, url):
        """Scrape website content"""
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract relevant sections
        for section in soup.find_all(['p', 'h1', 'h2', 'h3']):
            text = section.get_text().strip()
            if len(text) > 50:  # Filter out short texts
                self.documents.append({
                    'content': text,
                    'source': 'website',
                    'url': url
                })
    
    def add_manual_content(self, content_dict):
        """Add manually created content"""
        self.documents.append(content_dict)
    
    def save(self, output_path):
        """Save knowledge base"""
        df = pd.DataFrame(self.documents)
        df.to_csv(output_path, index=False)
        return df

# Usage
kb = KnowledgeBaseBuilder()
kb.add_csv_data('data/Chatbot_Dataset_bilingual.csv')
kb.add_csv_data('data/IBA_Website_Data_Nov2025.csv')
kb.add_website_content('https://www.iba-suk.edu.pk/')
kb.save('data/complete_knowledge_base.csv')
```

---

### **Phase 2: Setup Vector Database**

```python
# rag_chatbot.py

from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import pandas as pd

class RAGChatbot:
    def __init__(self, knowledge_base_path):
        # Load embedding model (free, runs locally)
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize vector database
        self.client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory="./chroma_db"
        ))
        
        # Create or get collection
        self.collection = self.client.get_or_create_collection(
            name="iba_knowledge",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Load and index knowledge base
        self._load_knowledge_base(knowledge_base_path)
    
    def _load_knowledge_base(self, path):
        """Load and index all documents"""
        df = pd.read_csv(path)
        
        # Add documents to vector database
        for idx, row in df.iterrows():
            embedding = self.embedder.encode(row['content'])
            
            self.collection.add(
                ids=[f"doc_{idx}"],
                embeddings=[embedding.tolist()],
                documents=[row['content']],
                metadatas=[{
                    'source': row.get('source', 'unknown'),
                    'language': row.get('language', 'english')
                }]
            )
    
    def search(self, question, n_results=5):
        """Search for relevant content"""
        query_embedding = self.embedder.encode(question)
        
        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=n_results
        )
        
        return results['documents'][0], results['metadatas'][0]
    
    def get_response_with_llm(self, question, use_openai=True):
        """Generate answer using LLM"""
        # Get relevant context
        contexts, metadatas = self.search(question)
        
        # Build prompt
        context_text = "\n\n".join(contexts)
        prompt = f"""You are a helpful assistant for Sukkur IBA University.
        
Context from university knowledge base:
{context_text}

Student Question: {question}

Instructions:
- Answer in the same language as the question (Urdu/English)
- Use ONLY information from the context above
- Be concise and accurate
- If unsure, say "I don't have that specific information"
- Format answer with proper line breaks and bullets

Answer:"""
        
        if use_openai:
            # Option A: OpenAI API
            import openai
            openai.api_key = "your-api-key-here"
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Sukkur IBA University assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            return response.choices[0].message.content
        
        else:
            # Option B: Local LLM (Free)
            from llama_cpp import Llama
            
            llm = Llama(model_path="models/llama-2-7b-chat.gguf")
            response = llm(prompt, max_tokens=500)
            return response['choices'][0]['text']
    
    def get_response_simple(self, question):
        """Generate answer without LLM (fast, free)"""
        contexts, _ = self.search(question, n_results=3)
        
        # Return most relevant context
        # You can add simple logic to format it better
        return contexts[0]

# Usage
bot = RAGChatbot('data/complete_knowledge_base.csv')

# Simple (no LLM needed)
answer = bot.get_response_simple("Sukkur IBA mein konse labs hain?")

# With LLM (better quality)
answer = bot.get_response_with_llm("Sukkur IBA mein konse labs hain?")
```

---

### **Phase 3: Integration with Streamlit**

```python
# Modified streamlit_app.py

import streamlit as st
from rag_chatbot import RAGChatbot

# Initialize RAG chatbot
@st.cache_resource
def load_rag_bot():
    return RAGChatbot('data/complete_knowledge_base.csv')

bot = load_rag_bot()

# In your message processing:
if submit_button and user_input.strip():
    # Add user message
    st.session_state.messages.append({
        'role': 'user',
        'content': user_input,
        'timestamp': datetime.now().strftime('%H:%M')
    })
    
    # Get RAG response (handles ANY question)
    bot_response = bot.get_response_with_llm(user_input)
    
    # Add bot response
    st.session_state.messages.append({
        'role': 'bot',
        'content': bot_response,
        'timestamp': datetime.now().strftime('%H:%M')
    })
    
    st.rerun()
```

---

## 💰 Cost Comparison

| Solution | Setup Cost | Running Cost | Quality | Speed |
|----------|------------|--------------|---------|-------|
| Current (TF-IDF) | Free | Free | ⭐⭐ | ⚡⚡⚡ |
| RAG + OpenAI | Free | ~$0.002/query | ⭐⭐⭐⭐⭐ | ⚡⚡⚡ |
| RAG + Gemini | Free | Free (quota) | ⭐⭐⭐⭐ | ⚡⚡⚡ |
| RAG + Local LLM | Free | Free | ⭐⭐⭐⭐ | ⚡⚡ |
| RAG + Simple | Free | Free | ⭐⭐⭐ | ⚡⚡⚡ |

---

## 🎯 Recommended Approach

### **For Production (Best):**
```
1. Build complete knowledge base (CSV + website)
2. Use RAG with Gemini API (free quota)
3. Fallback to simple RAG if quota exceeded
```

### **For Development:**
```
1. Use current TF-IDF for common questions
2. Add simple RAG (no LLM) for new questions
3. Later upgrade to full RAG with LLM
```

---

## 📦 Required Packages

```bash
# For basic RAG (no LLM)
pip install sentence-transformers chromadb pandas numpy

# For OpenAI
pip install openai

# For Google Gemini (Free!)
pip install google-generativeai

# For Local LLM
pip install llama-cpp-python

# For web scraping
pip install beautifulsoup4 requests
```

---

## 🚀 Quick Start (Simplest Solution)

Want to start quickly? Use **Google Gemini** (FREE!):

```python
import google.generativeai as genai

genai.configure(api_key="YOUR_FREE_API_KEY")
model = genai.GenerativeModel('gemini-pro')

def get_answer(question, context):
    prompt = f"""Context: {context}
    
Question: {question}

Answer the question based on context. Reply in same language as question."""
    
    response = model.generate_content(prompt)
    return response.text

# Usage
context = "Sukkur IBA has Computer Science, Electrical Engineering departments..."
answer = get_answer("Konse departments hain?", context)
```

---

## 📞 Need Help?

Issues you might face:
1. **API keys** - Get free from OpenAI/Google
2. **Model downloads** - Use smaller models first
3. **Memory issues** - Use quantized models
4. **Speed** - Use caching and async

---

## ✅ Summary

**To handle UNLIMITED questions:**

1. ✅ Build comprehensive knowledge base
2. ✅ Use vector search (embeddings)
3. ✅ Add LLM for generation
4. ✅ Test and iterate

**Start with:**
- Simple RAG (no LLM) - Takes 1 hour
- Then add Gemini API - Takes 30 minutes
- Finally optimize - Ongoing

**Result:**
User ko **koi bhi question** ka answer milega! 🎉
