import pytest
from backend.app.services.block_optimization import optimize_block_schedule

def test_optimize_block_schedule():
    # Sample input data for testing
    maintenance_tasks = [
        {'task_id': 1, 'criticality': 5, 'duration': 2, 'scheduled_time': '2023-10-01T08:00:00'},
        {'task_id': 2, 'criticality': 3, 'duration': 1, 'scheduled_time': '2023-10-01T09:00:00'},
        {'task_id': 3, 'criticality': 4, 'duration': 3, 'scheduled_time': '2023-10-01T10:00:00'},
    ]
    corridor_availability = [
        {'start_time': '2023-10-01T08:00:00', 'end_time': '2023-10-01T12:00:00'},
    ]

    # Expected output after optimization
    expected_schedule = [
        {'task_id': 1, 'start_time': '2023-10-01T08:00:00', 'end_time': '2023-10-01T10:00:00'},
        {'task_id': 2, 'start_time': '2023-10-01T10:00:00', 'end_time': '2023-10-01T11:00:00'},
        {'task_id': 3, 'start_time': '2023-10-01T11:00:00', 'end_time': '2023-10-01T14:00:00'},
    ]

    # Call the function to test
    optimized_schedule = optimize_block_schedule(maintenance_tasks, corridor_availability)

    # Assert that the optimized schedule matches the expected output
    assert optimized_schedule == expected_schedule, f"Expected {expected_schedule}, but got {optimized_schedule}"