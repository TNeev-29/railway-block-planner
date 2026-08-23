import pytest
from backend.app.services.block_optimization import optimize_block_schedule, optimize_schedule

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


def test_optimize_schedule_avoids_overlapping_blocks_on_same_corridor():
    tasks = [
        {'id': 'urgent', 'criticality': 5, 'urgency': 1, 'duration': 2, 'corridor': 'A'},
        {'id': 'routine', 'criticality': 2, 'urgency': 1, 'duration': 1, 'corridor': 'A'},
    ]
    windows = [{'id': 'A', 'available_from': '2026-08-24T08:00:00', 'available_until': '2026-08-24T12:00:00'}]

    schedule = optimize_schedule(tasks, windows)

    assert [(item['start_time'], item['end_time']) for item in schedule] == [
        ('2026-08-24T08:00:00', '2026-08-24T10:00:00'),
        ('2026-08-24T10:00:00', '2026-08-24T11:00:00'),
    ]


def test_optimize_schedule_skips_task_that_does_not_fit_window():
    tasks = [{'id': 'too-long', 'criticality': 5, 'urgency': 5, 'duration': 3, 'corridor': 'A'}]
    windows = [{'id': 'A', 'available_from': '2026-08-24T08:00:00', 'available_until': '2026-08-24T10:00:00'}]

    assert optimize_schedule(tasks, windows) == []