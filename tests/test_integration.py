import pytest
from backend.app.services.data_integration import integrate_data
from backend.app.services.prioritization import prioritize_tasks
from backend.app.services.block_optimization import optimize_schedule

def test_data_integration():
    # Sample input data
    tms_data = {'defects': [], 'overdue_tasks': []}
    smms_data = {'defects': [], 'overdue_tasks': []}
    tdms_data = {'defects': [], 'overdue_tasks': []}
    
    integrated_data = integrate_data(tms_data, smms_data, tdms_data)
    
    assert integrated_data is not None
    assert 'defects' in integrated_data
    assert 'overdue_tasks' in integrated_data

def test_task_prioritization():
    # Sample integrated data
    integrated_data = {
        'defects': [{'id': 1, 'criticality': 5}],
        'overdue_tasks': [{'id': 2, 'urgency': 3}]
    }
    
    prioritized_tasks = prioritize_tasks(integrated_data)
    
    assert prioritized_tasks is not None
    assert len(prioritized_tasks) > 0
    assert prioritized_tasks[0]['id'] == 1  # Assuming criticality takes precedence

def test_block_optimization():
    # Sample prioritized tasks
    prioritized_tasks = [{'id': 1}, {'id': 2}]
    corridor_availability = {'available_blocks': 5}
    
    optimized_schedule = optimize_schedule(prioritized_tasks, corridor_availability)
    
    assert optimized_schedule is not None
    assert len(optimized_schedule) <= corridor_availability['available_blocks']