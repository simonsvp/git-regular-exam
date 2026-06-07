class DashboardService:
    def get_dashboard_summary(self):
        return {
            "active_users": 10,
            "new_messages": 5,
            "system_status": "healthy"
        }