from datetime import date, datetime, timezone, timedelta
from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.core.security import get_current_user
from app.schemas.analytics import AnalyticsSummaryResponse, KPIBreakdown, BottleneckAlert

router = APIRouter(prefix="/api/v1/analytics", tags=["Analytics"])

@router.get("/summary", response_model=AnalyticsSummaryResponse)
async def get_analytics_summary(
    department_id: int = Query(..., gt=0),
    start_date: date = Query(default=date(2026, 11, 1)),
    end_date: date = Query(default=date(2026, 11, 30)),
    current_user: dict = Depends(get_current_user)
):
    if current_user.get("role") != "ADMIN" and current_user.get("department_id") != department_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied for requested department scope"
        )

    riyadh_now = datetime.now(timezone(timedelta(hours=3)))
    return AnalyticsSummaryResponse(
        department_id=department_id,
        department_name="Urban Licensing & Permits",
        start_date=start_date,
        end_date=end_date,
        kpis=KPIBreakdown(
            total_requests=14820,
            completed_requests=13945,
            in_progress_requests=612,
            sla_breached_requests=263,
            completion_rate_pct=94.1,
            avg_turnaround_hours=18.4,
            api_query_latency_ms=42
        ),
        bottleneck_alerts=[
            BottleneckAlert(
                service_code="LIC-REN-02",
                service_title="Commercial Signage Renewal",
                pending_count=184,
                avg_wait_hours=39.2,
                severity="HIGH"
            )
        ],
        last_sync_timestamp=riyadh_now
    )
