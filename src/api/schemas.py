from pydantic import BaseModel

class FileFeatures(BaseModel):
    file_id:              str
    size_mb:              float
    last_access_days_ago: int
    access_count_7d:      int
    access_count_30d:     int

class PredictionResponse(BaseModel):
    file_id:    str
    tier:       str
    confidence: float