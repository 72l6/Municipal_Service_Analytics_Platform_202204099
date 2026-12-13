import React, { useEffect, useState } from "react";
import apiClient from "../api/client";

export default function Dashboard({ departmentId = 4 }) {
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    setLoading(true);
    apiClient
      .get(`/api/v1/analytics/summary?department_id=${departmentId}`)
      .then((res) => {
        if (active) setSummary(res.data);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [departmentId]);

  if (loading) return <div>Loading municipal analytics...</div>;
  if (!summary) return <div>No operational metrics available.</div>;

  return (
    <div className="dashboard-container">
      <h1>{summary.department_name} - Service KPIs</h1>
      <div className="kpi-grid">
        <div>Total Requests: {summary.kpis.total_requests}</div>
        <div>Completion Rate: {summary.kpis.completion_rate_pct}%</div>
        <div>Avg Turnaround: {summary.kpis.avg_turnaround_hours} hrs</div>
        <div>SLA Breaches: {summary.kpis.sla_breached_requests}</div>
      </div>
    </div>
  );
}
