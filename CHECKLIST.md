# Getting Started Checklist

Use this checklist to get your RAG Exploration Platform up and running.

## ✅ Initial Setup

### Prerequisites
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 16+ installed (`node --version`)
- [ ] npm installed (`npm --version`)
- [ ] Git installed (optional, for version control)

### API Keys
- [ ] OpenAI API key obtained (https://platform.openai.com/api-keys)
- [ ] Anthropic API key obtained (optional, https://console.anthropic.com/)

### Installation
- [ ] Clone or download the project
- [ ] Run `chmod +x setup.sh`
- [ ] Run `./setup.sh` OR follow manual setup in QUICKSTART.md
- [ ] Copy `backend/.env.example` to `backend/.env`
- [ ] Add your API keys to `backend/.env`

## ✅ Backend Setup

### Installation
- [ ] Navigate to `backend/` directory
- [ ] Create virtual environment: `python3 -m venv venv`
- [ ] Activate virtual environment:
  - macOS/Linux: `source venv/bin/activate`
  - Windows: `venv\Scripts\activate`
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Verify installation: `pip list | grep fastapi`

### Configuration
- [ ] Verify `.env` file exists in `backend/`
- [ ] Verify `OPENAI_API_KEY` is set
- [ ] (Optional) Verify `ANTHROPIC_API_KEY` is set

### Start Backend
- [ ] Run: `uvicorn main:app --reload`
- [ ] Verify backend starts without errors
- [ ] Check http://localhost:8000 shows API info
- [ ] Check http://localhost:8000/docs shows Swagger UI

## ✅ Frontend Setup

### Installation
- [ ] Navigate to `frontend/` directory
- [ ] Install dependencies: `npm install`
- [ ] Verify installation: `ls node_modules | wc -l` (should show many packages)

### Start Frontend
- [ ] Run: `npm start`
- [ ] Browser opens automatically to http://localhost:3000
- [ ] Verify no console errors (F12 to open DevTools)
- [ ] Verify navigation works (Documents, Configurations, Query, Compare)

## ✅ First Use Walkthrough

### Upload a Document
- [ ] Navigate to "Documents" page
- [ ] Click "Choose File"
- [ ] Select `sample_documents/rag_overview.md` OR your own document
- [ ] Click "Upload"
- [ ] Verify document appears in the table
- [ ] Check file size and type are displayed correctly

### Create a Configuration
- [ ] Navigate to "Configurations" page
- [ ] Click "Create Configuration"
- [ ] Enter name: "Test Config 1"
- [ ] Select chunking strategy: "Recursive"
- [ ] Set chunk size: 1000
- [ ] Set chunk overlap: 200
- [ ] Select embedding model: "text-embedding-3-small" (or local model if no OpenAI key)
- [ ] Select retrieval method: "Vector Similarity"
- [ ] Set top K: 5
- [ ] Select index type: "FAISS"
- [ ] Select LLM: "gpt-3.5-turbo" (or Claude if using Anthropic)
- [ ] Click "Create"
- [ ] Verify configuration appears as a card

### Build Index
- [ ] Find your configuration card
- [ ] Click "Build Index"
- [ ] Wait for success message (may take a few seconds)
- [ ] Check backend console for processing logs

### Test Query
- [ ] Navigate to "Query & Test" page
- [ ] Select your configuration from dropdown
- [ ] Enter a question related to your document
  - Example for rag_overview.md: "What is RAG?"
- [ ] Click "Ask Question"
- [ ] Wait for response (1-10 seconds)
- [ ] Verify answer appears
- [ ] Verify retrieved sources are shown with scores
- [ ] Check response time is displayed

### Create Second Configuration (for comparison)
- [ ] Go back to "Configurations" page
- [ ] Create another config with different settings
  - Example: Change chunking strategy to "Sentence"
- [ ] Build index for new configuration

### Compare Configurations
- [ ] Navigate to "Compare" page
- [ ] Select both configurations (checkboxes)
- [ ] Enter same test question
- [ ] Click "Compare X Configurations"
- [ ] Verify side-by-side results appear
- [ ] Check performance chart is rendered
- [ ] Review summary statistics

## ✅ Troubleshooting

### Backend Issues

**"Module not found" error**
- [ ] Verify virtual environment is activated
- [ ] Run `pip install -r requirements.txt` again
- [ ] Check Python version: `python --version` (need 3.8+)

**"API key not configured" error**
- [ ] Verify `.env` file exists in `backend/`
- [ ] Check API key is correctly pasted (no extra spaces)
- [ ] Restart backend server after adding keys

**Port 8000 already in use**
- [ ] Kill existing process: `lsof -ti:8000 | xargs kill -9`
- [ ] Or use different port: `uvicorn main:app --port 8001`

### Frontend Issues

**"Cannot find module" error**
- [ ] Delete `node_modules/`: `rm -rf node_modules`
- [ ] Delete `package-lock.json`: `rm package-lock.json`
- [ ] Reinstall: `npm install`

**CORS error in browser console**
- [ ] Verify backend is running on port 8000
- [ ] Check CORS settings in `backend/main.py`
- [ ] Clear browser cache

**Blank page / white screen**
- [ ] Open browser DevTools (F12)
- [ ] Check Console tab for errors
- [ ] Check Network tab for failed requests
- [ ] Verify backend API is accessible

### API Issues

**OpenAI rate limit error**
- [ ] Wait a few minutes and try again
- [ ] Check your OpenAI account usage/limits
- [ ] Try using local embedding model instead

**Out of memory error**
- [ ] Reduce chunk size in configuration
- [ ] Upload smaller documents
- [ ] Use in-memory index type
- [ ] Restart backend

## ✅ Next Steps

### Learn the Platform
- [ ] Read through QUICKSTART.md
- [ ] Review FEATURES.md for full capabilities
- [ ] Check PROJECT_STRUCTURE.md to understand architecture
- [ ] Read sample document `sample_documents/rag_overview.md`

### Experiment
- [ ] Try all 4 chunking strategies
- [ ] Compare different embedding models
- [ ] Test all retrieval methods
- [ ] Upload your own documents
- [ ] Create optimized configuration for your use case

### Advanced Usage
- [ ] Read DEVELOPMENT.md for customization
- [ ] Add new chunking strategy
- [ ] Integrate new embedding model
- [ ] Implement custom retrieval method
- [ ] Deploy to production

## ✅ Verification Checklist

All systems operational if:
- [ ] Backend responds at http://localhost:8000
- [ ] Frontend loads at http://localhost:3000
- [ ] Can upload documents successfully
- [ ] Can create configurations
- [ ] Can build indexes without errors
- [ ] Can query and get answers
- [ ] Can compare multiple configs
- [ ] Retrieved sources are relevant
- [ ] Response times are reasonable (< 10s)

## 🎉 Success!

If all items above are checked, your RAG Exploration Platform is fully operational!

### Quick Reference Commands

**Start Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

**Start Frontend:**
```bash
cd frontend
npm start
```

**View API Docs:**
- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

**Access Platform:**
- Frontend: http://localhost:3000

### Get Help

- Check documentation in project root
- Review error messages in browser console
- Check backend terminal for detailed logs
- Ensure API keys are valid and have credits
- Verify network connectivity

Happy exploring! 🚀
