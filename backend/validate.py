#!/usr/bin/env python
"""Quick validation script to test all components"""

print("=" * 60)
print("Paperclip CrewAI - Component Validation")
print("=" * 60)

# Test 1: Import models
print("\n[1/6] Testing models...")
try:
    from models import Base, Company, Agent, Task, Goal, AuditLog, Execution
    from models import AgentStatus, TaskStatus, EventType, init_db
    print("[OK] Models imported successfully")
except Exception as e:
    print(f"[FAIL] Models import failed: {e}")
    exit(1)

# Test 2: Import schemas
print("\n[2/6] Testing schemas...")
try:
    from schemas import CompanyCreate, AgentCreate, TaskCreate, GoalCreate
    print("[OK] Schemas imported successfully")
except Exception as e:
    print(f"[FAIL] Schemas import failed: {e}")
    exit(1)

# Test 3: Import cost tracker
print("\n[3/6] Testing cost tracker...")
try:
    from cost_tracker import calculate_cost, check_budget, estimate_cost
    cost = calculate_cost("openai", "gpt-4", 1000, 500)
    print(f"[OK] Cost tracker working (test cost: ${cost:.6f})")
except Exception as e:
    print(f"[FAIL] Cost tracker failed: {e}")
    exit(1)

# Test 4: Import orchestrator
print("\n[4/6] Testing orchestrator...")
try:
    from orchestrator import execute_task, execute_company_tasks
    print("[OK] Orchestrator imported successfully")
except Exception as e:
    print(f"[FAIL] Orchestrator import failed: {e}")
    exit(1)

# Test 5: Initialize database
print("\n[5/6] Testing database initialization...")
try:
    import os
    db_path = "test_paperclip.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    engine = init_db(f"sqlite:///{db_path}")
    print("[OK] Database initialized successfully")
    
    # Clean up
    engine.dispose()
    import time
    time.sleep(0.1)
    if os.path.exists(db_path):
        os.remove(db_path)
except Exception as e:
    print(f"[FAIL] Database initialization failed: {e}")
    exit(1)

# Test 6: Import main app
print("\n[6/6] Testing FastAPI app...")
try:
    from main import app
    print("[OK] FastAPI app imported successfully")
except Exception as e:
    print(f"[FAIL] FastAPI app import failed: {e}")
    exit(1)

print("\n" + "=" * 60)
print("SUCCESS: All components validated!")
print("=" * 60)
print("\nYou can now:")
print("1. Start server: python main.py")
print("2. Run tests: python test_api.py")
print("3. View docs: http://localhost:3100/docs")
