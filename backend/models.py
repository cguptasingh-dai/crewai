from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime, Enum as SQLEnum, ForeignKey, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import enum
import uuid

Base = declarative_base()

class AgentStatus(str, enum.Enum):
    active = "active"
    paused = "paused"
    terminated = "terminated"

class TaskStatus(str, enum.Enum):
    open = "open"
    assigned = "assigned"
    in_progress = "in_progress"
    completed = "completed"
    blocked = "blocked"

class EventType(str, enum.Enum):
    company_created = "company_created"
    agent_created = "agent_created"
    task_created = "task_created"
    task_assigned = "task_assigned"
    task_completed = "task_completed"
    budget_updated = "budget_updated"

class Company(Base):
    __tablename__ = "companies"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    mission = Column(Text)
    description = Column(Text)
    budget_monthly = Column(Float, default=0)
    budget_used = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Agent(Base):
    __tablename__ = "agents"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    name = Column(String, nullable=False)
    role = Column(String)
    description = Column(Text)
    provider = Column(String, default="openai")
    model = Column(String, default="gpt-4")
    system_prompt = Column(Text)
    budget_monthly = Column(Float, default=0)
    budget_used = Column(Float, default=0)
    status = Column(SQLEnum(AgentStatus), default=AgentStatus.active)
    manager_id = Column(String, ForeignKey("agents.id"), nullable=True)
    tools_enabled = Column(Text, default="{}")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    assigned_agent_id = Column(String, ForeignKey("agents.id"), nullable=True)
    status = Column(SQLEnum(TaskStatus), default=TaskStatus.open)
    result = Column(Text, nullable=True)
    cost = Column(Float, default=0)
    priority = Column(Integer, default=0)
    parent_task_id = Column(String, ForeignKey("tasks.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Goal(Base):
    __tablename__ = "goals"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    target_date = Column(DateTime, nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    agent_id = Column(String, ForeignKey("agents.id"), nullable=True)
    event_type = Column(SQLEnum(EventType), nullable=False)
    description = Column(Text)
    meta_data = Column(Text, default="{}")
    created_at = Column(DateTime, default=datetime.utcnow)

class Execution(Base):
    __tablename__ = "executions"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    task_id = Column(String, ForeignKey("tasks.id"), nullable=False)
    agent_id = Column(String, ForeignKey("agents.id"), nullable=False)
    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    cost = Column(Float, default=0)
    duration_seconds = Column(Float, default=0)
    success = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

def init_db(database_url: str):
    engine = create_engine(database_url, connect_args={"check_same_thread": False} if "sqlite" in database_url else {})
    Base.metadata.create_all(bind=engine)
    return engine
