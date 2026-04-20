from apscheduler.schedulers.background import BackgroundScheduler
from sqlalchemy.orm import Session
from models import Company, Agent, AgentStatus
from orchestrator import execute_company_tasks
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()

def heartbeat_job(db_session_factory, company_id: str):
    """Execute pending tasks for a company"""
    db = db_session_factory()
    try:
        logger.info(f"Running heartbeat for company {company_id}")
        results = execute_company_tasks(db, company_id, max_tasks=3)
        logger.info(f"Executed {len(results)} tasks for company {company_id}")
    except Exception as e:
        logger.error(f"Error in heartbeat for company {company_id}: {e}")
    finally:
        db.close()

def start_scheduler(db_session_factory):
    """Start the scheduler for all active companies"""
    db = db_session_factory()
    try:
        companies = db.query(Company).all()
        for company in companies:
            # Check if company has active agents
            active_agents = db.query(Agent).filter(
                Agent.company_id == company.id,
                Agent.status == AgentStatus.active
            ).count()
            
            if active_agents > 0:
                # Schedule heartbeat every 5 minutes
                scheduler.add_job(
                    heartbeat_job,
                    'interval',
                    minutes=5,
                    args=[db_session_factory, company.id],
                    id=f"heartbeat_{company.id}",
                    replace_existing=True
                )
                logger.info(f"Scheduled heartbeat for company {company.id}")
    finally:
        db.close()
    
    scheduler.start()
    logger.info("Scheduler started")

def stop_scheduler():
    """Stop the scheduler"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")

def add_company_heartbeat(db_session_factory, company_id: str):
    """Add heartbeat job for a specific company"""
    scheduler.add_job(
        heartbeat_job,
        'interval',
        minutes=5,
        args=[db_session_factory, company_id],
        id=f"heartbeat_{company_id}",
        replace_existing=True
    )
    logger.info(f"Added heartbeat for company {company_id}")
