from datetime import date, datetime
from typing import List
from pydantic import BaseModel

class KPIBreakdown(BaseModel):
    total_requests: int
    completed_requests: int
    in_progress_requests: int
    sla_breached_requests: int
    completion_rate_pct: float
    avg_turnaround_hours: float
    api_query_latency_ms: int

class BottleneckAlert(BaseModel):
    service_code: str
    service_title: str
    pending_count: int
    avg_wait_hours: float
    severity: str

class AnalyticsSummaryResponse(BaseModel):
    department_id: int
    department_name: str
    start_date: date
    end_date: date
    kpis: KPIBreakdown
    bottleneck_alerts: List[BottleneckAlert]
    last_sync_timestamp: datetime
