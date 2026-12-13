import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.core.security import create_access_token
from app.services.etl_sanitizer import normalize_arabic_text

@pytest.mark.asyncio
async def test_department_supervisor_kpi_access():
    token = create_access_token(subject="supervisor_hail", role="DEPT_HEAD", department_id=4)
    headers = {"Authorization": f"Bearer {token}"}

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/analytics/summary?department_id=4", headers=headers)

    assert response.status_code == 200
    payload = response.json()
    assert payload["department_id"] == 4
    assert payload["kpis"]["completion_rate_pct"] >= 0

@pytest.mark.asyncio
async def test_unauthorized_cross_department_access_blocked():
    token = create_access_token(subject="supervisor_hail", role="DEPT_HEAD", department_id=4)
    headers = {"Authorization": f"Bearer {token}"}

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/analytics/summary?department_id=9", headers=headers)

    assert response.status_code == 403

def test_arabic_cp1256_normalization():
    raw_bytes = "أمانة منطقة حائل".encode("cp1256")
    assert normalize_arabic_text(raw_bytes) == "أمانة منطقة حائل"
