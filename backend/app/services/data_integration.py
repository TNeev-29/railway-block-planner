from typing import Any, Dict, Iterable
import pandas as pd

class DataIntegrator:
    def __init__(self, tms_data: pd.DataFrame, smms_data: pd.DataFrame, tdms_data: pd.DataFrame):
        self.tms_data = tms_data
        self.smms_data = smms_data
        self.tdms_data = tdms_data

    def integrate_data(self) -> pd.DataFrame:
        integrated_data = self.tms_data.merge(self.smms_data, on='asset_id', how='outer')
        integrated_data = integrated_data.merge(self.tdms_data, on='asset_id', how='outer')
        return integrated_data

    def clean_data(self, data: pd.DataFrame) -> pd.DataFrame:
        data = data.dropna(subset=['asset_id'])
        data = data.fillna({'defect': 'None', 'overdue': False})
        return data

    def get_integrated_and_cleaned_data(self) -> pd.DataFrame:
        integrated_data = self.integrate_data()
        cleaned_data = self.clean_data(integrated_data)
        return cleaned_data

def load_data_from_sources(tms_path: str, smms_path: str, tdms_path: str) -> DataIntegrator:
    tms_data = pd.read_csv(tms_path)
    smms_data = pd.read_csv(smms_path)
    tdms_data = pd.read_csv(tdms_path)
    return DataIntegrator(tms_data, smms_data, tdms_data)


def integrate_data(tms_data: Dict[str, Any], smms_data: Dict[str, Any], tdms_data: Dict[str, Any]) -> Dict[str, Any]:
    integrated: Dict[str, Any] = {}
    for source in (tms_data, smms_data, tdms_data):
        for key, value in source.items():
            if isinstance(value, list):
                integrated.setdefault(key, []).extend(value)
            else:
                integrated[key] = value
    return integrated


def sample_maintenance_data() -> Dict[str, Any]:
    return {
        'defects': [
            {'id': 'D-104', 'description': 'Rail joint inspection', 'criticality': 5, 'urgency': 4, 'duration': 2, 'corridor': 'North Line', 'status': 'Open'},
            {'id': 'D-118', 'description': 'Signal relay replacement', 'criticality': 4, 'urgency': 3, 'duration': 1, 'corridor': 'East Junction', 'status': 'Open'},
        ],
        'overdue_tasks': [
            {'id': 'M-207', 'description': 'Switch lubrication', 'criticality': 3, 'urgency': 5, 'duration': 1, 'corridor': 'North Line', 'status': 'Overdue'},
            {'id': 'M-219', 'description': 'Track geometry survey', 'criticality': 4, 'urgency': 2, 'duration': 3, 'corridor': 'West Loop', 'status': 'Scheduled'},
        ],
        'corridors': [
            {'id': 'North Line', 'latitude': 51.5074, 'longitude': -0.1278, 'available_from': '2026-08-24T08:00:00', 'available_until': '2026-08-24T18:00:00'},
            {'id': 'East Junction', 'latitude': 52.4862, 'longitude': -1.8904, 'available_from': '2026-08-24T09:00:00', 'available_until': '2026-08-24T16:00:00'},
            {'id': 'West Loop', 'latitude': 53.4808, 'longitude': -2.2426, 'available_from': '2026-08-24T08:00:00', 'available_until': '2026-08-24T20:00:00'},
        ],
    }