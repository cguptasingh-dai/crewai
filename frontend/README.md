# Paperclip CrewAI - Streamlit UI

Beautiful web interface for managing your autonomous AI company.

## Features

- 🏢 **Company Management** - Create and switch between multiple companies
- 👥 **Agent Dashboard** - View all agents with real-time status
- 📋 **Task Management** - Create, assign, and track tasks
- 💰 **Budget Monitoring** - Real-time budget usage and remaining funds
- 📊 **Performance Metrics** - Agent performance and task statistics
- 🎨 **Modern UI** - Clean, responsive design with gradient cards

## Quick Start

### 1. Make sure backend is running

```bash
cd backend
python main.py
```

Backend should be running at http://localhost:3100

### 2. Start Streamlit UI

```bash
cd frontend
start_ui.bat
```

Or manually:

```bash
pip install streamlit requests pandas
streamlit run app.py
```

### 3. Open Browser

The UI will automatically open at: **http://localhost:8501**

## Usage

### Create a Company

1. Click "Create Company" in the sidebar
2. Fill in company details:
   - Name
   - Mission statement
   - Description
   - Monthly budget
3. Click "Create Company"

### Add Agents

1. Select your company from the dropdown
2. Click "Create Agent" in the sidebar
3. Configure agent:
   - Name and role
   - LLM provider (OpenAI/Anthropic)
   - Model selection
   - System prompt
   - Monthly budget
4. Click "Create Agent"

### Create and Assign Tasks

1. Click "Create Task" in the sidebar
2. Enter task title and description
3. Click "Create Task"
4. In the Tasks section, select an agent from the dropdown
5. Click "Assign Task"

### Monitor Progress

The dashboard automatically shows:
- Active agents count
- Completed tasks
- Budget usage with progress bar
- Agent performance table
- Task statistics by status

## Screenshots

### Main Dashboard
- Company overview with key metrics
- Budget usage visualization
- Agent and task cards

### Agent Management
- View all agents with status indicators
- Budget usage per agent
- Model and provider information

### Task Tracking
- Filter tasks by status
- Assign tasks to agents
- View task costs and results

## Configuration

Edit `app.py` to change:

```python
API_BASE_URL = "http://localhost:3100"  # Backend URL
```

## Troubleshooting

### "Connection refused" error
- Make sure backend is running: `python backend/main.py`
- Check backend is at http://localhost:3100

### UI not updating
- Click the "🔄 Refresh Data" button
- Streamlit auto-refreshes when you interact with widgets

### Port already in use
```bash
streamlit run app.py --server.port 8502
```

## Features Overview

### Sidebar
- Company selector
- Quick actions (Create Company, Agent, Task)
- Collapsible forms

### Main Dashboard
- 4 key metrics cards
- Budget progress bar
- Two-column layout:
  - Left: Team members (agents)
  - Right: Tasks with assignment
- Performance tables
- Task statistics

### Real-time Updates
- Auto-refresh on actions
- Live budget tracking
- Status indicators

## Customization

### Change Theme

Create `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

### Add Custom Metrics

Edit `app.py` and add to the stats section:

```python
st.metric("Custom Metric", value, delta)
```

## Tips

1. **Create agents first** before creating tasks
2. **Set realistic budgets** to avoid execution failures
3. **Use descriptive task descriptions** for better AI results
4. **Monitor budget usage** regularly
5. **Assign tasks immediately** for automatic execution

## Next Steps

- View API docs: http://localhost:3100/docs
- Check backend logs for task execution
- Monitor agent performance metrics
- Adjust budgets based on usage

---

**Built with Streamlit, FastAPI, and CrewAI** 🚀
