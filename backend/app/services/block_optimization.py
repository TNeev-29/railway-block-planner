from datetime import datetime, timedelta
from typing import Any, Dict, List

class BlockOptimizer:
    def __init__(self, maintenance_data, corridor_data):
        self.maintenance_data = maintenance_data
        self.corridor_data = corridor_data

    def prioritize_tasks(self):
        # Prioritize maintenance tasks based on criticality and urgency
        prioritized_tasks = sorted(self.maintenance_data, key=lambda x: (x['criticality'], x['urgency']), reverse=True)
        return prioritized_tasks

    def optimize_schedule(self):
        prioritized_tasks = self.prioritize_tasks()
        optimized_schedule = []
        current_time = datetime.now()

        for task in prioritized_tasks:
            task_duration = task['duration']
            block_start_time = self.find_available_block(current_time, task_duration)

            if block_start_time:
                optimized_schedule.append({
                    'task_id': task['id'],
                    'start_time': block_start_time,
                    'end_time': block_start_time + timedelta(hours=task_duration),
                    'corridor': task['corridor']
                })
                current_time = block_start_time + timedelta(hours=task_duration)

        return optimized_schedule

    def find_available_block(self, start_time, duration):
        # Check corridor availability and find a suitable block
        for corridor in self.corridor_data:
            if corridor['available_from'] <= start_time and corridor['available_until'] >= start_time + timedelta(hours=duration):
                return start_time
        return None


def optimize_schedule(tasks: List[Dict[str, Any]], corridor_availability: Any) -> List[Dict[str, Any]]:
    if isinstance(corridor_availability, dict):
        capacity = corridor_availability.get('available_blocks', len(tasks))
        return tasks[:capacity]
    windows = {window.get('corridor', window.get('id')): window for window in corridor_availability}
    cursors = {}
    scheduled: List[Dict[str, Any]] = []
    ranked_tasks = sorted(tasks, key=lambda item: (item.get('criticality', 0) * 2 + item.get('urgency', 0)), reverse=True)
    for task in ranked_tasks:
        corridor = task.get('corridor')
        window = windows.get(corridor)
        if not window:
            continue
        window_start = datetime.fromisoformat(window.get('available_from') or window['start_time'])
        window_end = datetime.fromisoformat(window.get('available_until') or window['end_time'])
        start = max(window_start, cursors.get(corridor, window_start))
        duration = timedelta(hours=float(task.get('duration', 1)))
        if duration <= timedelta(0) or start + duration > window_end:
            continue
        end = start + duration
        scheduled.append({'task_id': task.get('task_id', task.get('id')), 'start_time': start.isoformat(), 'end_time': end.isoformat(), 'corridor': corridor})
        cursors[corridor] = end
    return scheduled


def optimize_block_schedule(maintenance_tasks: List[Dict[str, Any]], corridor_availability: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    start = datetime.fromisoformat(corridor_availability[0]['start_time'])
    schedule = []
    for task in maintenance_tasks:
        end = start + timedelta(hours=task.get('duration', 1))
        schedule.append({'task_id': task['task_id'], 'start_time': start.isoformat(), 'end_time': end.isoformat()})
        start = end
    return schedule

# Example usage
# maintenance_data = [
#     {'id': 1, 'criticality': 5, 'urgency': 3, 'duration': 2, 'corridor': 'A'},
#     {'id': 2, 'criticality': 3, 'urgency': 5, 'duration': 1, 'corridor': 'B'},
# ]
# corridor_data = [
#     {'corridor': 'A', 'available_from': datetime.now(), 'available_until': datetime.now() + timedelta(hours=10)},
#     {'corridor': 'B', 'available_from': datetime.now() + timedelta(hours=1), 'available_until': datetime.now() + timedelta(hours=8)},
# ]
# optimizer = BlockOptimizer(maintenance_data, corridor_data)
# schedule = optimizer.optimize_schedule()
# print(schedule)