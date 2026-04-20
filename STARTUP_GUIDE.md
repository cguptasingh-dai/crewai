# Paperclip CrewAI - Startup Guide

## 🎯 Goal
Get your autonomous AI company running in 5 minutes!

## 📋 Step-by-Step Instructions

### Step 1: Backend Setup (2 minutes)

```bash
cd backend
setup.bat
```

This will:
- Create Python virtual environment
- Install all dependencies
- Create .env configuration file

### Step 2: Configure API Keys (1 minute)

Edit `backend/.env`:
```env
OPENAI_API_KEY=sk-your-actual-key-here
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

Get API keys:
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/

### Step 3: Start Backend (30 seconds)

```bash
venv\Scripts\activate
python main.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:3100
```

### Step 4: Test the System (1 minute)

Open a new terminal:
```bash
cd backend
venv\Scripts\activate
python test_api.py
```

This will:
- Create a test company
- Create 3 agents (CEO, CTO, Developer)
- Create 4 tasks
- Assign tasks to agents
- Show statistics

### Step 5: Explore the API (30 seconds)

Open browser: **http://localhost:3100/docs**

You'll see interactive API documentation where you can:
- Try all endpoints
- See request/response schemas
- Execute API calls directly

## 🎨 Optional: Frontend Dashboard

```bash
cd frontend
npm install
npm start
```

Open: **http://localhost:3000**

## 🚀 What Happens Next?

### Automatic Task Execution
The scheduler runs every 5 minutes and:
1. Checks for assigned tasks
2. Verifies budget availability
3. Executes tasks using CrewAI
4. Updates costs and status
5. Logs everything to audit trail

### Manual Task Execution
You can also execute tasks immediately:
```bash
curl -X POST "http://localhost:3100/api/tasks/{TASK_ID}/execute"
```

## 📊 Monitoring Your Company

### View Statistics
```bash
curl http://localhost:3100/api/stats/{COMPANY_ID}
```

Returns:
- Total agents and active count
- Task completion statistics
- Budget usage and remaining
- Per-agent costs
- Execution history

### Check Logs
The application logs all activities:
- Task assignments
- Executions
- Budget changes
- Errors

## 🎓 Example Workflow

### 1. Create Your Company
```python
import requests

company = requests.post("http://localhost:3100/api/companies", json={
    "name": "My AI Startup",
    "mission": "Build amazing AI products",
    "description": "An autonomous AI company",
    "budget_monthly": 5000
}).json()

company_id = company["id"]
```

### 2. Build Your Team
```python
# CEO
ceo = requests.post(f"http://localhost:3100/api/companies/{company_id}/agents", json={
    "name": "Alice (CEO)",
    "role": "CEO",
    "description": "Strategic leader",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CEO. Make strategic decisions.",
    "budget_monthly": 1000
}).json()

# Developer
dev = requests.post(f"http://localhost:3100/api/companies/{company_id}/agents", json={
    "name": "Bob (Dev)",
    "role": "Developer",
    "description": "Full-stack developer",
    "provider": "anthropic",
    "model": "claude-3-sonnet-20240229",
    "system_prompt": "You are a developer. Write clean code.",
    "budget_monthly": 1000
}).json()
```

### 3. Create Tasks
```python
task = requests.post(f"http://localhost:3100/api/companies/{company_id}/tasks", json={
    "title": "Build Landing Page",
    "description": "Create a responsive landing page with React"
}).json()
```

### 4. Assign and Execute
```python
# Assign to developer
requests.post(f"http://localhost:3100/api/tasks/{task['id']}/assign", json={
    "agent_id": dev["id"]
})

# Task will execute automatically within 5 minutes
# Or execute immediately:
result = requests.post(f"http://localhost:3100/api/tasks/{task['id']}/execute").json()
```

### 5. Monitor Progress
```python
stats = requests.get(f"http://localhost:3100/api/stats/{company_id}").json()
print(f"Completed: {stats['completed_tasks']}/{stats['total_tasks']}")
print(f"Budget used: ${stats['budget_used']:.2f}")
```

## 🔧 Customization

### Add Custom Agent Roles
Edit agent creation to add any role:
- Product Manager
- Designer
- QA Engineer
- DevOps Engineer
- Marketing Manager

### Use Different LLM Models
Supported providers:
- OpenAI: gpt-4, gpt-4-turbo, gpt-3.5-turbo
- Anthropic: claude-3-opus, claude-3-sonnet, claude-3-haiku

### Adjust Scheduler Frequency
Edit `main.py`:
```python
scheduler.add_job(
    heartbeat_job,
    'interval',
    minutes=1,  # Change from 5 to 1 for faster execution
    args=[company.id],
    id=f"heartbeat_{company.id}"
)
```

## 🐛 Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt --upgrade
```

### "Port already in use"
Change port in `main.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=3101)
```

### Tasks not executing
1. Check API keys in `.env`
2. Verify agent has budget: `GET /api/agents/{agent_id}`
3. Check logs for errors
4. Try manual execution: `POST /api/tasks/{id}/execute`

### Database errors
```bash
# Reset database
del paperclip.db
python main.py  # Will recreate
```

## 📚 Next Steps

1. **Read the full README.md** for detailed documentation
2. **Explore the API docs** at http://localhost:3100/docs
3. **Check the code** - all files are well-commented
4. **Build your own agents** with custom roles and prompts
5. **Integrate with your tools** using the REST API

## 🎉 You're Ready!

Your autonomous AI company is now running. Agents will automatically:
- Pick up assigned tasks
- Execute them using LLMs
- Track costs and budgets
- Log all activities
- Report results

Happy building! 🚀
