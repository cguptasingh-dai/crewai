from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from models import AgentStatus, TaskStatus, EventType

class CompanyCreate(BaseModel):
    name: str
    mission: str
    description: str
    budget_monthly: float = Field(gt=0)

class CompanyResponse(BaseModel):
    id: str
    name: str
    mission: str
    description: str
    budget_monthly: float
    budget_used: float
    created_at: datetime
    
    class Config:
        from_attributes = True

class AgentCreate(BaseModel):
    name: str
    role: str
    description: str
    provider: str = "openai"
    model: str = "gpt-4"
    system_prompt: str
    budget_monthly: float = Field(gt=0)
    manager_id: Optional[str] = None

class AgentResponse(BaseModel):
    id: str
    company_id: str
    name: str
    role: str
    description: str
    provider: str
    model: str
    budget_monthly: float
    budget_used: float
    status: AgentStatus
    created_at: datetime
    
    class Config:
        from_attributes = True

class TaskCreate(BaseModel):
    title: str
    description: str
    priority: int = 0
    parent_task_id: Optional[str] = None

class TaskResponse(BaseModel):
    id: str
    company_id: str
    title: str
    description: str
    assigned_agent_id: Optional[str]
    status: TaskStatus
    result: Optional[str]
    cost: float
    priority: int
    created_at: datetime
    completed_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class TaskAssign(BaseModel):
    agent_id: str

class TaskExecute(BaseModel):
    task_id: str

class GoalCreate(BaseModel):
    title: str
    description: str
    target_date: Optional[datetime] = None

class GoalResponse(BaseModel):
    id: str
    company_id: str
    title: str
    description: str
    target_date: Optional[datetime]
    completed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class StatsResponse(BaseModel):
    company: CompanyResponse
    total_agents: int
    active_agents: int
    total_tasks: int
    completed_tasks: int
    in_progress_tasks: int
    budget_used: float
    budget_remaining: float
    total_executions: int
    avg_task_cost: float
