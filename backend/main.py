from fastapi import FastAPI, Depends, HTTPException, WebSocket, WebSocketDisconnect, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import logging
import json
import os
from dotenv import load_dotenv

from models import Base, Company, Agent, Task, Goal, AuditLog, Execution, AgentStatus, TaskStatus, EventType, init_db
from schemas import *
from orchestrator import execute_task, execute_company_tasks

load_dotenv()

# Initialize database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./paperclip.db")
engine = init_db(DATABASE_URL)

from sqlalchemy.orm import sessionmaker
SessionLocal = sessionmaker(bind=engine)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FastAPI app
app = FastAPI(
    title="Paperclip CrewAI Clone",
    description="Open-source orchestration for autonomous AI companies",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# WebSocket connections
active_connections: dict = {}

# ============ HEALTH CHECK ============
@app.get("/health")
def health():
    return {"status": "ok", "service": "paperclip-crewai"}

# ============ COMPANIES ============
@app.post("/api/companies", response_model=CompanyResponse)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    db_company = Company(**company.dict())
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    
    audit = AuditLog(
        company_id=db_company.id,
        event_type=EventType.company_created,
        description=f"Company {company.name} created"
    )
    db.add(audit)
    db.commit()
    
    return db_company

@app.get("/api/companies", response_model=List[CompanyResponse])
def list_companies(db: Session = Depends(get_db)):
    return db.query(Company).all()

@app.get("/api/companies/{company_id}", response_model=CompanyResponse)
def get_company(company_id: str, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

# ============ AGENTS ============
@app.post("/api/companies/{company_id}/agents", response_model=AgentResponse)
def create_agent(company_id: str, agent: AgentCreate, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    db_agent = Agent(company_id=company_id, **agent.dict())
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    
    audit = AuditLog(
        company_id=company_id,
        agent_id=db_agent.id,
        event_type=EventType.agent_created,
        description=f"Agent {agent.name} created with role {agent.role}"
    )
    db.add(audit)
    db.commit()
    
    return db_agent

@app.get("/api/companies/{company_id}/agents", response_model=List[AgentResponse])
def list_agents(company_id: str, db: Session = Depends(get_db)):
    return db.query(Agent).filter(Agent.company_id == company_id).all()

@app.get("/api/agents/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: str, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

# ============ TASKS ============
@app.post("/api/companies/{company_id}/tasks", response_model=TaskResponse)
def create_task(company_id: str, task: TaskCreate, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    db_task = Task(company_id=company_id, **task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    audit = AuditLog(
        company_id=company_id,
        event_type=EventType.task_created,
        description=f"Task '{task.title}' created"
    )
    db.add(audit)
    db.commit()
    
    return db_task

@app.get("/api/companies/{company_id}/tasks", response_model=List[TaskResponse])
def list_tasks(company_id: str, db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.company_id == company_id).all()

@app.post("/api/tasks/{task_id}/assign")
def assign_task(task_id: str, assign: TaskAssign, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    agent = db.query(Agent).filter(Agent.id == assign.agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    task.assigned_agent_id = assign.agent_id
    task.status = TaskStatus.assigned
    db.commit()
    
    audit = AuditLog(
        company_id=task.company_id,
        agent_id=assign.agent_id,
        event_type=EventType.task_assigned,
        description=f"Task '{task.title}' assigned to {agent.name}"
    )
    db.add(audit)
    db.commit()
    
    background_tasks.add_task(execute_task_background, task_id)
    
    return {"status": "assigned", "task_id": task_id}

def execute_task_background(task_id: str):
    db = SessionLocal()
    try:
        result = execute_task(db, task_id)
        logger.info(f"Task {task_id} execution result: {result}")
    finally:
        db.close()

@app.post("/api/tasks/{task_id}/execute")
def execute_task_now(task_id: str, db: Session = Depends(get_db)):
    result = execute_task(db, task_id)
    return result

# ============ GOALS ============
@app.post("/api/companies/{company_id}/goals", response_model=GoalResponse)
def create_goal(company_id: str, goal: GoalCreate, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    db_goal = Goal(company_id=company_id, **goal.dict())
    db.add(db_goal)
    db.commit()
    db.refresh(db_goal)
    
    return db_goal

@app.get("/api/companies/{company_id}/goals", response_model=List[GoalResponse])
def list_goals(company_id: str, db: Session = Depends(get_db)):
    return db.query(Goal).filter(Goal.company_id == company_id).all()

# ============ STATS ============
@app.get("/api/stats/{company_id}")
def get_stats(company_id: str, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    agents = db.query(Agent).filter(Agent.company_id == company_id).all()
    tasks = db.query(Task).filter(Task.company_id == company_id).all()
    executions = db.query(Execution).join(Task).filter(Task.company_id == company_id).all()
    
    completed_tasks = [t for t in tasks if t.status == TaskStatus.completed]
    in_progress_tasks = [t for t in tasks if t.status == TaskStatus.in_progress]
    
    total_cost = sum(t.cost for t in tasks)
    avg_cost = total_cost / len(completed_tasks) if completed_tasks else 0
    
    return {
        "company_id": company_id,
        "company_name": company.name,
        "mission": company.mission,
        "total_agents": len(agents),
        "active_agents": len([a for a in agents if a.status == AgentStatus.active]),
        "total_tasks": len(tasks),
        "completed_tasks": len(completed_tasks),
        "in_progress_tasks": len(in_progress_tasks),
        "budget_monthly": company.budget_monthly,
        "budget_used": company.budget_used,
        "budget_remaining": company.budget_monthly - company.budget_used,
        "total_executions": len(executions),
        "avg_task_cost": avg_cost,
        "agents": [
            {
                "id": a.id,
                "name": a.name,
                "role": a.role,
                "status": a.status.value,
                "budget_used": a.budget_used,
                "budget_monthly": a.budget_monthly,
            }
            for a in agents
        ]
    }

# ============ WEBSOCKET ============
@app.websocket("/ws/{company_id}")
async def websocket_endpoint(websocket: WebSocket, company_id: str):
    await websocket.accept()
    active_connections[company_id] = websocket
    
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Message received: {data}")
    except WebSocketDisconnect:
        del active_connections[company_id]

# ============ SCHEDULER ============
scheduler = BackgroundScheduler()

def heartbeat_job(company_id: str):
    logger.info(f"Running heartbeat for company {company_id}")
    db = SessionLocal()
    try:
        results = execute_company_tasks(db, company_id, max_tasks=3)
        logger.info(f"Executed {len(results)} tasks for company {company_id}")
    except Exception as e:
        logger.error(f"Error in heartbeat: {e}")
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    scheduler.start()
    db = SessionLocal()
    try:
        companies = db.query(Company).all()
        for company in companies:
            scheduler.add_job(
                heartbeat_job,
                'interval',
                minutes=5,
                args=[company.id],
                id=f"heartbeat_{company.id}",
                replace_existing=True
            )
            logger.info(f"Scheduled heartbeat for company {company.id}")
    finally:
        db.close()
    logger.info("Scheduler started")

@app.on_event("shutdown")
def shutdown_event():
    scheduler.shutdown()
    logger.info("Scheduler stopped")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3100)
