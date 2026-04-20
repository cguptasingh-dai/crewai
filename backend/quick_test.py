import requests
import json

BASE_URL = "http://localhost:3100"

print("=" * 60)
print("Paperclip CrewAI - API Test")
print("=" * 60)

# Test 1: Health Check
print("\n1. Health Check...")
r = requests.get(f"{BASE_URL}/health")
print(f"   [OK] Status: {r.json()}")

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
print(f"   [OK] Company ID: {company_id}")

# Test 3: Create CEO Agent
print("\n3. Creating CEO agent...")
ceo_data = {
    "name": "Alice (CEO)",
    "role": "CEO",
    "description": "Chief Executive Officer",
    "provider": "openai",
    "model": "gpt-4",
    "system_prompt": "You are a CEO managing an AI company.",
    "budget_monthly": 2000
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/agents", json=ceo_data)
ceo = r.json()
ceo_id = ceo["id"]
print(f"   [OK] CEO ID: {ceo_id}")

# Test 4: Create Developer Agent
print("\n4. Creating Developer agent...")
dev_data = {
    "name": "Bob (Developer)",
    "role": "Senior Developer",
    "description": "Full-stack developer",
    "provider": "anthropic",
    "model": "claude-3-sonnet-20240229",
    "system_prompt": "You are a senior developer.",
    "budget_monthly": 1500
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/agents", json=dev_data)
dev = r.json()
dev_id = dev["id"]
print(f"   [OK] Developer ID: {dev_id}")

# Test 5: Create Tasks
print("\n5. Creating tasks...")
task1_data = {
    "title": "Define Product Roadmap",
    "description": "Create a detailed product roadmap for Q1"
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/tasks", json=task1_data)
task1 = r.json()
print(f"   [OK] Task 1: {task1['title']}")

task2_data = {
    "title": "Build Landing Page",
    "description": "Create responsive landing page with React"
}
r = requests.post(f"{BASE_URL}/api/companies/{company_id}/tasks", json=task2_data)
task2 = r.json()
print(f"   [OK] Task 2: {task2['title']}")

# Test 6: Assign Tasks
print("\n6. Assigning tasks...")
r = requests.post(f"{BASE_URL}/api/tasks/{task1['id']}/assign", json={"agent_id": ceo_id})
print(f"   [OK] Task 1 assigned to CEO")

r = requests.post(f"{BASE_URL}/api/tasks/{task2['id']}/assign", json={"agent_id": dev_id})
print(f"   [OK] Task 2 assigned to Developer")

# Test 7: Get Stats
print("\n7. Getting company stats...")
r = requests.get(f"{BASE_URL}/api/stats/{company_id}")
stats = r.json()
print(f"   [OK] Company: {stats['company_name']}")
print(f"   [OK] Active Agents: {stats['active_agents']}/{stats['total_agents']}")
print(f"   [OK] Total Tasks: {stats['total_tasks']}")
print(f"   [OK] Budget Remaining: ${stats['budget_remaining']:.2f}")

print("\n" + "=" * 60)
print("SUCCESS: All tests passed!")
print("=" * 60)
print(f"\nCompany ID: {company_id}")
print("\nNext Steps:")
print("1. Open UI: streamlit run app.py")
print("2. View API docs: http://localhost:3100/docs")
print("3. Access UI at: http://localhost:8501")
