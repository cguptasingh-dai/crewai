# 📎 Paperclip CrewAI Clone - Complete System

Full-stack autonomous AI company management system with multi-agent orchestration, budget tracking, and beautiful Streamlit UI.

## ✨ Features

✅ **Multi-Agent Orchestration** - CEO, CTO, Developers, Designers, etc.  
✅ **Task Management** - Create, assign, track with full lifecycle  
✅ **Budget Control** - Per-agent and company-level tracking  
✅ **Autonomous Execution** - Scheduled heartbeat every 5 minutes  
✅ **Beautiful UI** - Modern Streamlit dashboard  
✅ **Multiple LLMs** - OpenAI (GPT-4, GPT-3.5) & Anthropic (Claude)  
✅ **REST API** - Full FastAPI backend with auto-docs  
✅ **Real-time Stats** - Live monitoring and metrics  
✅ **Audit Trail** - Complete logging of all actions  

## 🚀 Quick Start (5 Minutes)

### Step 1: Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Edit `.env`:
```env
DATABASE_URL=sqlite:///./paperclip.db
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

Start backend:
```bash
python main.py
```

✅ Backend running at: **http://localhost:3100**

### Step 2: UI Setup

Open new terminal:

```bash
cd frontend
pip install streamlit requests pandas
streamlit run app.py
```

✅ UI running at: **http://localhost:8501**

### Step 3: Test It!

```bash
cd backend
python test_api.py
```

## 📁 Project Structure

```
paperclip-crewai/
├── backend/                    # FastAPI Backend
│   ├── main.py                # Main application with routes
│   ├── models.py              # Database models
│   ├── schemas.py             # Pydantic schemas
│   ├── orchestrator.py        # Task execution engine
│   ├── cost_tracker.py        # Budget tracking
│   ├── scheduler.py           # Heartbeat scheduler
│   ├── database.py            # DB connection
│   ├── test_api.py            # API tests
│   ├── test_db.py             # Database tests
│   ├── validate.py            # Component validation
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Configuration
│
├── frontend/                   # Streamlit UI
│   ├── app.py                 # Main Streamlit app
│   ├── requirements.txt       # UI dependencies
│   ├── start_ui.bat           # Windows startup script
│   └── README.md              # UI documentation
│
├── README.md                   # This file
├── STARTUP_GUIDE.md           # Detailed tutorial
└── docker-compose.yml         # Docker deployment
```

## 🎯 Usage Guide

### 1. Create a Company

**Via UI:**
- Open sidebar → "Create Company"
- Fill in name, mission, description, budget
- Click "Create Company"

**Via API:**
```bash
curl -X POST "http://localhost:3100/api/companies" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "AI Startup Inc",
    "mission": "Build amazing AI products",
    "description": "An autonomous AI company",
    "budget_monthly": 10000
  }'
```

### 2. Add Agents

**Via UI:**
- Sidebar → "Create Agent"
- Select role (CEO, CTO, Developer, etc.)
- Choose LLM provider and model
- Set budget and system prompt
- Click "Create Agent"

**Via API:**
```bash
curl -X POST "http://localhost:3100/api/companies/{COMPANY_ID}/agents" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice (CEO)",
    "role": "CEO",
    "description": "Strategic leader",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CEO. Make strategic decisions.",
    "budget_monthly": 2000
  }'
```

### 3. Create and Assign Tasks

**Via UI:**
- Sidebar → "Create Task"
- Enter title and description
- In Tasks section, select agent and click "Assign Task"

**Via API:**
```bash
# Create task
curl -X POST "http://localhost:3100/api/companies/{COMPANY_ID}/tasks" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Build Landing Page",
    "description": "Create responsive landing page with React"
  }'

# Assign to agent
curl -X POST "http://localhost:3100/api/tasks/{TASK_ID}/assign" \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "{AGENT_ID}"}'
```

### 4. Monitor Progress

**Via UI:**
- Dashboard shows real-time metrics
- Budget usage progress bar
- Agent performance table
- Task statistics

**Via API:**
```bash
curl http://localhost:3100/api/stats/{COMPANY_ID}
```

## 🔧 Configuration

### Backend (.env)

```env
# Database
DATABASE_URL=sqlite:///./paperclip.db

# LLM API Keys
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key

# Settings
DEBUG=True
LOG_LEVEL=INFO
```

### Supported Models

**OpenAI:**
- gpt-4 ($0.03/$0.06 per 1M tokens)
- gpt-4-turbo ($0.01/$0.03 per 1M tokens)
- gpt-3.5-turbo ($0.0005/$0.0015 per 1M tokens)

**Anthropic:**
- claude-3-opus ($0.015/$0.075 per 1M tokens)
- claude-3-sonnet ($0.003/$0.015 per 1M tokens)
- claude-3-haiku ($0.00025/$0.00125 per 1M tokens)

## 📡 API Endpoints

### Companies
- `POST /api/companies` - Create company
- `GET /api/companies` - List all companies
- `GET /api/companies/{id}` - Get company details

### Agents
- `POST /api/companies/{id}/agents` - Create agent
- `GET /api/companies/{id}/agents` - List agents
- `GET /api/agents/{id}` - Get agent details

### Tasks
- `POST /api/companies/{id}/tasks` - Create task
- `GET /api/companies/{id}/tasks` - List tasks
- `POST /api/tasks/{id}/assign` - Assign task
- `POST /api/tasks/{id}/execute` - Execute immediately

### Goals
- `POST /api/companies/{id}/goals` - Create goal
- `GET /api/companies/{id}/goals` - List goals

### Stats
- `GET /api/stats/{company_id}` - Get statistics

### Docs
- `GET /docs` - Swagger UI
- `GET /redoc` - ReDoc

## 🤖 How It Works

### Autonomous Execution

1. **Scheduler runs every 5 minutes** for each company
2. **Checks for assigned tasks** with status "assigned"
3. **Verifies budget availability** (company + agent)
4. **Executes task** using configured LLM
5. **Updates costs and status** in database
6. **Logs to audit trail** for tracking

### Budget Enforcement

Before execution:
- Check company budget remaining
- Check agent budget remaining
- Estimate task cost
- Lock budget atomically
- Execute or reject

### Cost Tracking

- Tracks input/output tokens
- Calculates cost per model pricing
- Updates agent budget_used
- Updates company budget_used
- Logs to execution table

## 🧪 Testing

### Validate Components
```bash
cd backend
python validate.py
```

### Test Database
```bash
python test_db.py
```

### Test API
```bash
python test_api.py
```

### Manual API Test
```bash
curl http://localhost:3100/health
curl http://localhost:3100/api/companies
```

## 🐳 Docker Deployment

```bash
# Create .env with API keys
cp backend/.env.example backend/.env

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

Services:
- Backend: http://localhost:3100
- Frontend: http://localhost:3000
- PostgreSQL: localhost:5432

## 🔍 Monitoring

### View Logs
```bash
# Backend
tail -f backend/logs/app.log

# Docker
docker-compose logs -f backend
```

### Check Database
```bash
# SQLite
sqlite3 backend/paperclip.db "SELECT * FROM companies;"
```

### Health Check
```bash
curl http://localhost:3100/health
```

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check dependencies
pip install -r requirements.txt --upgrade

# Validate components
python validate.py
```

### Tasks not executing
1. Check API keys in `.env`
2. Verify agent has budget: `GET /api/agents/{id}`
3. Check scheduler logs
4. Manual execute: `POST /api/tasks/{id}/execute`

### UI connection error
1. Ensure backend is running at http://localhost:3100
2. Check `API_BASE_URL` in `app.py`
3. Test: `curl http://localhost:3100/health`

### Port already in use
```bash
# Backend - change in main.py
uvicorn.run(app, host="0.0.0.0", port=3101)

# UI
streamlit run app.py --server.port 8502
```

### Database errors
```bash
# Reset database
del backend/paperclip.db
python backend/main.py  # Recreates tables
```

## 📚 Documentation

- **API Docs**: http://localhost:3100/docs
- **ReDoc**: http://localhost:3100/redoc
- **Startup Guide**: [STARTUP_GUIDE.md](STARTUP_GUIDE.md)
- **UI Guide**: [frontend/README.md](frontend/README.md)

## 🎓 Example Workflow

```python
import requests

BASE = "http://localhost:3100"

# 1. Create company
company = requests.post(f"{BASE}/api/companies", json={
    "name": "My AI Startup",
    "mission": "Build amazing products",
    "description": "Autonomous AI company",
    "budget_monthly": 5000
}).json()

# 2. Create agents
ceo = requests.post(f"{BASE}/api/companies/{company['id']}/agents", json={
    "name": "Alice (CEO)",
    "role": "CEO",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CEO",
    "budget_monthly": 1000
}).json()

dev = requests.post(f"{BASE}/api/companies/{company['id']}/agents", json={
    "name": "Bob (Dev)",
    "role": "Developer",
    "provider": "anthropic",
    "model": "claude-3-sonnet-20240229",
    "system_prompt": "You are a developer",
    "budget_monthly": 1000
}).json()

# 3. Create task
task = requests.post(f"{BASE}/api/companies/{company['id']}/tasks", json={
    "title": "Build Landing Page",
    "description": "Create responsive landing page"
}).json()

# 4. Assign task
requests.post(f"{BASE}/api/tasks/{task['id']}/assign", json={
    "agent_id": dev["id"]
})

# 5. Check stats
stats = requests.get(f"{BASE}/api/stats/{company['id']}").json()
print(f"Budget used: ${stats['budget_used']:.2f}")
print(f"Tasks completed: {stats['completed_tasks']}")
```

## 🎯 Roadmap

- [ ] WebSocket real-time updates
- [ ] Agent memory persistence
- [ ] Multi-step goal decomposition
- [ ] Mobile app
- [ ] Advanced approval workflows
- [ ] Agent marketplace
- [ ] Multi-user authentication
- [ ] Self-healing error recovery
- [ ] Performance analytics
- [ ] Company templates

## 📝 License

MIT License - Build whatever you want!

## 🆘 Support

- Check `/docs` for API documentation
- Review test scripts for examples
- Read STARTUP_GUIDE.md for detailed tutorial
- Code is well-commented

## 🎉 Success!

Your autonomous AI company is now running!

**Backend**: http://localhost:3100  
**UI**: http://localhost:8501  
**API Docs**: http://localhost:3100/docs

Happy building! 🚀
