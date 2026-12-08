"""Offline toy workflow. No network, database, credentials, or real users."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Request:
    operation_id: str
    units: int

class Workflow:
    def __init__(self):
        self.approved = set()
        self.total = 0
        self.events = []

    def approve(self, request: Request):
        if request.units <= 0:
            raise ValueError('units must be positive')
        self.approved.add(request.operation_id)

    def apply(self, request: Request):
        if request.operation_id not in self.approved:
            raise ValueError('approval required')
        if request.units <= 0:
            raise ValueError('units must be positive')
        self.total += request.units
        self.events.append({'operation_id': request.operation_id, 'after': self.total})
        return self.total
