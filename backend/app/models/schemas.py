from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class MaintenanceTask(BaseModel):
    task_id: str
    description: str
    criticality: int
    urgency: int
    scheduled_start: datetime
    scheduled_end: datetime
    status: str

class BlockSchedule(BaseModel):
    block_id: str
    maintenance_tasks: List[MaintenanceTask]
    scheduled_start: datetime
    scheduled_end: datetime
    total_downtime: Optional[float] = None

class CorridorAvailability(BaseModel):
    corridor_id: str
    available_blocks: List[BlockSchedule]
    forecasted_goods_trains: List[str]  # List of goods train IDs expected during the period

class Defect(BaseModel):
    defect_id: str
    description: str
    severity: int
    reported_date: datetime
    resolution_date: Optional[datetime] = None
    status: str

class OverdueMaintenance(BaseModel):
    task_id: str
    description: str
    overdue_since: datetime
    criticality: int
    urgency: int