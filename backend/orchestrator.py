from sqlalchemy.orm import Session
from models import Agent, Task, Company, Execution, TaskStatus
from cost_tracker import calculate_cost
from datetime import datetime
import time

def execute_task(db: Session, task_id: str) -> dict:
    """Execute a task (simplified without CrewAI for testing)"""
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task or not task.assigned_agent_id:
        return {"success": False, "error": "Task not found or not assigned"}
    
    agent = db.query(Agent).filter(Agent.id == task.assigned_agent_id).first()
    company = db.query(Company).filter(Company.id == task.company_id).first()
    
    if not agent or not company:
        return {"success": False, "error": "Agent or company not found"}
    
    # Check budget
    if company.budget_used >= company.budget_monthly:
        return {"success": False, "error": "Company budget exceeded"}
    
    if agent.budget_used >= agent.budget_monthly:
        return {"success": False, "error": "Agent budget exceeded"}
    
    # Update task status
    task.status = TaskStatus.in_progress
    db.commit()
    
    try:
        # Simulate task execution
        start_time = datetime.utcnow()
        time.sleep(0.1)  # Simulate work
        
        # Mock result
        result = f"Task '{task.title}' completed by {agent.name}. Description: {task.description}"
        
        # Estimate tokens and cost
        input_tokens = len(task.description) // 4
        output_tokens = len(result) // 4
        cost = calculate_cost(agent.provider, agent.model, input_tokens, output_tokens)
        
        end_time = datetime.utcnow()
        duration = (end_time - start_time).total_seconds()
        
        # Update task
        task.status = TaskStatus.completed
        task.result = result
        task.cost = cost
        task.completed_at = datetime.utcnow()
        
        # Update budgets
        agent.budget_used += cost
        company.budget_used += cost
        
        # Log execution
        execution = Execution(
            task_id=task.id,
            agent_id=agent.id,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cost=cost,
            duration_seconds=duration,
            success=True
        )
        db.add(execution)
        db.commit()
        
        return {
            "success": True,
            "result": result,
            "cost": cost,
            "duration": duration
        }
        
    except Exception as e:
        task.status = TaskStatus.blocked
        db.commit()
        
        execution = Execution(
            task_id=task.id,
            agent_id=agent.id,
            success=False,
            error_message=str(e)
        )
        db.add(execution)
        db.commit()
        
        return {"success": False, "error": str(e)}

def execute_company_tasks(db: Session, company_id: str, max_tasks: int = 5) -> list:
    """Execute pending tasks for a company"""
    tasks = db.query(Task).filter(
        Task.company_id == company_id,
        Task.status == TaskStatus.assigned
    ).limit(max_tasks).all()
    
    results = []
    for task in tasks:
        result = execute_task(db, task.id)
        results.append({"task_id": task.id, "result": result})
    
    return results
