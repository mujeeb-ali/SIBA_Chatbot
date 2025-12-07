# 🚀 How to Run Sukkur IBA University Chatbot

## Quick Start (What I Just Did)

**The chatbot is now running at:**
- 🌐 **Local URL:** http://localhost:8501
- 🌐 **Network URL:** http://192.168.20.124:8501

Open either URL in your browser to use the chatbot!

---

## 📋 Manual Setup & Run Instructions

### Prerequisites
1. **Python 3.8+** installed on your system
2. **Virtual environment** (already created in `.venv` folder)
3. **Gemini API Key** (for AI responses)

---

### Step 1: Set Up API Key

**Option A: Using Environment Variable (Recommended)**
```powershell
# In PowerShell - Set for current session
$env:GEMINI_API_KEY = "your-actual-api-key-here"

# To set permanently (add to PowerShell profile)
[System.Environment]::SetEnvironmentVariable('GEMINI_API_KEY', 'your-key', 'User')
```

**Option B: Using .env file**
```powershell
# Create .env file in project root
echo GEMINI_API_KEY=your-actual-api-key-here > .env
```

**Get your free API key from:** https://makersuite.google.com/app/apikey

---

### Step 2: Activate Virtual Environment

```powershell
# Navigate to project directory
cd "d:\CS SEMESTERWISE\BS5CS\DS-Project"

# Activate virtual environment
.venv\Scripts\Activate.ps1

# You should see (.venv) in your prompt
```

**Note:** If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### Step 3: Install Dependencies (First Time Only)

```powershell
# Make sure virtual environment is activated
pip install -r requirements.txt
```

**Required packages:**
- streamlit
- pandas
- numpy
- scikit-learn
- google-generativeai
- pdfplumber
- PyPDF2

---

### Step 4: Run the Chatbot

**Method 1: Using Streamlit (Web Interface)**
```powershell
# With virtual environment activated
streamlit run app/streamlit_app.py

# Or with full path
.venv\Scripts\streamlit.exe run app/streamlit_app.py
```

**Method 2: Using Python CLI (Command Line)**
```powershell
# Interactive mode
python code/cli.py

# Or with full path
.venv\Scripts\python.exe code/cli.py
```

---

### Step 5: Access the Chatbot

After running, you'll see output like:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.20.124:8501
```

**Open either URL in your browser:**
- **Local URL** - Access from the same computer
- **Network URL** - Access from any device on the same network (phone, tablet, etc.)

---

## 🛑 How to Stop the Chatbot

**In the terminal where it's running:**
- Press `Ctrl + C` to stop the server
- Or close the terminal window

---

## 🔧 Troubleshooting

### Issue: "Module not found" error
**Solution:**
```powershell
# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "API key not found"
**Solution:**
```powershell
# Set API key in current session
$env:GEMINI_API_KEY = "your-key"

# Then run again
streamlit run app/streamlit_app.py
```

### Issue: "Port 8501 is already in use"
**Solution:**
```powershell
# Option 1: Stop the existing Streamlit process
# Find the process
netstat -ano | findstr :8501

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F

# Option 2: Use a different port
streamlit run app/streamlit_app.py --server.port 8502
```

### Issue: Virtual environment activation fails
**Solution:**
```powershell
# Enable script execution
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again
.venv\Scripts\Activate.ps1
```

### Issue: "Document index not found"
**Solution:**
```powershell
# Regenerate document indices
python tools/extract_docx_semantic_index.py
python tools/extract_undergraduate_programs.py

# The chatbot will still work without these (FAQ-only mode)
```

---

## 📊 What the Chatbot Knows

The chatbot has access to:
- ✅ **442 FAQ Q&A pairs** (bilingual - English & Urdu)
- ✅ **309 university details** (from Sukkur IBA University Details document)
- ✅ **234 program entries** (from Undergraduate Programs PDF)
- ✅ **543 total document entries** for semantic search
- ✅ **Google Gemini AI** for general questions with IBA context

---

## 🎯 Test Questions to Try

### University-Specific Questions
- "What undergraduate programs are offered?"
- "What is the fee for BS Computer Science?"
- "How can I apply for admission?"
- "What documents are needed for admission?"
- "Tell me about the BBA program"
- "What are the hostel facilities?"

### General Questions (with IBA Context)
- "What is artificial intelligence?"
- "How to improve study habits?"
- "Career opportunities in data science?"
- "What is machine learning?"

---

## 🔄 Quick Command Reference

### Start Chatbot
```powershell
cd "d:\CS SEMESTERWISE\BS5CS\DS"
.venv\Scripts\streamlit.exe run app/streamlit_app.py
```

### Run Tests
```powershell
cd "d:\CS SEMESTERWISE\BS5CS\DS"
.venv\Scripts\python.exe -m unittest discover tests
```

### Regenerate Document Indices
```powershell
# University details
python tools/extract_docx_semantic_index.py

# Undergraduate programs
python tools/extract_undergraduate_programs.py
```

### Clean Dataset
```powershell
# Audit for issues
python tools/audit_dataset.py

# Clean duplicates
python tools/clean_dataset.py
```

---

## 📁 Project Structure

```
DS/
├── app/
│   └── streamlit_app.py          # Web interface (START HERE)
├── code/
│   ├── chatbot.py                # Core chatbot logic
│   ├── cli.py                    # Command-line interface
│   ├── config.py                 # API key management
│   └── monitoring.py             # Logging & caching
├── data/
│   ├── Chatbot_Dataset_bilingual.csv      # FAQ dataset (442 Q&A)
│   ├── undergraduate_programs_*.pkl       # Program data
│   └── sukkur_doc_*.pkl                   # University details
├── tests/
│   └── test_chatbot.py           # Unit tests
├── tools/
│   ├── extract_undergraduate_programs.py
│   ├── audit_dataset.py
│   └── clean_dataset.py
├── .venv/                        # Virtual environment
├── requirements.txt              # Dependencies
└── README.md                     # Documentation
```

---

## 🎓 Features

### Smart Question Routing
- **High confidence (>0.7)** → Direct FAQ answer
- **Low confidence (<0.7)** → AI-enhanced response with context
- **General questions** → AI answer with IBA context

### Monitoring & Cost Control
- ✅ **Response caching** (100 items LRU cache)
- ✅ **Rate limiting** (1000 LLM calls/day default)
- ✅ **Structured logging** (logs/chatbot.log)
- ✅ **Usage tracking** (logs/llm_usage.json)

### Bilingual Support
- 🇬🇧 English
- 🇵🇰 Urdu / Roman Urdu

---

## 💡 Pro Tips

1. **Keep terminal open** while using the chatbot
2. **Check logs** in `logs/chatbot.log` to see what the bot is doing
3. **Clear cache** by restarting if responses seem stale
4. **Use Network URL** to test on mobile devices
5. **Set API key permanently** to avoid setting it every time

---

## 📞 Need Help?

- **Check logs:** `logs/chatbot.log`
- **Run tests:** `python -m unittest discover tests`
- **View errors:** Check terminal output where Streamlit is running
- **Dataset issues:** Run `python tools/audit_dataset.py`

---

## ✅ Success Checklist

Before running, ensure:
- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] API key set (`$env:GEMINI_API_KEY = "your-key"`)
- [ ] In project directory (`cd "d:\CS SEMESTERWISE\BS5CS\DS"`)
- [ ] Port 8501 is available

Then run:
```powershell
streamlit run app/streamlit_app.py
```

**You should see:** "You can now view your Streamlit app in your browser"

Open **http://localhost:8501** and start chatting! 🎉
