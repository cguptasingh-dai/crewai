import streamlit as st
import requests
import pandas as pd
import time
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:3100"

# Page config
st.set_page_config(
    page_title="Paperclip CrewAI",
    page_icon="📎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f2937;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 0.5rem;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .agent-card {
        background: white;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #3b82f6;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .task-card {
        background: white;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #10b981;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Helper functions
def get_companies():
    try:
        response = requests.get(f"{API_BASE_URL}/api/companies")
        return response.json() if response.status_code == 200 else []
    except:
        return []

def get_company_stats(company_id):
    try:
        response = requests.get(f"{API_BASE_URL}/api/stats/{company_id}")
        return response.json() if response.status_code == 200 else None
    except:
        return None

def get_agents(company_id):
    try:
        response = requests.get(f"{API_BASE_URL}/api/companies/{company_id}/agents")
        return response.json() if response.status_code == 200 else []
    except:
        return []

def get_tasks(company_id):
    try:
        response = requests.get(f"{API_BASE_URL}/api/companies/{company_id}/tasks")
        return response.json() if response.status_code == 200 else []
    except:
        return []

def create_company(name, mission, description, budget):
    try:
        response = requests.post(f"{API_BASE_URL}/api/companies", json={
            "name": name,
            "mission": mission,
            "description": description,
            "budget_monthly": budget
        })
        return response.json() if response.status_code == 200 else None
    except:
        return None

def create_agent(company_id, name, role, description, provider, model, system_prompt, budget):
    try:
        response = requests.post(f"{API_BASE_URL}/api/companies/{company_id}/agents", json={
            "name": name,
            "role": role,
            "description": description,
            "provider": provider,
            "model": model,
            "system_prompt": system_prompt,
            "budget_monthly": budget
        })
        return response.json() if response.status_code == 200 else None
    except:
        return None

def create_task(company_id, title, description):
    try:
        response = requests.post(f"{API_BASE_URL}/api/companies/{company_id}/tasks", json={
            "title": title,
            "description": description
        })
        return response.json() if response.status_code == 200 else None
    except:
        return None

def assign_task(task_id, agent_id):
    try:
        response = requests.post(f"{API_BASE_URL}/api/tasks/{task_id}/assign", json={
            "agent_id": agent_id
        })
        return response.status_code == 200
    except:
        return False

# Main App
st.markdown('<div class="main-header">📎 Paperclip CrewAI</div>', unsafe_allow_html=True)
st.markdown("**Autonomous AI Company Management System**")

# Sidebar
with st.sidebar:
    st.header("🏢 Company Selection")
    
    companies = get_companies()
    
    if companies:
        company_names = [c["name"] for c in companies]
        selected_company_name = st.selectbox("Select Company", company_names)
        selected_company = next((c for c in companies if c["name"] == selected_company_name), None)
        company_id = selected_company["id"] if selected_company else None
    else:
        st.warning("No companies found. Create one below!")
        company_id = None
    
    st.divider()
    
    # Quick Actions
    st.header("⚡ Quick Actions")
    
    with st.expander("➕ Create Company"):
        with st.form("create_company_form"):
            name = st.text_input("Company Name")
            mission = st.text_area("Mission Statement")
            description = st.text_area("Description")
            budget = st.number_input("Monthly Budget ($)", min_value=0.0, value=10000.0, step=100.0)
            
            if st.form_submit_button("Create Company"):
                result = create_company(name, mission, description, budget)
                if result:
                    st.success(f"✅ Company '{name}' created!")
                    st.rerun()
                else:
                    st.error("❌ Failed to create company")
    
    if company_id:
        with st.expander("👤 Create Agent"):
            with st.form("create_agent_form"):
                agent_name = st.text_input("Agent Name")
                role = st.selectbox("Role", ["CEO", "CTO", "Developer", "Designer", "Product Manager", "Marketing Manager"])
                agent_desc = st.text_area("Description")
                provider = st.selectbox("LLM Provider", ["openai", "anthropic"])
                
                if provider == "openai":
                    model = st.selectbox("Model", ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"])
                else:
                    model = st.selectbox("Model", ["claude-3-opus-20240229", "claude-3-sonnet-20240229", "claude-3-haiku-20240307"])
                
                system_prompt = st.text_area("System Prompt", value=f"You are a {role}. Complete tasks efficiently.")
                agent_budget = st.number_input("Monthly Budget ($)", min_value=0.0, value=1000.0, step=100.0)
                
                if st.form_submit_button("Create Agent"):
                    result = create_agent(company_id, agent_name, role, agent_desc, provider, model, system_prompt, agent_budget)
                    if result:
                        st.success(f"✅ Agent '{agent_name}' created!")
                        st.rerun()
                    else:
                        st.error("❌ Failed to create agent")
        
        with st.expander("📋 Create Task"):
            with st.form("create_task_form"):
                task_title = st.text_input("Task Title")
                task_desc = st.text_area("Task Description")
                
                if st.form_submit_button("Create Task"):
                    result = create_task(company_id, task_title, task_desc)
                    if result:
                        st.success(f"✅ Task '{task_title}' created!")
                        st.rerun()
                    else:
                        st.error("❌ Failed to create task")

# Main Content
if company_id:
    stats = get_company_stats(company_id)
    
    if stats:
        # Header with company info
        col1, col2 = st.columns([3, 1])
        with col1:
            st.header(f"🏢 {stats['company_name']}")
            st.markdown(f"**Mission:** {stats['mission']}")
        with col2:
            if st.button("🔄 Refresh Data"):
                st.rerun()
        
        st.divider()
        
        # Metrics Row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="👥 Active Agents",
                value=f"{stats['active_agents']}/{stats['total_agents']}",
                delta=f"{stats['active_agents']} active"
            )
        
        with col2:
            st.metric(
                label="✅ Tasks Completed",
                value=stats['completed_tasks'],
                delta=f"{stats['total_tasks']} total"
            )
        
        with col3:
            st.metric(
                label="💰 Budget Used",
                value=f"${stats['budget_used']:.2f}",
                delta=f"-${stats['budget_used']:.2f}"
            )
        
        with col4:
            budget_remaining = stats['budget_remaining']
            st.metric(
                label="💵 Budget Remaining",
                value=f"${budget_remaining:.2f}",
                delta=f"{(budget_remaining/stats['budget_monthly']*100):.1f}% left"
            )
        
        st.divider()
        
        # Budget Progress Bar
        st.subheader("📊 Budget Usage")
        budget_percentage = (stats['budget_used'] / stats['budget_monthly']) * 100
        st.progress(min(budget_percentage / 100, 1.0))
        st.caption(f"{budget_percentage:.1f}% of ${stats['budget_monthly']:.2f} monthly budget used")
        
        st.divider()
        
        # Two Column Layout
        col1, col2 = st.columns(2)
        
        # Agents Section
        with col1:
            st.subheader("👥 Team Members")
            agents = get_agents(company_id)
            
            if agents:
                for agent in agents:
                    status_color = "🟢" if agent['status'] == 'active' else "🔴"
                    budget_pct = (agent['budget_used'] / agent['budget_monthly'] * 100) if agent['budget_monthly'] > 0 else 0
                    
                    with st.container():
                        st.markdown(f"""
                        <div class="agent-card">
                            <h4>{status_color} {agent['name']}</h4>
                            <p><strong>Role:</strong> {agent['role']}</p>
                            <p><strong>Model:</strong> {agent['provider']} / {agent['model']}</p>
                            <p><strong>Budget:</strong> ${agent['budget_used']:.2f} / ${agent['budget_monthly']:.2f} ({budget_pct:.1f}%)</p>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.info("No agents yet. Create one using the sidebar!")
        
        # Tasks Section
        with col2:
            st.subheader("📋 Tasks")
            tasks = get_tasks(company_id)
            
            if tasks:
                # Filter options
                status_filter = st.selectbox("Filter by Status", ["All", "open", "assigned", "in_progress", "completed", "blocked"])
                
                filtered_tasks = tasks if status_filter == "All" else [t for t in tasks if t['status'] == status_filter]
                
                for task in filtered_tasks:
                    status_emoji = {
                        'open': '⚪',
                        'assigned': '🔵',
                        'in_progress': '🟡',
                        'completed': '🟢',
                        'blocked': '🔴'
                    }.get(task['status'], '⚪')
                    
                    with st.container():
                        st.markdown(f"""
                        <div class="task-card">
                            <h4>{status_emoji} {task['title']}</h4>
                            <p><strong>Status:</strong> {task['status']}</p>
                            <p><strong>Description:</strong> {task['description']}</p>
                            <p><strong>Cost:</strong> ${task['cost']:.4f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Assign task if not assigned
                        if task['status'] == 'open' and agents:
                            agent_names = {a['id']: a['name'] for a in agents}
                            selected_agent = st.selectbox(
                                f"Assign to agent",
                                options=list(agent_names.keys()),
                                format_func=lambda x: agent_names[x],
                                key=f"assign_{task['id']}"
                            )
                            
                            if st.button(f"Assign Task", key=f"btn_{task['id']}"):
                                if assign_task(task['id'], selected_agent):
                                    st.success("✅ Task assigned!")
                                    time.sleep(1)
                                    st.rerun()
                                else:
                                    st.error("❌ Failed to assign task")
            else:
                st.info("No tasks yet. Create one using the sidebar!")
        
        st.divider()
        
        # Agent Performance Table
        st.subheader("📈 Agent Performance")
        if agents:
            agent_data = []
            for agent in agents:
                agent_data.append({
                    "Name": agent['name'],
                    "Role": agent['role'],
                    "Status": agent['status'],
                    "Budget Used": f"${agent['budget_used']:.2f}",
                    "Budget Limit": f"${agent['budget_monthly']:.2f}",
                    "Usage %": f"{(agent['budget_used']/agent['budget_monthly']*100):.1f}%" if agent['budget_monthly'] > 0 else "0%"
                })
            
            df = pd.DataFrame(agent_data)
            st.dataframe(df, use_container_width=True)
        
        # Task Statistics
        st.subheader("📊 Task Statistics")
        if tasks:
            task_stats = {
                "Open": len([t for t in tasks if t['status'] == 'open']),
                "Assigned": len([t for t in tasks if t['status'] == 'assigned']),
                "In Progress": len([t for t in tasks if t['status'] == 'in_progress']),
                "Completed": len([t for t in tasks if t['status'] == 'completed']),
                "Blocked": len([t for t in tasks if t['status'] == 'blocked'])
            }
            
            col1, col2, col3, col4, col5 = st.columns(5)
            cols = [col1, col2, col3, col4, col5]
            
            for i, (status, count) in enumerate(task_stats.items()):
                with cols[i]:
                    st.metric(status, count)

else:
    st.info("👈 Please select or create a company from the sidebar to get started!")
    
    st.markdown("""
    ## Welcome to Paperclip CrewAI! 🚀
    
    **Autonomous AI Company Management System**
    
    ### Features:
    - 🏢 **Multi-Company Management** - Create and manage multiple AI companies
    - 👥 **Agent Orchestration** - Build teams with different roles (CEO, CTO, Developers, etc.)
    - 📋 **Task Management** - Create, assign, and track tasks
    - 💰 **Budget Control** - Per-agent and company-level budget tracking
    - 🤖 **Multiple LLM Support** - OpenAI and Anthropic models
    - 📊 **Real-time Monitoring** - Live statistics and performance metrics
    
    ### Getting Started:
    1. Create a company using the sidebar
    2. Add agents to your team
    3. Create tasks and assign them to agents
    4. Monitor progress and budget usage
    
    ### API Documentation:
    Visit [http://localhost:3100/docs](http://localhost:3100/docs) for full API documentation.
    """)

# Footer
st.divider()
st.caption("📎 Paperclip CrewAI - Built with FastAPI, CrewAI, and Streamlit")
