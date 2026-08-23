from typing import Any, Dict, List

class MaintenanceTask:
    def __init__(self, task_id: str, criticality: int, urgency: int, impact: int):
        self.task_id = task_id
        self.criticality = criticality
        self.urgency = urgency
        self.impact = impact

    def priority_score(self) -> int:
        return self.criticality + self.urgency + self.impact

def prioritize_tasks(tasks: List[Any]) -> List[Any]:
    if isinstance(tasks, dict):
        tasks = tasks.get('defects', []) + tasks.get('overdue_tasks', [])

    def score(task: Any) -> int:
        if isinstance(task, dict):
            return int(task.get('criticality', 0)) * 2 + int(task.get('urgency', 0)) + int(task.get('impact', 0))
        return task.priority_score()

    return sorted(tasks, key=score, reverse=True)

def generate_prioritized_schedule(tasks: List[MaintenanceTask]) -> Dict[str, List[MaintenanceTask]]:
    prioritized_tasks = prioritize_tasks(tasks)
    schedule = {}
    
    for task in prioritized_tasks:
        schedule[task.task_id] = task
    
    return schedule