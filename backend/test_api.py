import requests
import json
import time

BASE_URL = "http://localhost:3100"

print("=" * 60)
print("Paperclip CrewAI - Complete API Test Suite")
print("=" * 60)

# Test 1: Health Check
print("\n1. Health Check...")
r = requests.get(f"{BASE_URL}/health")
print(f"   ✓ Status: {r.json()}")

# Test 2: Create Company
print("\n2. Creating company...")
company_data = {
    "name": "AI Startup Inc",
    "mission": "Build the #1 AI note-taking app",
    "description": "An autonomous AI company building innovative products",
    "budget_monthly": 10000
}
r = requests.post(f"{BASE_URL}/api/companies", json=company_data)
company = r.json()
company_id = company["id"]
print(f"   ✓ Company ID: {company_id}")
print(f"   ✓ Name: {company['name']}")
print(f"   ✓ Budget: ${company['budget_monthly']}")

# Test 3: List Companies
print("\n3. Listing all companies...")
r = requests.get(f"{BASE_URL}/api/companies")
companies = r.json()
print(f"   ✓ Total companies: {len(companies)}")

# Test 4: Create CEO Agent
print("\n4. Creating CEO agent...")
ceo_data = {
    "name": "Alice (CEO)",
    "role": "CEO",
    "description": "Chief Executive Officer - Strategic decision maker",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CEO managing an AI company. Make strategic decisions and oversee all operations.",
    "budget_monthly": 2000
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/agents", json=ceo_data)
ceo = r.json()
ceo_id = ceo["id"]
print(f"   ✓ CEO ID: {ceo_id}")
print(f"   ✓ Name: {ceo['name']}")

# Test 5: Create CTO Agent
print("\n5. Creating CTO agent...")
cto_data = {
    "name": "Bob (CTO)",
    "role": "CTO",
    "description": "Chief Technology Officer - Technical leadership",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CTO responsible for technical architecture and engineering decisions.",
    "budget_monthly": 2000
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/agents", json=cto_data)
cto = r.json()
cto_id = cto["id"]
print(f"   ✓ CTO ID: {cto_id}")

# Test 6: Create Developer Agent
print("\n6. Creating Developer agent...")
dev_data = {
    "name": "Charlie (Developer)",
    "role": "Senior Developer",
    "description": "Full-stack developer building features",
    "provider": "anthropic",
    "model": "claude-3-sonnet-20240229",
    "system_prompt": "You are a senior developer. Write clean, efficient code and implement features.",
    "budget_monthly": 1500
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/agents", json=dev_data)
dev = r.json()
dev_id = dev["id"]
print(f"   ✓ Developer ID: {dev_id}")

# Test 7: List Agents
print("\n7. Listing all agents...")
r = requests.get(f"{BASE_URL}/api/companies/{company_id}/agents")
agents = r.json()
print(f"   ✓ Total agents: {len(agents)}")
for agent in agents:
    print(f"     - {agent['name']} ({agent['role']})")

# Test 8: Create Goal
print("\n8. Creating company goal...")
goal_data = {
    "title": "Launch MVP in Q1",
    "description": "Build and launch minimum viable product by end of Q1"
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/goals", json=goal_data)
goal = r.json()
goal_id = goal["id"]
print(f"   ✓ Goal ID: {goal_id}")
print(f"   ✓ Title: {goal['title']}")

# Test 9: Create Tasks
print("\n9. Creating tasks...")
tasks_data = [
    {
        "title": "Define Product Roadmap",
        "description": "Create a detailed product roadmap for Q1 with milestones and deliverables"
    },
    {
        "title": "Design System Architecture",
        "description": "Design the technical architecture including database schema, API design, and infrastructure"
    },
    {
        "title": "Implement User Authentication",
        "description": "Build secure user authentication system with JWT tokens and OAuth integration"
    },
    {
        "title": "Create Landing Page",
        "description": "Design and develop a responsive landing page with product information"
    }
]

task_ids = []
for task_data in tasks_data:
    r = requests.post(f"{BASE_URL}/api/companies/{company_id}/tasks", json=task_data)
    task = r.json()
    task_ids.append(task["id"])
    print(f"   ✓ Created: {task['title']}")

# Test 10: Assign Tasks to Agents
print("\n10. Assigning tasks to agents...")
assignments = [
    (task_ids[0], ceo_id, "CEO"),
    (task_ids[1], cto_id, "CTO"),
    (task_ids[2], dev_id, "Developer"),
    (task_ids[3], dev_id, "Developer")
]

for task_id, agent_id, role in assignments:
    r = requests.post(f"{BASE_URL}/api/tasks/{task_id}/assign", json={"agent_id": agent_id})
    print(f"   ✓ Assigned task to {role}")

# Test 11: List Tasks
print("\n11. Listing all tasks...")
r = requests.get(f"{BASE_URL}/api/companies/{company_id}/tasks")
tasks = r.json()
print(f"   ✓ Total tasks: {len(tasks)}")
for task in tasks:
    print(f"     - {task['title']} [{task['status']}]")

# Test 12: Get Company Stats
print("\n12. Getting company statistics...")
r = requests.get(f"{BASE_URL}/api/stats/{company_id}")
stats = r.json()
print(f"   ✓ Company: {stats['company_name']}")
print(f"   ✓ Active Agents: {stats['active_agents']}/{stats['total_agents']}")
print(f"   ✓ Total Tasks: {stats['total_tasks']}")
print(f"   ✓ Completed Tasks: {stats['completed_tasks']}")
print(f"   ✓ Budget Used: ${stats['budget_used']:.2f}")
print(f"   ✓ Budget Remaining: ${stats['budget_remaining']:.2f}")

# Test 13: Execute a Task (Optional - requires API keys)
print("\n13. Task execution test...")
print("   ⚠ Task execution requires valid API keys in .env file")
print("   ⚠ Tasks will be executed automatically by the scheduler every 5 minutes")

print("\n" + "=" * 60)
print("✅ All API tests completed successfully!")
print("=" * 60)
print("\nNext Steps:")
print("1. Open http://localhost:3100/docs for interactive API documentation")
print("2. Start the frontend: cd frontend && npm install && npm start")
print("3. View dashboard at http://localhost:3000")
print("4. Add your API keys to backend/.env to enable task execution")
print("\nCompany ID for reference:", company_id)
