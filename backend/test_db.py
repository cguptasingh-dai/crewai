"""Test database operations directly"""
from sqlalchemy.orm import sessionmaker
from models import init_db, Company, Agent, Task, AgentStatus, TaskStatus
from datetime import datetime

print("=" * 60)
print("Testing Database Operations")
print("=" * 60)

# Initialize database
engine = init_db("sqlite:///test_operations.db")
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

try:
    # Test 1: Create Company
    print("\n[1/5] Creating company...")
    company = Company(
        name="Test AI Startup",
        mission="Build amazing AI products",
        description="A test company",
        budget_monthly=10000.0
    )
    db.add(company)
    db.commit()
    db.refresh(company)
    print(f"[OK] Company created: {company.name} (ID: {company.id})")

    # Test 2: Create CEO Agent
    print("\n[2/5] Creating CEO agent...")
    ceo = Agent(
        company_id=company.id,
        name="Alice (CEO)",
        role="CEO",
        description="Chief Executive Officer",
        provider="openai",
        model="gpt-4",
        system_prompt="You are a CEO",
        budget_monthly=2000.0,
        status=AgentStatus.active
    )
    db.add(ceo)
    db.commit()
    db.refresh(ceo)
    print(f"[OK] Agent created: {ceo.name} (ID: {ceo.id})")

    # Test 3: Create Developer Agent
    print("\n[3/5] Creating developer agent...")
    dev = Agent(
        company_id=company.id,
        name="Bob (Developer)",
        role="Developer",
        description="Full-stack developer",
        provider="anthropic",
        model="claude-3-sonnet-20240229",
        system_prompt="You are a developer",
        budget_monthly=1500.0,
        status=AgentStatus.active
    )
    db.add(dev)
    db.commit()
    db.refresh(dev)
    print(f"[OK] Agent created: {dev.name} (ID: {dev.id})")

    # Test 4: Create Tasks
    print("\n[4/5] Creating tasks...")
    task1 = Task(
        company_id=company.id,
        title="Define Product Roadmap",
        description="Create a detailed product roadmap for Q1",
        status=TaskStatus.open
    )
    task2 = Task(
        company_id=company.id,
        title="Build Landing Page",
        description="Create a responsive landing page with React",
        status=TaskStatus.open
    )
    db.add(task1)
    db.add(task2)
    db.commit()
    db.refresh(task1)
    db.refresh(task2)
    print(f"[OK] Task 1 created: {task1.title}")
    print(f"[OK] Task 2 created: {task2.title}")

    # Test 5: Assign Tasks
    print("\n[5/5] Assigning tasks...")
    task1.assigned_agent_id = ceo.id
    task1.status = TaskStatus.assigned
    task2.assigned_agent_id = dev.id
    task2.status = TaskStatus.assigned
    db.commit()
    print(f"[OK] Task 1 assigned to {ceo.name}")
    print(f"[OK] Task 2 assigned to {dev.name}")

    # Summary
    print("\n" + "=" * 60)
    print("Database Operations Summary")
    print("=" * 60)
    
    companies = db.query(Company).count()
    agents = db.query(Agent).count()
    tasks = db.query(Task).count()
    
    print(f"Total Companies: {companies}")
    print(f"Total Agents: {agents}")
    print(f"Total Tasks: {tasks}")
    print(f"Active Agents: {db.query(Agent).filter(Agent.status == AgentStatus.active).count()}")
    print(f"Assigned Tasks: {db.query(Task).filter(Task.status == TaskStatus.assigned).count()}")
    
    print("\n[SUCCESS] All database operations completed!")
    print(f"\nCompany ID for API testing: {company.id}")

finally:
    db.close()
    engine.dispose()

print("\n" + "=" * 60)
print("Next Steps:")
print("=" * 60)
print("1. Start server: python main.py")
print("2. Test API: python test_api.py")
print("3. View docs: http://localhost:3100/docs")
