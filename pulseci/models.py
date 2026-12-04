from dataclasses import dataclass
from datetime import date
from math import isfinite

@dataclass(frozen=True)
class Evidence:
    source_id: str
    as_of: str
    classification: str
    confidence: float
    def __post_init__(self):
        if not self.source_id.strip(): raise ValueError('source_id required')
        date.fromisoformat(self.as_of)
        if self.classification not in {'reported','derived','estimated','synthetic'}:
            raise ValueError('invalid classification')
        if not isfinite(self.confidence) or not 0 <= self.confidence <= 1:
            raise ValueError('confidence must be between 0 and 1')
        if self.classification == 'synthetic' and self.confidence != 0:
            raise ValueError('synthetic observations have zero evidentiary confidence')
